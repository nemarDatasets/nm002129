"""Session conditions and laboratory log of Zenodo 4500849 vs the nm002129 tables (receipt).

python 2026-12-24_session-conditions.py <nm002129 clone> <.set prefix dir> <Zenodo API record JSON> <code.zip> <LaboratoryLog.xlsx>

<.set prefix dir> holds, for each annexed .set of the clone, the first 8192 bytes of its annex object,
named by the annex key:
    curl -r 0-8191 -o <dir>/<key> https://nemar.s3.us-east-2.amazonaws.com/nm002129/objects/<key>
The JSON is https://zenodo.org/api/records/4500849; code.zip and LaboratoryLog.xlsx are files of that record.
Reads only the paths given (pandas + openpyxl); prints labels and counts, no signal values.
"""

import hashlib
import io
import json
import re
import subprocess
import sys
import zipfile
from pathlib import Path

import pandas as pd

RANDOMIZATION = "code/Randomization/RandomOrder_08-06-21_1352_MM_All.xlsx"
EARLIER = ("code/Randomization/RandomOrder_08-06-21_1352_MM.xlsx", "code/Randomization/RandomOrder_08-06-21_1352.xlsx")
ANALYSIS = "code/AnalysesFigures/Data/CAFEEG_GNG_N2_Full_08-11-2021_11-26.xlsx"
# Correspondance column of the randomization table -> (intake, told)
CORRESPONDANCE = {
    "Give-DECA/told DECA": ("decaffeinated", "decaffeinated"),
    "Give-CAF/told-DECA": ("caffeinated", "decaffeinated"),
    "Give-DECA/told-CAF": ("decaffeinated", "caffeinated"),
}
LEVELS = {("caffeinated", "decaffeinated"): "GC-TD", ("decaffeinated", "decaffeinated"): "GD-TD", ("decaffeinated", "caffeinated"): "GD-TC"}
LOG_COLUMNS = {  # LaboratoryLog.xlsx column -> sessions.tsv column
    "Session length (hours)": "session_length",
    "CapSize": "cap_size",
    "Interpolated channels": "interpolated_channels",
    "Inclusion in analysis": "inclusion_in_analysis",
    "Observations": "observations",
}
SESSION_COLUMNS = ["session_id", "condition", "intake", "told", *LOG_COLUMNS.values()]


def git(clone: Path, *args: str) -> str:
    return subprocess.run(["git", "-C", str(clone), *args], capture_output=True, text=True, check=True).stdout


def text(value: object) -> str:
    if pd.isna(value):
        return "n/a"
    if isinstance(value, float):
        return f"{value:g}"
    return " ".join(str(value).split())


def build(clone: Path, prefixes: Path, record_json: Path, code_zip: Path, lab_log: Path) -> tuple[dict, pd.DataFrame]:
    """Return {sub: upstream code} and the expected sessions table (one row per BIDS session)."""
    checksums = {f["key"]: f["checksum"] for f in json.loads(record_json.read_text("utf8"))["files"]}
    for path in (code_zip, lab_log):
        md5 = "md5:" + hashlib.md5(path.read_bytes()).hexdigest()
        assert md5 == checksums[path.name], f"{path.name}: {md5} != record {checksums[path.name]}"
    codes: dict[str, set[str]] = {}
    for path in git(clone, "ls-files", "*.set").split():
        key = git(clone, "cat-file", "-p", f"HEAD:{path}").strip().rsplit("/", 1)[-1]
        assert int(re.search(r"-s(\d+)--", key).group(1)) > 8192, key
        head = (prefixes / key).read_bytes()
        assert len(head) == 8192, key
        (original,) = re.findall(r"Original file: [^\x00]*\\(P\d+)_S(\d)_(GNG|RVIP)\.bdf", head.decode("utf-16-le", "replace"))
        sub, ses, task = re.match(r"sub-(\d+)/ses-(\d+)/eeg/sub-\d+_ses-\d+_task-(GNG|RVIP)_eeg\.set$", path).groups()
        assert (int(ses), task) == (int(original[1]), original[2]), (path, original)
        codes.setdefault(sub, set()).add(original[0])
    assert all(len(c) == 1 for c in codes.values()), codes
    upstream = {sub: c.pop() for sub, c in sorted(codes.items())}

    archive = zipfile.ZipFile(code_zip)
    orders = pd.read_excel(io.BytesIO(archive.read(RANDOMIZATION)), index_col="PARTICIPANTS_SESSIONS")
    for name in EARLIER:
        earlier = pd.read_excel(io.BytesIO(archive.read(name)), index_col="PARTICIPANTS_SESSIONS")
        assert (earlier.CONDITIONS == orders.CONDITIONS.loc[earlier.index]).all(), name
    assert orders.groupby("CONDITIONS").Correspondance.nunique().eq(1).all()
    analysis = pd.read_excel(io.BytesIO(archive.read(ANALYSIS)), sheet_name="Final")
    levels = dict(zip(analysis.Files.str.extract(r"^(P\d+_S\d)_GNG")[0], analysis.Levels))

    log = pd.read_excel(lab_log, sheet_name="ALL")
    log = log.set_index(log.Participant + "_" + log.Session.str.strip())
    rows = []
    for sub, code in upstream.items():
        for ses in sorted({p.split("/")[1] for p in git(clone, "ls-files", f"sub-{sub}/*.set").split()}):
            name = f"{code}_S{int(ses[4:])}"
            condition, correspondance = orders.loc[name, ["CONDITIONS", "Correspondance"]]
            intake, told = CORRESPONDANCE[correspondance]
            assert levels[name] == LEVELS[intake, told], (name, levels[name])
            row = {"sub": sub, "upstream": name, "session_id": ses, "condition": condition, "intake": intake, "told": told}
            row |= {new: text(log.loc[name, old]) for old, new in LOG_COLUMNS.items()}
            rows.append(row)
    return upstream, pd.DataFrame(rows)


