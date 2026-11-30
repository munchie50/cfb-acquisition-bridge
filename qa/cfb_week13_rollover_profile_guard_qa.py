"""Exercise the production profile resolver across approved collection boundaries."""
import json
import sys
from datetime import datetime
from pathlib import Path
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from cfb_monitor_collection import active_profile
from cfb_active_slate import MANIFEST, resolve

for clock, expected in (
    ("2026-11-22T23:59:59-06:00", "WEEK12"),
    ("2026-11-23T00:00:00-06:00", "WEEK13"),
    ("2026-11-29T23:59:59-06:00", "WEEK13"),
    ("2026-11-30T00:00:00-06:00", "WEEK14"),
):
    assert active_profile(datetime.fromisoformat(clock)).name == expected

try:
    active_profile(datetime.fromisoformat("2026-12-07T00:00:00-06:00"))
except ValueError as exc:
    assert "NO_ACCEPTED_COLLECTION_PROFILE" in str(exc)
else:
    raise AssertionError("Expired slate selected after the final approved window")

clock = datetime.fromisoformat("2026-11-30T12:21:45+00:00")
with TemporaryDirectory() as directory:
    manifest = Path(directory) / "slates.json"
    for expectation, contents in (
        ("ACTIVE_SLATE_MANIFEST_UNAVAILABLE", None),
        ("ACTIVE_SLATE_LINEAGE_MISMATCH", "lineage"),
        ("ACTIVE_SLATE_COMPILER_BINDING_MISMATCH", "source_url"),
    ):
        if contents:
            config = json.loads(MANIFEST.read_text())
            config["slates"][1][contents] = config["slates"][0][contents]
            manifest.write_text(json.dumps(config))
        try:
            resolve(clock, manifest)
        except ValueError as exc:
            assert expectation in str(exc), str(exc)
        else:
            raise AssertionError(f"Expected {expectation}")
try:
    resolve(clock).validate_sheet("evidence/operational/CFB_WEEK13_HOT_SHEET_old.md")
except ValueError as exc:
    assert "ACTIVE_SLATE_SELECTOR_MISMATCH" in str(exc)
else:
    raise AssertionError("Prior-week sheet accepted as current")

print("PASS: approved boundaries switch Week12 to Week13 to Week14 and reject expired authority")
