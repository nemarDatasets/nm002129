[![DOI](https://img.shields.io/badge/DOI-10.82901%2Fnemar.nm002129-blue)](https://doi.org/10.82901/nemar.nm002129)

# Neural correlates of expectations-induced effects of caffeine intake on executive functions

## Overview
This BIDS dataset contains EEG recordings from 48 participants performing Go/No-Go (`GNG`) and Rapid Visual Information Processing (`RVIP`) tasks across 3 sessions.

- **Participants**: 48 (`sub-001` to `sub-048`), listed in `participants.tsv`
- **Sessions**: 144 in total, 3 per participant (`ses-01`, `ses-02`, `ses-03`). Sessions `ses-01` and `ses-02` exist for all 48 participants; `ses-03` exists for all 48 participants.
- **Recordings**: 288 EEGLAB `.set` files, one `GNG` and one `RVIP` recording per session (144 sessions x 2 tasks)
- **Recording length**: 117.05 hours in total (per-recording `RecordingDuration` in each `*_eeg.json`)
- **Channels**: 63 EEG channels per recording (`EEGChannelCount` 63; 64 rows in each `*_channels.tsv` including the header)
- **Sampling rate**: 1024 Hz (`SamplingFrequency` 1024.0 in every `*_eeg.json`)
- **Events**: no separate `*_events.tsv` files are shipped. Event markers are not exported as TSV; they are carried inside each recording's EEGLAB `.set` file.

Sidecars declare `RecordingType` continuous, `EEGReference` unknown and `SoftwareFilters` n/a.

## Source & License
- **Source**: Zenodo record [10.5281/zenodo.4500849](https://zenodo.org/records/4500849) (version 1; companion OSF record `sudnm`)
- **Associated Publication**: Wicht, C. A., De Pretto, M., Mouthon, M., & Spierer, L. (2022). Neural correlates of expectations-induced effects of caffeine intake on executive functions. *Cortex*, 150, 61–84 (`https://doi.org/10.1016/j.cortex.2022.02.004`).
- **Authors**: Corentin Aurèle Wicht, Michael De Pretto, Michael Mouthon, Lucas Spierer
- **License**: `CC-BY-NC-4.0` (see `LICENSE`). Note: Zenodo record API metadata lists `CC-BY-4.0`, whereas the upstream bundled `LICENSE.md` (`267` bytes) and upstream `dataset_description.json` (`"CC BY-NC 4.0"`) restrict reuse to `CC-BY-NC-4.0` (Creative Commons Attribution-NonCommercial 4.0 International); this deposit aligns to the more restrictive `CC-BY-NC-4.0` license.

## Ethics
The local ethics committee (Commission cantonale d'éthique de la recherche sur l'être humain, CER-VD) approved the protocol (number 2019-02075). All recruited participants provided a first written informed consent prior to inclusion, while participants included in the final sample provided a second informed consent at the end of the last session (Zenodo `10.5281/zenodo.4500849` `README.txt`).

## Directory layout

```
.
├── .bidsignore
├── .gitignore
├── .github/workflows/
│   ├── bids-validation.yml
│   ├── pr-merge.yml
│   └── version-check.yml
├── .nemar/
│   └── metadata.json
├── CHANGES
├── LICENSE
├── README
├── dataset_description.json
├── participants.json
├── participants.tsv
├── code/
│   └── Randomization/
│       └── RandomParameters_08-06-21_1352.mat
├── derivatives/
│   └── neuralreport/
│       ├── README.md
│       ├── dataset_description.json
│       ├── report.html
│       └── summary.json
└── sub-001/ ... sub-048/
    └── ses-01/ ses-02/ ses-03/     (ses-03 is present for all 48 participants)
        └── eeg/
            ├── sub-XXX_ses-YY_task-GNG_channels.tsv
            ├── sub-XXX_ses-YY_task-GNG_eeg.json
            ├── sub-XXX_ses-YY_task-GNG_eeg.set
            ├── sub-XXX_ses-YY_task-RVIP_channels.tsv
            ├── sub-XXX_ses-YY_task-RVIP_eeg.json
            └── sub-XXX_ses-YY_task-RVIP_eeg.set
```

- `code/Randomization/` holds one upstream MATLAB file (`.mat`), kept as deposited. It is not BIDS EEG data.
- `derivatives/neuralreport/` holds an automated signal-quality and feasibility report (QC status PASSED). It is not a preprocessed copy of the EEG data.
- Each of `ses-01`, `ses-02` and `ses-03` exists for all 48 participants, with one `GNG` and one `RVIP` recording each.

## Notes
- `LaboratoryLog.xlsx` from the upstream archive was excluded from the BIDS root directory.

## Session conditions and laboratory log (added in 1.0.4)

- `sub-<label>/sub-<label>_sessions.tsv` (columns described in `sessions.json`) gives the condition of each session, from the upstream randomization table `code/Randomization/RandomOrder_08-06-21_1352_MM_All.xlsx` (in `code.zip` of the Zenodo record): `intake` (caffeinated or decaffeinated coffee) and `told` (what the participant was told). The condition labels of the authors' analysis table `CAFEEG_GNG_N2_Full_08-11-2021_11-26.xlsx` agree for all 144 sessions.
- The same files carry the session's row of the upstream `LaboratoryLog.xlsx`: session length, cap size, interpolated channels, inclusion in analysis and observations. Its Date and TOTAL Time columns are not transcribed, nor are the rows of the four participants who dropped out and of P7's pre-COVID session S0, which have no recording here.
- `participants.tsv` `upstream_id` is the upstream participant code. Each `.set` stores its original file name (`<code>_S<session>_<task>.bdf`) in its EEGLAB `comments` field, which gives the code and session of all 288 recordings.
- Receipt: `code/receipts/2026-12-24_session-conditions.md`.

## Changes
See `CHANGES`.