def main() -> None:
    clone, prefixes, record_json, code_zip, lab_log = (Path(p) for p in sys.argv[1:6])
    print("nm002129 HEAD:", git(clone, "rev-parse", "HEAD").strip())
    upstream, sessions = build(clone, prefixes, record_json, code_zip, lab_log)
    print(f"code.zip and LaboratoryLog.xlsx md5 = record checksums: True")
    print(f".set prefixes read: {len(git(clone, 'ls-files', '*.set').split())}; each names one original "
          f"P<code>_S<n>_<task>.bdf whose session and task equal the BIDS path; {len(upstream)} subjects, one code each")
    print(f"randomization {RANDOMIZATION}: CONDITIONS equal on the rows of {', '.join(EARLIER)}")
    print(f"{ANALYSIS} (sheet Final) Levels equal intake/told for {len(sessions)} of {len(sessions)} sessions")
    log = pd.read_excel(lab_log, sheet_name="ALL")
    used = set(sessions.upstream)
    unused = log[~(log.Participant + "_" + log.Session.str.strip()).isin(used)]
    print(f"LaboratoryLog.xlsx: {len(log)} rows; {len(used)} transcribed; not transcribed: "
          f"{sorted(set(unused.Participant + ' ' + unused.Session))}; column Date and TOTAL Time not transcribed")

    print("\n| subject | upstream | ses-01 intake / told | ses-02 intake / told | ses-03 intake / told | inclusion_in_analysis (session) |")
    print("|---|---|---|---|---|---|")
    for sub, group in sessions.groupby("sub"):
        cells = [f"{r.intake} / {r.told} ({r.condition})" for r in group.itertuples()]
        inclusion = "; ".join(f"{r.session_id} {r.inclusion_in_analysis}" for r in group.itertuples() if r.inclusion_in_analysis != "n/a")
        print(f"| sub-{sub} | {upstream[sub]} | {' | '.join(cells)} | {inclusion or 'n/a'} |")
    print("\nnon-empty log cells per column:", {c: int((sessions[c] != "n/a").sum()) for c in LOG_COLUMNS.values()})

    equal = 0
    for sub, group in sessions.groupby("sub"):
        path = clone / f"sub-{sub}" / f"sub-{sub}_sessions.tsv"
        if path.exists():
            written = pd.read_csv(path, sep="\t", dtype=str, keep_default_na=False)
            equal += int(written.equals(group[SESSION_COLUMNS].reset_index(drop=True).astype(str)))
    participants = pd.read_csv(clone / "participants.tsv", sep="\t", dtype=str, keep_default_na=False)
    upstream_ok = 0
    if "upstream_id" in participants:
        upstream_ok = int((participants.upstream_id == participants.participant_id.str[4:].map(upstream)).sum())
    print(f"\nat this commit: sub-*_sessions.tsv equal to the table above for {equal} of {len(upstream)} subjects; "
          f"participants.tsv upstream_id equal for {upstream_ok} of {len(upstream)}")


if __name__ == "__main__":
    main()
