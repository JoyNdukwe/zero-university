"""Turn the two CSV files in data/ into data.js, which the dashboard page reads.

Run it again whenever the call list changes:
    python build_data.py

Nothing is typed in by hand: data.js holds the CSV text exactly as exported,
and the page works out every rank, score, band and reason from it.
"""
import json
from pathlib import Path

here = Path(__file__).parent
call_list = (here / "data" / "ranked_call_list_q3_2026.csv").read_text(encoding="utf-8")
q3 = (here / "data" / "q3_workspaces_scored.csv").read_text(encoding="utf-8")

js = (
    "// Built by build_data.py from the CSV files in data/. Do not edit by hand.\n"
    f"window.CALL_LIST_CSV = {json.dumps(call_list)};\n"
    f"window.Q3_CSV = {json.dumps(q3)};\n"
)
(here / "data.js").write_text(js, encoding="utf-8")
print(f"Wrote data.js ({call_list.count(chr(10))} call list lines)")
