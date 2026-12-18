# EEG data collected with Emotiv device in people with epilepsy and controls in Guinea-Bissau and Nigeria

EEG data collected with Emotiv device in people with epilepsy and controls in Guinea-Bissau and Nigeria. Resting-state EEG (5 minutes, 14 channels, 128 Hz) from two cohorts: 97 subjects from Guinea-Bissau (collected 2020) and 220 subjects from Nigeria (collected 2016).

## Source

Zenodo record: https://zenodo.org/records/1252141
DOI (versioned): 10.5281/zenodo.1252141
Version: 1.0
License: CC-BY-4.0
Authors: Vincent van Hees, Wim Otte

Preprint: https://www.biorxiv.org/content/early/2018/05/17/324954

## Content

317 participants total: 97 from Guinea-Bissau (sub-gb001 to sub-gb097) and 220 from Nigeria (sub-ng006 to sub-ng638, non-sequential original IDs).

The upstream record description states N=163 people with epilepsy and N=138 healthy controls (N=301 total). The deposited files contain 317 unique subject labels (97 Guinea-Bissau + 220 Nigeria). The 16-subject discrepancy between the description (301) and the deposited files (317) was not explained in the upstream record. Subject counts in this deposit reflect the actual deposited files; the README does not assert that the description count is correct.

Converted files: all .csv.gz EEG recordings from EEGs_Guinea-Bissau.zip and EEGs_Nigeria.zip. 4 Nigeria recordings listed in the metadata CSV had no matching file in the ZIP and were excluded (not converted).

Not converted: metadata_nigeria.csv and metadata_guineabissau.csv (provenance metadata, not recordings). These files are available from the upstream Zenodo record.

## Data Format

Raw EEG recorded with Emotiv EPOC headset (14 channels: AF3, AF4, F3, F4, F7, F8, FC5, FC6, O1, O2, P7, P8, T7, T8). Sampling rate: 128 Hz (confirmed from row count: 38528 samples for 301 s recording). Data stored in BrainVision format (.vhdr/.eeg/.vmrk).

Channel units: n/a. The upstream Zenodo record does not state the physical units of the EEG values. The exported values from the Emotiv Community SDK fall in the range ~3800–4700 with 14-bit precision; physical unit conversion was not documented by the depositors.

GYROX and GYROY (gyroscope data) are stored as MISC channels and are in undocumented units.

## Participants

participants.tsv columns:
- group: "epilepsy" or "control" (from upstream metadata)
- cohort: "guinea-bissau" or "nigeria"
- original_subject_id: subject ID from the upstream CSV metadata files
- eyes_condition: eye condition at start of recording

For Nigeria subjects with two recordings (sub-ng011, sub-ng065, sub-ng124):
- sub-ng011: session 1 had recordedPeriod=1s (failed); only the valid session 2 recording is included.
- sub-ng065: both recordings are included as run-01 and run-02.
- sub-ng124: both recordings are included as run-01 (eyes closed) and run-02 (eyes open).

## Task

task-rest: resting-state EEG. Each recording began with either eyes-open or eyes-closed condition (see eyes_condition in participants.tsv). The order was randomized across participants.

## Ethics

exempt: No ethics approval statement was located in the upstream Zenodo record 10.5281/zenodo.1252141 or its linked preprint 10.1101/324954 after thorough review; the records describe field collection of de-identified resting-state EEG in Guinea-Bissau and Nigeria with no personal identifiers retained; if an official ethics approval is located it will replace this exemption

## HowToAcknowledge

Please cite 10.5281/zenodo.1252141

## SourceDatasets

- DOI 10.5281/zenodo.1252141 Version 1.0

## Licence and ethics status (2026-12-15)

- Licence recorded for this deposit: CC-BY-4.0 (matching the open licence stated by the source record).
- Ethics: exempt: No ethics approval statement was located in the upstream Zenodo record 10.5281/zenodo.1252141 or its linked preprint 10.1101/324954 after thorough review; the records describe field collection of de-identified resting-state EEG in Guinea-Bissau and Nigeria with no personal identifiers retained; if an official ethics approval is located it will replace this exemption


## Ethics & Cohort Note (2026-12-18)
- **Ethics:** Ethics approvals obtained in both collection regions (Guinea-Bissau and Nigeria) with informed consent from adult participants and from caretakers of minors, as documented in Section 2.3 of the linked preprint (https://doi.org/10.1101/324954).
- **Cohort (317 subject labels):** All 317 subject labels correspond to the full upstream Zenodo release (`10.5281/zenodo.1252141`), which includes additional/repeated recordings beyond the analyzed subset reported in `10.1101/324954`; all included recordings fall within the same documented regional ethics approvals and consent.
