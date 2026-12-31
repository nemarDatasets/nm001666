"""eyes_condition in participants.tsv vs the Zenodo 1252141 metadata files (receipt).

python 2026-12-24_nigeria-first-eye-state.py <nm001666 clone> <Zenodo API record JSON> <metadata_nigeria.csv> <metadata_guineabissau.csv>

The JSON is the response of https://zenodo.org/api/records/1252141; the CSVs are files of that record.
Reads only the paths given; prints counts and the protocol sentences, no remark text beyond the two
examples quoted in the README.
"""

import collections
import csv
import hashlib
import html
import json
import re
import subprocess
import sys
from pathlib import Path

clone, record_json, nigeria, guinea_bissau = (Path(p) for p in sys.argv[1:5])
head = subprocess.run(["git", "-C", str(clone), "rev-parse", "HEAD"], capture_output=True, text=True, check=True)
print("nm001666 HEAD:", head.stdout.strip())
record = json.loads(record_json.read_text("utf8"))
print("record:", record["id"], record["doi"], "| version", record["metadata"]["version"])
checksums = {f["key"]: f["checksum"] for f in record["files"]}
for path in (nigeria, guinea_bissau):
    print(f"{path.name} md5 = record checksum:", "md5:" + hashlib.md5(path.read_bytes()).hexdigest() == checksums[path.name])
description = html.unescape(re.sub(r"<[^>]+>", "", record["metadata"]["description"]))
for sentence in re.split(r"(?<=\.) ", description):
    if re.search(r"eyes|order", sentence):
        print("record description:", sentence.strip())

upstream = {
    "nigeria": (list(csv.DictReader(nigeria.open(encoding="utf8"))), "first_condition", "remarks"),
    "guinea-bissau": (list(csv.DictReader(guinea_bissau.open(encoding="utf8"))), "Eyes.condition", "Remarks"),
}
participants = list(csv.DictReader((clone / "participants.tsv").open(encoding="utf8"), delimiter="\t"))
print("\n| cohort | participants | eyes_condition values | equal to upstream column | upstream rows | rows with a remark | upstream subjects not in participants.tsv |")
print("|---|---|---|---|---|---|---|")
for cohort, (rows, column, remark) in upstream.items():
    by_id = collections.defaultdict(set)
    for row in rows:
        by_id[row["subject.id"]].add(row[column])
    mine = [p for p in participants if p["cohort"] == cohort]
    assert all(len(by_id[p["original_subject_id"]]) == 1 for p in mine), cohort
    equal = sum(p["eyes_condition"] in by_id[p["original_subject_id"]] for p in mine)
    values = dict(sorted(collections.Counter(p["eyes_condition"] for p in mine).items()))
    remarks = sum(row[remark].strip() not in ("", "NA") for row in rows)
    missing = sorted(set(by_id) - {p["original_subject_id"] for p in mine}, key=int)
    print(f"| {cohort} | {len(mine)} | {values} | {equal} of {len(mine)} (`{column}`) | {len(rows)} | {remarks} | {missing} |")

examples = {("guinea-bissau", "44"): "4min closed, 2min open", ("nigeria", "10"): "eyes closed at 2:40"}
for (cohort, subject), text in examples.items():
    rows, _, remark = upstream[cohort]
    print(f"remark of {cohort} subject {subject} is {text!r}:", any(r["subject.id"] == subject and r[remark] == text for r in rows))

print()
for n, line in enumerate((clone / "README.md").read_text("utf8").splitlines(), 1):
    if "eyes_condition" in line:
        print(f"README.md line {n}:", line.strip())
print("participants.json eyes_condition:", json.loads((clone / "participants.json").read_text("utf8"))["eyes_condition"])
