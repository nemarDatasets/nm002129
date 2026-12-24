# Session conditions and laboratory log of Zenodo 4500849

**Claim.** The session condition (coffee given, and what the participant was told) is not in nm002129 at `main`, nor is the upstream `LaboratoryLog.xlsx` (the README says it was excluded). Both are in the Zenodo record, keyed by the upstream participant code and session (`P1_S1`, ...). Each `.set` stores its original file name, which gives the code and session of every recording. This PR adds `sub-*_sessions.tsv` and `participants.tsv` `upstream_id` from these sources.

**Source.**
- Zenodo record doi:10.5281/zenodo.4500849 (version 1.1.1): API JSON `https://zenodo.org/api/records/4500849` (saved JSON sha256 4039ef9ed383d757fb0eb55632f9e230d94a5dc7dfeda8fd063b585a651a0b3c), `code.zip` and `LaboratoryLog.xlsx`, md5 equal to the record's checksums. From `code.zip`: `code/Randomization/RandomOrder_08-06-21_1352_MM_All.xlsx` (and the two earlier versions `..._MM.xlsx`, `RandomOrder_08-06-21_1352.xlsx`), and `code/AnalysesFigures/Data/CAFEEG_GNG_N2_Full_08-11-2021_11-26.xlsx`.
- nm002129 `main` 6a5a5b6b1f9cbfe01a75b44c352602c6526c2e12: the annex keys of the 288 `*_eeg.set` files, and the first 8192 bytes of each annex object, fetched with `curl -r 0-8191 https://nemar.s3.us-east-2.amazonaws.com/nm002129/objects/<key>` (the object named by the key; the rest of each file was not read).

**Method** (`2026-12-24_session-conditions.py`, pandas + openpyxl):
- Decode each `.set` prefix as UTF-16 (MATLAB character data) and read the original file name in the EEGLAB `comments` field (`Original file: ...\P<code>\P<code>_S<n>_<task>.bdf`). Check that its session and task equal the BIDS path and that every subject has one code.
- Take each session's `CONDITIONS` and `Correspondance` from the randomization table (row `<code>_S<n>`): `Give-CAF`/`Give-DECA` gives `intake`, `told CAF`/`told DECA` gives `told`. Check that the two earlier versions of the table give the same `CONDITIONS`, and that the `Levels` of the authors' analysis table (sheet `Final`, files `<code>_S<n>_GNG_avgref.eph`; `GC-TD`, `GD-TD`, `GD-TC`) equal `intake`/`told` for every session.
- Copy the `LaboratoryLog.xlsx` row `<code>`, `S<n>` into the session row: `Session length (hours)`, `CapSize`, `Interpolated channels`, `Inclusion in analysis`, `Observations`, as written (whitespace runs collapsed, empty cells `n/a`).
- Compare the expected tables with `sub-*_sessions.tsv` and `participants.tsv` `upstream_id` at the commit read.

**Result.**
- 288 of 288 `.set` prefixes name one original file whose session and task equal the BIDS path; 48 subjects, one code each.
- The three randomization tables agree; the analysis-table `Levels` equal `intake`/`told` for 144 of 144 sessions.
- `LaboratoryLog.xlsx`: 149 rows, 144 transcribed. Not transcribed: the rows of P1200, P12000, P1600 and P390 (dropouts, no recording here) and P7 `S0 (pre-COVID)`, and the columns `Date` and `TOTAL Time`. Non-empty cells transcribed: session length 144, cap size 144, interpolated channels 64, inclusion in analysis 46, observations 11.
- At the PR head, `sub-*_sessions.tsv` equals the expected table for 48 of 48 subjects, and `upstream_id` for 48 of 48 participants.

