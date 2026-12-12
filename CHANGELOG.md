# Changelog

All notable changes to this project are documented here. Format follows
[Keep a Changelog](https://keepachangelog.com/), versioning is `MAJOR.MINOR` starting at 0.1.

## [Unreleased]

### Changed
- Docs, guide, report and screen texts now describe the engine as **chichipes** (single Rust binary, MFEprimer 4.2.4 compatible; `setup.sh` downloads it from the GitHub release and checks `SHA256SUMS.txt`; the Dockerfile does the same). MFEprimer is no longer used or mentioned as a requirement.
- `scan_engine` is `python | chichipes` (`chichipes scan`); an older value `go` is read as `chichipes`. The committed default is `chichipes`, `mfeprimer_bin` is empty (auto: `$MFEPRIMER_BIN`, `tools/chichipes/chichipes`, `PATH`). The key names `mfeprimer_bin` / `mfeprimer_cpu` and the rule names are unchanged, so no result is recomputed.
- The **Engine check** page and `scripts/engine_check.py` compare chichipes (probe design and whole-genome scan) with the Python code.

### Removed
- The Go engines (`go/probedesign`, `go/scan`), the Go setup step and `docs/GO_PORT_CANDIDATES.md`; chichipes replaces them.

### Fixed
- Nipah: a fresh install had no clades (`NA`/unclassified) because the clade source `data/nextstrain/nipah_all.json` only came from the optional local Nextstrain build. Without it the pipeline now downloads the public Auspice JSON (`scripts/fetch_public_auspice.py`, profile `lineage.auspice_url`; same `clade_membership` as the local build for all 122 tips) once, and keeps going without clades (retrying after an hour) when offline. A locally built file always takes precedence.


## [0.1.1] - 2026-11-15

### Added
- `scripts/rank_top3.py`: ranks the top-3 sets per segment (coverage, then probe Tm). A set can rank only if its amplicon on the reference is <= 200 bp, its probe Tm is above both primers (MGB probes +10 C, rough) and it passes the hard design rule of `scripts/oligo_rules.py` (probe 5' end is not G with a FAM-like reporter). Other design rules (G>C in the probe, 4-base runs, GC clamp, F/R Tm difference, GC range, IUPAC codes near the primer 3' end, oligo multiplicity) and an amplicon-over-limit note are written as warnings into the remark of tool-made sets; a user's own sets keep their sequences, names and remarks.

## [0.1.0] - 2026-11-10

### Added
- **GTOV 에디션 첫 버전**: NiV 에디션(단일 게놈)을 바탕으로 만든 Mammarenavirus guanaritoense 검증 대시보드. 게놈과 메타데이터는 **NCBI Datasets API**(`NCBI taxon 3052307`, 공개 데이터; Pathoplexus에는 이 종이 없음)에서 받아 오며 (`scripts/fetch_ncbi_virus.py`, 프로파일 `source.type = "ncbi"`), 에볼라에는 클레이드 체계가 없어 **채집 국가별**로 묶습니다(리니지 열 = `country_lineage`). 참조 게놈은 RefSeq .
- 프라이머·표준물질 목록은 비어 있는 상태로 시작합니다(`config/primers.tsv`, `config/standards.tsv`).
