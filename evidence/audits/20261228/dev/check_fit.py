"""Read-only recovery. Run with an audit directory and optional private ZIP paths."""
import argparse
import csv
from hashlib import sha256
from io import BytesIO
from pathlib import Path, PurePosixPath
from zipfile import ZipFile

ARCHIVE = "3a2cabfcd37e0bcf0cae85efc77eaa6755ffb12734d1e48c4c582ed1de375587"
MEMBERS = {
    "selected_coefficients.csv": "bf15ce41180bfb4e250d311df279e98c13b65432756ae07f7a30264cbae0e221",
    "train_scaling.csv": "68fb5193ccb8828ac8d34dfe820101181c2bde078a04a6d5afd4c08bcf0cab45",
}


def verify(data):
    if sha256(data).hexdigest() != ARCHIVE:
        raise ValueError("archive identity")
    with ZipFile(BytesIO(data)) as z:
        if z.testzip() is not None:
            raise ValueError("CRC")
        parents = set()
        for name, digest in MEMBERS.items():
            hits = [x for x in z.infolist() if PurePosixPath(x.filename).name == name]
            if len(hits) != 1 or sha256(z.read(hits[0])).hexdigest() != digest:
                raise ValueError(name)
            parents.add(PurePosixPath(hits[0].filename).parent)
        if len(parents) != 1:
            raise ValueError("separate fit directories")


def scan(root):
    wanted = {ARCHIVE, *MEMBERS.values()}
    for name in ("artifacts", "afternoon_archives", "artifact_members", "afternoon_members", "members"):
        with (root / (name + ".tsv")).open() as f:
            rows = list(csv.DictReader(f, delimiter="\t"))
            hits = [r for r in rows if (r.get("digest") or r["sha256"]).removeprefix("sha256:") in wanted]
            print(name, len(rows), "digest matches", len(hits))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("audit", type=Path)
    p.add_argument("candidate", nargs="*", type=Path)
    args = p.parse_args()
    scan(args.audit)
    if not args.candidate:
        raise SystemExit("BLOCKED: no original ZIP supplied")
    for i, path in enumerate(args.candidate, 1):
        verify(path.read_bytes())
        print(i, "v1.193 archive and two member identities verified. No model run.")