| subject | upstream | ses-01 intake / told | ses-02 intake / told | ses-03 intake / told | inclusion_in_analysis (session) |
|---|---|---|---|---|---|
| sub-001 | P1 | caffeinated / decaffeinated (Cond_2) | decaffeinated / decaffeinated (Cond_1) | decaffeinated / caffeinated (Cond_3) | ses-01 YES |
| sub-002 | P10 | decaffeinated / decaffeinated (Cond_1) | decaffeinated / caffeinated (Cond_3) | caffeinated / decaffeinated (Cond_2) | ses-01 YES |
| sub-003 | P11 | decaffeinated / caffeinated (Cond_3) | decaffeinated / decaffeinated (Cond_1) | caffeinated / decaffeinated (Cond_2) | ses-01 YES |
| sub-004 | P12 | decaffeinated / decaffeinated (Cond_1) | caffeinated / decaffeinated (Cond_2) | decaffeinated / caffeinated (Cond_3) | ses-02 YES |
| sub-005 | P13 | caffeinated / decaffeinated (Cond_2) | decaffeinated / decaffeinated (Cond_1) | decaffeinated / caffeinated (Cond_3) | ses-02 YES |
| sub-006 | P14 | decaffeinated / caffeinated (Cond_3) | caffeinated / decaffeinated (Cond_2) | decaffeinated / decaffeinated (Cond_1) | ses-02 YES |
| sub-007 | P15 | decaffeinated / decaffeinated (Cond_1) | caffeinated / decaffeinated (Cond_2) | decaffeinated / caffeinated (Cond_3) | ses-02 YES |
| sub-008 | P16 | decaffeinated / caffeinated (Cond_3) | caffeinated / decaffeinated (Cond_2) | decaffeinated / decaffeinated (Cond_1) | ses-02 YES |
| sub-009 | P17 | decaffeinated / caffeinated (Cond_3) | caffeinated / decaffeinated (Cond_2) | decaffeinated / decaffeinated (Cond_1) | ses-03 YES |
| sub-010 | P18 | decaffeinated / caffeinated (Cond_3) | caffeinated / decaffeinated (Cond_2) | decaffeinated / decaffeinated (Cond_1) | ses-03 YES |
| sub-011 | P19 | decaffeinated / decaffeinated (Cond_1) | caffeinated / decaffeinated (Cond_2) | decaffeinated / caffeinated (Cond_3) | ses-03 YES |
| sub-012 | P2 | decaffeinated / decaffeinated (Cond_1) | decaffeinated / caffeinated (Cond_3) | caffeinated / decaffeinated (Cond_2) | ses-01 YES |
| sub-013 | P20 | decaffeinated / decaffeinated (Cond_1) | decaffeinated / caffeinated (Cond_3) | caffeinated / decaffeinated (Cond_2) | ses-03 YES |
| sub-014 | P21 | decaffeinated / caffeinated (Cond_3) | decaffeinated / decaffeinated (Cond_1) | caffeinated / decaffeinated (Cond_2) | ses-03 YES |
| sub-015 | P2100 | decaffeinated / caffeinated (Cond_3) | decaffeinated / decaffeinated (Cond_1) | caffeinated / decaffeinated (Cond_2) | ses-01 REJECTED |
| sub-016 | P22 | caffeinated / decaffeinated (Cond_2) | decaffeinated / caffeinated (Cond_3) | decaffeinated / decaffeinated (Cond_1) | n/a |
| sub-017 | P23 | caffeinated / decaffeinated (Cond_2) | decaffeinated / decaffeinated (Cond_1) | decaffeinated / caffeinated (Cond_3) | ses-01 YES |
| sub-018 | P24 | decaffeinated / caffeinated (Cond_3) | caffeinated / decaffeinated (Cond_2) | decaffeinated / decaffeinated (Cond_1) | ses-01 YES |
| sub-019 | P25 | decaffeinated / caffeinated (Cond_3) | decaffeinated / decaffeinated (Cond_1) | caffeinated / decaffeinated (Cond_2) | ses-01 YES |
| sub-020 | P2500 | decaffeinated / caffeinated (Cond_3) | decaffeinated / decaffeinated (Cond_1) | caffeinated / decaffeinated (Cond_2) | ses-01 REJECTED |
| sub-021 | P26 | caffeinated / decaffeinated (Cond_2) | decaffeinated / caffeinated (Cond_3) | decaffeinated / decaffeinated (Cond_1) | ses-01 YES |
| sub-022 | P27 | caffeinated / decaffeinated (Cond_2) | decaffeinated / decaffeinated (Cond_1) | decaffeinated / caffeinated (Cond_3) | ses-01 YES |
| sub-023 | P28 | caffeinated / decaffeinated (Cond_2) | decaffeinated / caffeinated (Cond_3) | decaffeinated / decaffeinated (Cond_1) | ses-02 YES |
| sub-024 | P29 | decaffeinated / decaffeinated (Cond_1) | caffeinated / decaffeinated (Cond_2) | decaffeinated / caffeinated (Cond_3) | ses-02 YES |
| sub-025 | P3 | decaffeinated / decaffeinated (Cond_1) | decaffeinated / caffeinated (Cond_3) | caffeinated / decaffeinated (Cond_2) | ses-01 YES |
| sub-026 | P30 | decaffeinated / decaffeinated (Cond_1) | decaffeinated / caffeinated (Cond_3) | caffeinated / decaffeinated (Cond_2) | ses-02 YES |
| sub-027 | P3000 | decaffeinated / decaffeinated (Cond_1) | decaffeinated / caffeinated (Cond_3) | caffeinated / decaffeinated (Cond_2) | ses-01 REJECTED |
| sub-028 | P31 | decaffeinated / caffeinated (Cond_3) | decaffeinated / decaffeinated (Cond_1) | caffeinated / decaffeinated (Cond_2) | ses-02 YES |
| sub-029 | P3100 | decaffeinated / caffeinated (Cond_3) | decaffeinated / decaffeinated (Cond_1) | caffeinated / decaffeinated (Cond_2) | ses-01 REJECTED |
| sub-030 | P32 | caffeinated / decaffeinated (Cond_2) | decaffeinated / caffeinated (Cond_3) | decaffeinated / decaffeinated (Cond_1) | ses-02 YES |
| sub-031 | P3200 | caffeinated / decaffeinated (Cond_2) | decaffeinated / caffeinated (Cond_3) | decaffeinated / decaffeinated (Cond_1) | ses-01 REJECTED |
| sub-032 | P33 | decaffeinated / caffeinated (Cond_3) | decaffeinated / decaffeinated (Cond_1) | caffeinated / decaffeinated (Cond_2) | ses-03 YES |
| sub-033 | P34 | decaffeinated / decaffeinated (Cond_1) | caffeinated / decaffeinated (Cond_2) | decaffeinated / caffeinated (Cond_3) | ses-03 YES |
| sub-034 | P35 | decaffeinated / decaffeinated (Cond_1) | caffeinated / decaffeinated (Cond_2) | decaffeinated / caffeinated (Cond_3) | ses-03 YES |
| sub-035 | P36 | caffeinated / decaffeinated (Cond_2) | decaffeinated / decaffeinated (Cond_1) | decaffeinated / caffeinated (Cond_3) | ses-03 YES |
| sub-036 | P37 | decaffeinated / decaffeinated (Cond_1) | decaffeinated / caffeinated (Cond_3) | caffeinated / decaffeinated (Cond_2) | ses-03 YES |
| sub-037 | P38 | caffeinated / decaffeinated (Cond_2) | decaffeinated / decaffeinated (Cond_1) | decaffeinated / caffeinated (Cond_3) | n/a |
| sub-038 | P39 | caffeinated / decaffeinated (Cond_2) | decaffeinated / caffeinated (Cond_3) | decaffeinated / decaffeinated (Cond_1) | ses-01 YES |
| sub-039 | P4 | caffeinated / decaffeinated (Cond_2) | decaffeinated / caffeinated (Cond_3) | decaffeinated / decaffeinated (Cond_1) | ses-01 YES |
| sub-040 | P40 | decaffeinated / caffeinated (Cond_3) | caffeinated / decaffeinated (Cond_2) | decaffeinated / decaffeinated (Cond_1) | ses-01 YES |
| sub-041 | P41 | decaffeinated / decaffeinated (Cond_1) | decaffeinated / caffeinated (Cond_3) | caffeinated / decaffeinated (Cond_2) | ses-01 YES |
| sub-042 | P5 | decaffeinated / caffeinated (Cond_3) | caffeinated / decaffeinated (Cond_2) | decaffeinated / decaffeinated (Cond_1) | ses-01 YES |
| sub-043 | P500 | decaffeinated / caffeinated (Cond_3) | caffeinated / decaffeinated (Cond_2) | decaffeinated / decaffeinated (Cond_1) | ses-01 REJECTED |
| sub-044 | P6 | decaffeinated / caffeinated (Cond_3) | decaffeinated / decaffeinated (Cond_1) | caffeinated / decaffeinated (Cond_2) | ses-01 YES |
| sub-045 | P7 | caffeinated / decaffeinated (Cond_2) | decaffeinated / caffeinated (Cond_3) | decaffeinated / decaffeinated (Cond_1) | ses-01 YES |
| sub-046 | P8 | decaffeinated / decaffeinated (Cond_1) | caffeinated / decaffeinated (Cond_2) | decaffeinated / caffeinated (Cond_3) | ses-01 YES |
| sub-047 | P9 | caffeinated / decaffeinated (Cond_2) | decaffeinated / decaffeinated (Cond_1) | decaffeinated / caffeinated (Cond_3) | ses-01 YES |
| sub-048 | P900 | caffeinated / decaffeinated (Cond_2) | decaffeinated / decaffeinated (Cond_1) | decaffeinated / caffeinated (Cond_3) | ses-01 REJECTED |

**Coverage.** 288 of 288 recordings, 48 of 48 subjects, 144 of 144 sessions, and all 149 rows of `LaboratoryLog.xlsx`.
