"""Resolve the approved slate at a supplied clock from a pinned repository."""
import argparse
import importlib
import json
import re
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

import cfb_neutral_publication_gate as gate

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "evidence/operational/CFB_ACTIVE_SLATES.json"


@dataclass(frozen=True)
class ActiveSlate:
    name: str
    start: datetime
    end: datetime
    url: str
    lineage: Path
    lineage_blob: str
    games: int
    compiler: str
    publication_audit: str

    @property
    def schema(self):
        return f"CFB_{self.name}_MONITOR_COLLECTION_V1"

    def validate_sheet(self, path):
        if not re.fullmatch(rf"evidence/operational/CFB_{self.name}_HOT_SHEET_[^/]+\.md", path):
            raise ValueError(f"ACTIVE_SLATE_SELECTOR_MISMATCH: {self.name} cannot select {path}")

    def describe(self):
        return {
            "profile": self.name, "start": self.start.isoformat(), "end": self.end.isoformat(),
            "source_url": self.url, "lineage": str(self.lineage.relative_to(ROOT)),
            "lineage_blob": self.lineage_blob, "games": self.games, "team_rows": 2 * self.games,
            "compiler": self.compiler, "publication_audit": self.publication_audit,
        }


def registered_slates(manifest=MANIFEST):
    try:
        config = json.loads(manifest.read_text())
    except (OSError, ValueError) as exc:
        raise ValueError(f"ACTIVE_SLATE_MANIFEST_UNAVAILABLE: {manifest}: {exc}") from exc
    if not isinstance(config, dict) or config.get("schema") != "CFB_ACTIVE_SLATES_V1":
        raise ValueError("ACTIVE_SLATE_MANIFEST_INVALID: unsupported schema")
    entries = config.get("slates")
    if not isinstance(entries, list) or not entries:
        raise ValueError("ACTIVE_SLATE_MANIFEST_INVALID: no slate registrations")
    slates = []
    for entry in entries:
        gate.keys(entry, ["profile", "source_url", "lineage", "compiler", "publication_audit"])
        name = entry["profile"]
        profile = gate.profile_config(name)
        path = (ROOT / entry["lineage"]).resolve()
        if path.parent != ROOT / "evidence/audits":
            raise ValueError(f"ACTIVE_SLATE_LINEAGE_PATH_INVALID: {name}")
        if not re.fullmatch(r"https://www\.cbssports\.com/college-football/odds/FBS/[^?#]+/", entry["source_url"]):
            raise ValueError(f"ACTIVE_SLATE_SOURCE_INVALID: {name}")
        if not re.fullmatch(r"cfb_week\d+_publication", entry["compiler"]):
            raise ValueError(f"ACTIVE_SLATE_COMPILER_INVALID: {name}")
        if entry["publication_audit"] != "cfb_saved_publication_audit":
            raise ValueError(f"ACTIVE_SLATE_AUDIT_INVALID: {name}")
        slates.append(ActiveSlate(name, profile["start"], profile["end"], entry["source_url"],
                                  path, profile["lineage"], profile["count"],
                                  entry["compiler"], entry["publication_audit"]))
    slates.sort(key=lambda slate: slate.start)
    if len({s.name for s in slates}) != len(slates) or any(
        previous.end > current.start for previous, current in zip(slates, slates[1:])
    ):
        raise ValueError("ACTIVE_SLATE_WINDOWS_OVERLAP: duplicate or overlapping registration")
    return slates


def resolve(observed, manifest=MANIFEST):
    for slate in registered_slates(manifest):
        if slate.start <= observed < slate.end:
            lineage = slate.lineage.read_text()
            if gate.blob(lineage) != slate.lineage_blob:
                raise ValueError(f"ACTIVE_SLATE_LINEAGE_MISMATCH: {slate.name}")
            if len(json.loads(lineage)["rows"]) != slate.games:
                raise ValueError(f"ACTIVE_SLATE_CENSUS_MISMATCH: {slate.name}")
            compiler = importlib.import_module(slate.compiler)
            if compiler.PROFILE != slate.name or getattr(compiler, f"{slate.name}_URL", None) != slate.url:
                raise ValueError(f"ACTIVE_SLATE_COMPILER_BINDING_MISMATCH: {slate.name}")
            audit = importlib.import_module(slate.publication_audit)
            if not callable(audit.audit_repository):
                raise ValueError(f"ACTIVE_SLATE_AUDIT_UNAVAILABLE: {slate.name}")
            return slate
    raise ValueError("NO_ACCEPTED_COLLECTION_PROFILE: no approved slate at the supplied clock")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--as-of")
    parser.add_argument("--sheet")
    parser.add_argument("--audit-saved", action="store_true")
    args = parser.parse_args()
    observed = gate.clock(args.as_of) if args.as_of else datetime.now(timezone.utc)
    slate = resolve(observed)
    if args.sheet:
        slate.validate_sheet(args.sheet)
    if args.audit_saved:
        if not args.sheet:
            parser.error("--audit-saved requires --sheet")
        ops = ROOT / "evidence/operational"
        audit = importlib.import_module(slate.publication_audit)
        print(json.dumps(audit.audit_repository(
            (ROOT / args.sheet).read_text(), (ops / "CFB_MARKET_MONITOR_STATE.md").read_text(),
            (ops / "CFB_DECISION_WAIT_LEDGER.md").read_text(), (ops / "CFB_EXECUTION_LEDGER.md").read_text(),
            (ops / "CFB_POSTGAME_FIRST_FROZEN_SCORECARD.md").read_text(), slate.lineage.read_text(),
            observed.isoformat(), ROOT, slate.name,
        ), indent=2))
    else:
        print(json.dumps(slate.describe(), indent=2))
