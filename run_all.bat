@echo off
REM Runs the whole evaluation in order. Needs: .venv activated, "ollama serve" running,
REM and the retrieval index built (python -m citecheck.retrieval build).
REM Each run can be restarted: finished items are skipped.

python -m eval.run --system baseline --out results/baseline.jsonl || goto :error
python -m eval.run --system agent --out results/agent.jsonl || goto :error
python -m eval.run --system agent --no-retrieval --out results/agent_no_retrieval.jsonl || goto :error
python -m eval.compare results/baseline.jsonl results/agent.jsonl --out results/compare_baseline_vs_agent.md || goto :error
python -m eval.compare results/agent_no_retrieval.jsonl results/agent.jsonl --out results/ablation_retrieval.md || goto :error
python -m security.injection || goto :error
echo.
echo ALL DONE. Reports are in the results folder.
goto :eof

:error
echo.
echo A step failed. Run run_all.bat again to continue from where it stopped.
exit /b 1
