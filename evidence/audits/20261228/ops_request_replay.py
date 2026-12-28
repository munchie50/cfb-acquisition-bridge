"""Read-only Weekly QA experiment. Pass a clean eb98a5d4 checkout as the only argument.
Uses the adjacent requests.tsv. No production import, credentials, network or output writes.
The compact representation is an isolated test of an internal handoff only.
"""
import copy
import csv
import hashlib
import json
import sys
from pathlib import Path


def pack(obj):
    return json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode()


def blob(data):
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def restore(packet, previous_bytes):
    if blob(previous_bytes) != packet["base_request_blob"]:
        raise ValueError("wrong prior bytes")
    prior = json.loads(previous_bytes)
    if prior["run"] != packet["run"] or prior["index"] != packet["index"]:
        raise ValueError("wrong prior lineage")
    rows = prior["decision_rows"]
    if (len(rows) != 40 or len({r["game_id"] for r in rows}) != 40
            or hashlib.sha256(pack(rows)).hexdigest() != packet["row_set_sha256"]):
        raise ValueError("changed decision set")
    if set(packet) - {"base_request_blob", "row_set_sha256"} != set(prior) - {"decision_rows"}:
        raise ValueError("unexpected fields")
    return {key: rows if key == "decision_rows" else packet[key] for key in prior}


def replay(root):
    previous = {}
    tested = rejected = before = after = 0
    with Path(__file__).with_name("requests.tsv").open() as stream:
        for row in csv.DictReader(stream, delimiter="\t"):
            key = row["slot_CT"]
            path = Path(row["path"])
            if path.parent != Path("evidence/run_receipts"):
                raise ValueError("unexpected source")
            data = (root / path).read_bytes()
            if blob(data) != row["git_blob"]:
                raise ValueError("request version mismatch")
            old = previous.get(key)
            previous[key] = data
            if not old or key.startswith("2026-12-20"):
                continue  # December 20 includes a manual rescue
            original = json.loads(data)
            packet = copy.deepcopy(original)
            decisions = packet.pop("decision_rows")
            packet["base_request_blob"] = blob(old)
            packet["row_set_sha256"] = hashlib.sha256(pack(decisions)).hexdigest()
            wire = json.dumps(packet, ensure_ascii=False, separators=(",", ":")).encode()
            restored = restore(json.loads(wire), old)
            pretty = (json.dumps(restored, ensure_ascii=False, indent=2) + "\n").encode()
            if pretty != data or pack(restored) != pack(original):
                raise ValueError("failed exact reconstruction")
            before += len(pack(original))
            after += len(wire)
            tested += 1
            for mode in ("source", "run", "index", "fingerprint", "row"):
                trial = copy.deepcopy(packet)
                raw = old
                if mode == "source":
                    raw += b" "
                if mode == "run":
                    trial["run"] = "other"
                if mode == "index":
                    trial["index"] = "other"
                if mode == "fingerprint":
                    trial["row_set_sha256"] = "0" * 64
                if mode == "row":
                    prior = json.loads(old)
                    prior["decision_rows"][0]["state"] = "altered"
                    raw = pack(prior)
                    trial["base_request_blob"] = blob(raw)
                try:
                    restore(trial, raw)
                except ValueError:
                    rejected += 1
                else:
                    raise ValueError("unexpected acceptance")
    print(dict(restored=tested, rejected=rejected, compact_full=before,
               compact_internal=after, difference=before-after))


if __name__ == "__main__":
    replay(Path(sys.argv[1]))
