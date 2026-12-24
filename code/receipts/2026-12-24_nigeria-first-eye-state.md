# eyes_condition of the Nigeria participants is the eye state at the start of the recording

**Claim.** For the 220 Nigeria participants, `participants.tsv` `eyes_condition` (`closed`, `open`) equals the upstream `first_condition` column of `metadata_nigeria.csv`, the first of the two eye states of the protocol. The README presents it as "the recording protocol for that subject" and as "The eye condition for each recording".

**Source.**
- Zenodo record doi:10.5281/zenodo.1252141 (version 1.0): API JSON `https://zenodo.org/api/records/1252141` (saved JSON sha256 b38ee90dcd89c86359288b829b6a73d2c47bd9b757f1661a4cb43207302fe200) and its files `metadata_nigeria.csv` and `metadata_guineabissau.csv`, md5 equal to the record's checksums.
- nm001666 `main` 4a7ce6b0c3bc259589686d9d782c1a00b684b583 (`participants.tsv`, `participants.json`, `README.md`). No annexed content was read.

**Method** (`2026-12-24_nigeria-first-eye-state.py`, Python standard library): match each `participants.tsv` row to the upstream rows by `cohort` and `original_subject_id`; compare `eyes_condition` with `first_condition` (Nigeria) or `Eyes.condition` (Guinea-Bissau); count the upstream rows with a non-empty remark (`NA` counts as empty); print the record's protocol sentences and the README lines that describe `eyes_condition`. The remark texts are not printed, except the two examples quoted in the README.

**Result.**

Record description: "Experiments started either with two minutes of eyes closed or two minutes of eyes open which was randomized across participants. The order of the experiment is clarified in the meta-data files."

| cohort | participants | eyes_condition values | equal to upstream column | upstream rows | rows with a remark | upstream subjects not in participants.tsv |
|---|---|---|---|---|---|---|
| nigeria | 220 | closed 112, open 108 | 220 of 220 (`first_condition`) | 225 | 149 | 65, 69 |
| guinea-bissau | 97 | closed-3min-then-open-2min 84, open-3min-then-closed-2min 13 | 97 of 97 (`Eyes.condition`) | 97 | 23 | none |

The README examples are upstream remarks: Guinea-Bissau subject 44 "4min closed, 2min open", Nigeria subject 10 "eyes closed at 2:40".

At `main`, `README.md` line 41 reads "`eyes_condition`: the recording protocol for that subject" and line 49 "The eye condition for each recording is in `eyes_condition`."; `participants.json` describes `eyes_condition` as "Eye condition at start of recording".

**Coverage.** 317 of 317 `participants.tsv` rows and all 322 upstream metadata rows.
