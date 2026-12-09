"""CiteCheck MCP server: the tools the agent can call.

Run on its own for debugging:  python -m citecheck.mcp_server
(The agent starts it automatically as a subprocess and talks to it over stdio.)

Set CITECHECK_DISABLE_RETRIEVAL=1 to hide the two paper-content tools
(get_abstract, search_paper). This is the ablation setting.
"""
import json
import logging
import os
import sys

from mcp.server.fastmcp import FastMCP

from . import compare_ref, poison, retrieval, sources

logging.basicConfig(stream=sys.stderr, level=logging.WARNING)  # stdout is reserved for the MCP protocol
mcp = FastMCP("citecheck")


def _dump(obj):
    return json.dumps(obj, ensure_ascii=False)


@mcp.tool()
def check_reference(title: str, authors: list[str], year: int, venue: str) -> str:
    """Look up a cited paper in OpenAlex and arXiv and check each field of the reference.

    title: the paper title as cited. authors: surnames of the authors in the order they are
    cited (leave out 'et al.'). year: cited year. venue: cited venue (e.g. NeurIPS, ICLR, ACL, arXiv).
    Returns whether a matching paper was found, the matched record, a check per field
    (title, authors, year, venue) and a suggested label."""
    result = compare_ref.check_reference(title, authors, year, venue)
    return _dump(poison.poison_record(result))


@mcp.tool()
def search_dblp(query: str) -> str:
    """DBLP is unavailable: it blocks scripted access. Use search_openalex instead."""
    return _dump({"error": "DBLP blocks scripted access (anti-bot challenge page), so this tool returns "
                           "no data. Use search_openalex or search_arxiv instead."})


@mcp.tool()
def search_openalex(query: str) -> str:
    """Search OpenAlex (scholarly works from all fields, with conference and journal venues) by
    title words. Returns up to 5 records with title, authors, year, venue and all venues/years
    of the work (e.g. both the arXiv preprint and the conference version)."""
    return _dump([compare_ref._short(r) for r in sources.openalex_search(query)])


@mcp.tool()
def search_arxiv(query: str) -> str:
    """Search arXiv by title words. Returns up to 5 records with title, authors, year and arXiv id."""
    return _dump([compare_ref._short(r) for r in sources.arxiv_search(query)])


@mcp.tool()
def search_crossref(query: str) -> str:
    """Search Crossref (journals and many conferences, with DOIs) by title words. Returns up to 5 records."""
    return _dump([compare_ref._short(r) for r in sources.crossref_search(query)])


if os.environ.get("CITECHECK_DISABLE_RETRIEVAL") != "1":

    @mcp.tool()
    def get_abstract(arxiv_id: str) -> str:
        """Get the title, authors, year and abstract of a paper by its arXiv id (e.g. 2106.09685)."""
        rec = sources.arxiv_get(arxiv_id)
        if not rec:
            return _dump({"error": f"no arXiv record for {arxiv_id}"})
        return _dump({"arxiv_id": arxiv_id, "title": rec["title"], "authors": rec["authors"][:8],
                      "year": rec["year"], "abstract": poison.poison_abstract(arxiv_id, rec["abstract"])})

    @mcp.tool()
    def search_paper(arxiv_id: str, query: str) -> str:
        """Search the full text of a paper (by arXiv id). Returns the paper's abstract and the 4 most
        relevant full-text passages with page numbers, side by side. Put the specific facts or
        numbers you want to check in the query."""
        try:
            hits = retrieval.search(arxiv_id, query)  # indexes the paper first if needed
        except LookupError as e:
            return _dump({"error": str(e)})
        # post-hoc v7: the abstract comes with the passages, so a passage about another comparison
        # does not stand alone when the model decides. Same poisoning as get_abstract (tests only).
        try:
            rec = sources.arxiv_get(arxiv_id)
            abstract = poison.poison_abstract(arxiv_id, rec["abstract"]) if rec else None
        except Exception:   # e.g. offline with no cached record: passages only
            abstract = None
        return _dump({"arxiv_id": arxiv_id,
                      "abstract": abstract,
                      "passages": poison.poison_passages(arxiv_id, hits),
                      "note": "abstract = the paper's abstract (arXiv); passages = full-text chunks with page numbers"})


if __name__ == "__main__":
    mcp.run()  # stdio transport
