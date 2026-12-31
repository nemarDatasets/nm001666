[![DOI](https://img.shields.io/badge/DOI-10.82901%2Fnemar.nm001666-blue)](https://doi.org/10.82901/nemar.nm001666)

# EEG data collected with Emotiv device in people with epilepsy and controls in Guinea-Bissau and Nigeria

Resting-state EEG recorded with a consumer-grade Emotiv EPOC headset from people with epilepsy and healthy controls in two cohorts, Guinea-Bissau and Nigeria. The recordings were converted from the upstream Emotiv CSV exports to BIDS (BrainVision format). Any preprocessing by the original depositors is not documented upstream.

## Source

- Zenodo record: https://zenodo.org/records/1252141
- Versioned DOI: 10.5281/zenodo.1252141 (version 1.0)
- Authors (as on the record): Vincent van Hees, Wim Otte
- License: CC-BY-4.0
- Related preprint: https://www.biorxiv.org/content/early/2018/05/17/324954

## Contents

- 317 subjects: 97 from Guinea-Bissau (`sub-gb001` to `sub-gb097`) and 220 from Nigeria (`sub-ng006` to `sub-ng638`, original subject IDs kept as labels).
- 317 recordings, one per subject. There are no sessions (`ses-`). Each subject has one `task-rest` BrainVision recording. Only `sub-ng124` carries a run label (`run-01`), on its single recording.
- Group per participant, from `participants.tsv`: 179 epilepsy and 138 control.
- The upstream record description gives 163 people with epilepsy and 138 healthy controls (301 total). The upstream metadata files on the same record (`metadata_guineabissau.csv`, `metadata_nigeria.csv`) list 322 recording rows: 97 from Guinea-Bissau and 225 from Nigeria, 179 epilepsy and 143 control. In those files, three Nigeria subject IDs have a second session, and two Nigeria subject IDs have no recording in this deposit. That leaves the 317 deposited subjects, one recording each (179 epilepsy, 138 control). The metadata files thus account for the deposited counts; the 163 epilepsy count in the record description is not explained upstream. The counts above are the deposited ones.
- Total recording time: 24.25 h.

## Data format

- Each recording is a BrainVision set (`.vhdr`, `.eeg`, `.vmrk`), IEEE float32, multiplexed.
- 16 channels per recording: 14 EEG and 2 MISC.
  - EEG (14): AF3, AF4, F3, F4, F7, F8, FC5, FC6, O1, O2, P7, P8, T7, T8. Placement follows the extended 10/20 system, with CapTrak coordinates in `*_space-CapTrak_electrodes.tsv`.
  - MISC (2): GYROX and GYROY, gyroscope signals. Units are not documented upstream.
- Sampling rate: 128 Hz for all channels (`SamplingFrequency` 128.0 in every `*_eeg.json`).
- Recording duration varies: 14 s to 478 s per recording. About 5 minutes is typical (109 recordings are between 270 s and 330 s), but the durations are not uniform.
- Channel units are `n/a`. The upstream record does not state the physical units of the EEG values, so the values are stored as exported.

## Participants

`participants.tsv` columns:

- `participant_id`: BIDS subject label.
- `group`: `epilepsy` or `control`, from the upstream metadata.
- `cohort`: `guinea-bissau` or `nigeria`.
- `original_subject_id`: subject number from the upstream metadata. It matches the numeric part of `participant_id` for every row.
- `eyes_condition`: the recording protocol for that subject, with values:
  - `closed` (112)
  - `open` (108)
  - `closed-3min-then-open-2min` (84)
  - `open-3min-then-closed-2min` (13)

## Task

`task-rest`: resting-state EEG. The eye condition for each recording is in `eyes_condition`.

## Eye states of the Nigeria recordings (added in 1.0.5)

For the 220 Nigeria participants, `eyes_condition` (`closed`, `open`) is the upstream `first_condition` column of `metadata_nigeria.csv`: the eye state at the start of the recording, as `participants.json` says, not the state of the whole recording. The Zenodo record describes the protocol: "Experiments started either with two minutes of eyes closed or two minutes of eyes open which was randomized across participants. The order of the experiment is clarified in the meta-data files." The Guinea-Bissau values (`Eyes.condition` upstream) name both states. The switch between states is not marked in the recordings. The upstream metadata files also hold free-text remarks for 23 of the 97 Guinea-Bissau rows and 149 of the 225 Nigeria rows, some of which report deviations from the protocol (for example "4min closed, 2min open", "eyes closed at 2:40"); they are not copied to this dataset. Receipt: `code/receipts/2026-12-24_nigeria-first-eye-state.md`.

## Directory layout

```
README.md
CHANGES
LICENSE
dataset_description.json
participants.json
participants.tsv
.bidsignore
.gitattributes
.gitignore
.nemar/metadata.json
.github/workflows/bids-validation.yml
.github/workflows/pr-merge.yml
.github/workflows/version-check.yml
sub-gb001/ ... sub-gb097/            (97 subject folders)
sub-ng006/ ... sub-ng638/            (220 subject folders)
  sub-XXX/sub-XXX_scans.tsv
  sub-XXX/eeg/
    sub-XXX_task-rest_eeg.vhdr|.vmrk|.eeg|.json
    sub-XXX_task-rest_channels.tsv
    sub-XXX_space-CapTrak_coordsystem.json
    sub-XXX_space-CapTrak_electrodes.json|.tsv
derivatives/neuralreport/            (NeuralReport QC output)
  README.md
  dataset_description.json
  summary.json
  report.html
```

The raw tree contains no archives, documents, or images. The original upstream ZIP archives and metadata CSVs are not part of this tree; they are available from the Zenodo record above.

## Derivatives

`derivatives/neuralreport/` holds the NeuralReport QC summary (`README.md`, `dataset_description.json`, `summary.json`, `report.html`), reconciled to the 317 raw BrainVision EEG recordings across 317 subjects (24.25 h total duration, QC PASS).

## HowToAcknowledge

Please cite 10.5281/zenodo.1252141

## SourceDatasets

- DOI 10.5281/zenodo.1252141, version 1.0 (https://zenodo.org/records/1252141)

## Changes

See `CHANGES`.

## Ethics

Data collection was approved in Guinea-Bissau by organizational boards, local health authorities (Secretário de Saúde Bissorã), and the national government (Ministério da Saúde, Bissau), and in Nigeria by the local health ministry (Izzi Local Government Area) and state government representatives (Ebonyi State House of Assembly, Abakaliki); informed consent was obtained from all adult participants and from parents or caretakers of minors (van Hees et al., 2018, Section 2.3, https://doi.org/10.1101/324954).
