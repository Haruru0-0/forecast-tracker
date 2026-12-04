# Gotchas

See [[architecture]].

- **Never edit files under `data/forecasts`, `data/outcomes` or `data/gaps`,** or the guard files (`immutability.py`, the workflows, `commit_and_push.sh`) in the same change as protected data. The check will fail.
- **`python -m ftracker.cli daily` needs `EIA_API_KEY`** in the environment.
- **The daily run commits to `main`,** so pull before pushing.
- **The README results block is generated:** run `python scripts/render_readme.py`, do not edit it.
- **`docs/ahmad-setup.md` lists one-time steps only Ahmad can do** (secret, Pages source, branch ruleset); it was written before the repo went live.
- **`.venv/` is in the working folder** (git-ignored). Install with `pip install -e ".[dev]"`.
- **`graphify.exe` is blocked on this machine;** use `python -m graphify update .`.
- **A red daily run is not always a code bug.** Checked 2026-11-25 over 15 runs: 18 and 20 Nov failed on source timeouts (river "connection reset", Open-Meteo read timeout; 3 attempts, then a gap is written and the job ends red by design); 22 and 23 Nov failed only at `actions/deploy-pages` ("No artifacts named github-pages were found") although the data and site steps exited 0. The cause of the deploy error was not found in the logs; it looked transient and the same workflow deployed fine on 21 and 24 Nov. Rechecked 2026-12-04: same causes on 25, 26 Nov and 2, 3 Dec (EIA and USGS timeouts, EIA 503; the deploy error adds "Fetching artifact metadata failed"). Fix: `get_json` now makes 5 attempts with a 60 s timeout and 5/10/20/40 s waits, and `daily.yml` retries the Pages deploy once after 120 s. Not yet proven on GitHub; a longer outage still writes a gap and ends red.
