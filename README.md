# TaqMan Primer/Probe Validator — LASV edition

![License](https://img.shields.io/badge/license-GPL--3.0--or--later-blue) ![Snakemake](https://img.shields.io/badge/snakemake-%E2%89%A59.27-brightgreen) ![Platform](https://img.shields.io/badge/platform-linux--64-lightgrey)

[한국어 README](README.ko.md)  ·  Nipah edition: branch [`nipah`](https://github.com/CHOICHI-HWAN/TaqmanPrimerProbeValidator/tree/nipah)

This tool measures **how well a TaqMan primer/probe set detects the known genomes of a virus** (Lassa virus, LASV), and presents the result in an interactive dashboard.
Use it when you design a new set or check an existing kit: *"what fraction of the known genomes does this set detect, and which lineages does it miss?"*

The LASV edition handles the two genome segments (S and L); genomes and metadata come from the public Nextstrain dataset. A Nipah edition lives on the `nipah` branch.

Detailed documentation (pipeline steps, settings, dashboard features, directory layout): [docs/PIPELINE.md](docs/PIPELINE.md)

## Features

1) **Exact mismatch counting.** the engine's reported primer text hides mismatches toward the 5′ end and sites its seed step misses. Every site is therefore recounted on the **genome bases**, and chichipes and an independent genome scan are both run (the better result is kept). A probe only counts when it lies inside the amplicon.

   <details><summary><b>▶ Example: real cases from this tool's results</b></summary>

   Each square is one base of a primer (5′ → 3′); **grey** = matches the genome, **red** = does not. No sequences are drawn (see [What is not in this repository](#what-is-not-in-this-repository)). Generated from the pipeline's own results by [`docs/make_examples.py`](docs/make_examples.py).

   **① A mismatch that the engine's report does not show.** the engine's report text is the primer itself, so only mismatches inside its 3′ seed appear in it. The recount on the genome bases finds the second mismatch toward the 5′ end, and the genome no longer passes the ≤ 1 rule. (In this data, 42 genomes of this set behave like this.)

   ![A mismatch hidden in the engine's report](docs/media/example_hidden_mismatch.svg)

   **② A binding site that chichipes misses.** chichipes found no amplicon in this genome at all, so on its own it would count the genome as *not detected*. The independent whole-genome scan finds a primer pair (1 mismatch each, 3′ ends intact) with an exact probe inside the amplicon. (In this data, 28 genomes of this set behave like this; 82 over all sets.)

   ![A site chichipes misses](docs/media/example_missed_site.svg)

   </details>

2) **A simple, explicit pass/fail rule.** *Validated* = forward and reverse primer each ≤ 1 mismatch with an intact 3′ end **and** an exact probe match. Genomes that bind but only just miss the rule are shown separately (“caution”).

3) **Host-aware coverage.** Coverage is counted on **human-derived genomes by default**; switch to animal, unknown or all with one click. Laboratory-host genomes are excluded everywhere.

4) **Resolved by lineage (LI–LVII).** Coverage per lineage, strand-normalised multiple alignment of the amplicon with F/Probe/R positions, reference coordinates and a nucleotide-diversity (π) track.

5) **Panels of several sets.** Group sets, see the union coverage, and detect **cross-binding** (set 1’s forward primer with set 2’s reverse primer).

6) **Standard-material check** including partial matches (red = probe or primer 3′-end mismatch, yellow = tolerated primer mismatch), self-/cross-dimer and hairpin screening, gene-conservation view, Excel import/export.

7) **Self-testing.** `./test.sh` runs synthetic genomes with a known answer through the real chichipes; `./test.sh --full` also audits the real results.

8) **Design and re-design.** A probe-design card per set (own TaqMan rules + Primer3, IUPAC codes, host scope, every candidate validated with the real pipeline), and a lineage-wise **re-design** page (varVAMP, PrimerHunter) that reports which designs together cover a lineage (set cover).

9) **Overlap of panels.** A coverage **Venn diagram** (union, intersection, every overlap and the genomes no set catches) for any sets/groups, overall or per lineage.

10) **Easy to navigate.** Group → set tree with variants folded into their parent and duplicate-sequence marks, collapsible sidebar, back/forward on every page, section jump bar in the set view, your own *adopt / hold / reject* mark per set, a LASV ⇄ NiV switch and the ICTV taxonomy (Realm … Genus, Species) of each virus.

11) **Primer mapping map.** One reference genome with its genes, the **standard materials placed on it with blastn**, and the F / Probe / R binding of the sets you pick (drag a set to reorder the rows, Geneious-style colours), with a **coverage curve** under it: how many genomes pass as the tolerated number of mismatches grows, overall or per lineage.

12) **Coverage-first re-design and genome details.** A re-design tool that picks F / R / Probe so that the genomes passing *this pipeline's own rule* are as many as possible (standard material: ignore / prefer / require), a metadata line (when · where · lineage · host) in the genome window, and — for segmented viruses — a draft **S + L link** by strain name so the segments can be read together.

13) **Fast scan engine.** `chichipes scan` and `chichipes probedesign` reproduce the Python whole-genome scan and probe design result for result (checked on every set), about 100× faster. Switch with `scan_engine: python | chichipes`; the **Engine check** page compares the two.

## Schematic

![Schematic](docs/schematic/pipeline_schematic.svg)

## Interactive dashboard

![Overview](docs/media/overview.png)

![Alignment](docs/media/alignment.png)

<details><summary>Animated tour (host scope · set detail · standard materials)</summary>

![Host scope](docs/media/host-scope.gif)

![Set detail](docs/media/set-detail.gif)

![Standard materials](docs/media/standard-match.gif)

</details>

<details open><summary>What is new in 0.21 (navigation · detail pop-ups · probe design · re-design and Venn)</summary>

**Group → set tree, ICTV taxonomy, LASV ⇄ NiV switch, back/forward, collapsible sidebar**

![Navigation and overview](docs/media/nav-overview.gif)

**Detail pop-ups: copy, save as image, fit to content, minimise, maximise**

![Detail pop-up](docs/media/detail-modal.gif)

**Probe design card: candidates, real validation under each candidate, alignment of that probe**

![Probe design](docs/media/probe-design.gif)

**Lineage-wise re-design (varVAMP / PrimerHunter) and the coverage Venn diagram**

![Re-design and Venn](docs/media/redesign-venn.gif)

</details>

*(Vendor names, primer/probe/standard sequences and standard-material names are blurred in these screenshots with `docs/demo_blur.js`.)*

## Installation

### Current version

Code: **v0.37.1**   ·   Tested on Ubuntu 24.04, x86_64

### Requirements

| | |
|---|---|
| conda / mamba / micromamba | creates the environment (snakemake, mafft, pixy, htslib …) |
| **chichipes** | **the search engine (single binary, MFEprimer 4.2.4 compatible); `./setup.sh` downloads it (steps 3–4 below)** |
| internet | genome download; the optional tree viewer |
| Chrome (optional) | only for the PDF report export |
| blastn (optional) | places the standard materials on the reference (mapping map, standard representativeness); without it the mafft placement is used |

**1)  Get the code**

```bash
git clone https://github.com/CHOICHI-HWAN/TaqmanPrimerProbeValidator.git
cd TaqmanPrimerProbeValidator
```

**2)  Create the environment** (downloads chichipes in step 4; safe to re-run)

```bash
./setup.sh                       # = mamba env create -f environment.yml, then records the paths in config/config.yaml
conda activate primer_validation # only needed to run snakemake yourself; ./start.sh does not need it
```

**3)  Get chichipes** — the search engine, a single binary (Rust; compatible with MFEprimer 4.2.4: same commands, same output files, same numbers, usually tens to hundreds of times faster).
`./setup.sh` downloads the release for your computer from this repository's [Releases](https://github.com/CHOICHI-HWAN/TaqmanPrimerProbeValidator/releases) (tags `chichipes-v*`, Linux / macOS / Windows, checked against `SHA256SUMS.txt`) into `tools/chichipes/`. You can also download it yourself:

```bash
tar xzf chichipes-v0.8.2-linux-amd64.tar.gz
chmod +x chichipes && ./chichipes version     # prints the version if it works
```

**4)  Tell the pipeline where chichipes is** (nothing to do after `./setup.sh`; otherwise any one of these):

- `./setup.sh --chichipes /path/to/chichipes --yes`
- set `mfeprimer_bin: "/path/to/chichipes"` in `config/config.yaml` (the key keeps its old name so existing configs keep working)
- type it on the dashboard’s **Analysis Parameters** page (it is executed once to check it)
- export `MFEPRIMER_BIN=/path/to/chichipes`
- leave it empty to use `tools/chichipes/chichipes` or a `chichipes` on `PATH`

**5)  Check the installation** (about 10 seconds; every line should be ✔)

```bash
./test.sh
```

**6)  Optional: tree viewer** (used by the “Nextstrain tree” card; MIT-licensed, so it is not bundled)

```bash
curl -L -o webapp/static/vendor/peartree.bundle.min.js \
  https://github.com/artic-network/peartree/releases/latest/download/peartree.bundle.min.js
```

## Windows and macOS

The tool was developed and tested on **Linux (Ubuntu 24.04)**. The Docker setup below was tested on Linux only. A trial run on **Windows 11 with WSL2** (Ubuntu) completed the analyses of nearly every edition; Docker Desktop on Windows and any run on macOS are still untested — please report problems.

| system | how |
|---|---|
| **Windows** (10/11) | **Docker Desktop** (recommended, below) or **WSL2** (then follow the Linux steps inside Ubuntu). Native Windows is not supported: mafft, htslib and pixy have no Windows builds. |
| **macOS** (Intel / Apple silicon) | **Docker Desktop** (below), or natively with Miniforge: `./setup.sh` (it downloads the macOS build of chichipes) (untested; if the environment step fails, use Docker). |
| **Linux** | the Installation steps above, or Docker. |

**WSL2 on Windows 11** (PowerShell as administrator, then inside Ubuntu follow the Linux steps above):

1. `wsl --install -d Ubuntu`, then restart the PC. (A named release such as `Ubuntu-24.04` fails with "invalid distribution name" on older Windows 11 builds such as 21H2.)
2. `wsl --update`.
3. Open the Ubuntu window once and create your user name and password; until then the `wsl` command looks stuck.
4. Large genomes (MPXV, VARV) need several GB per job and WSL gets only half of the PC's memory by default. If a job is killed for lack of memory, run it with fewer parallel jobs (`snakemake --cores 2`, or `--cores 1`), or raise the limit: write `[wsl2]` and `memory=20GB` into `%UserProfile%\.wslconfig`, then `wsl --shutdown` and start Ubuntu again.
5. The PDF report button needs Chrome, which WSL does not have by default.

**With Docker** (the container is Linux and downloads the **linux-amd64** chichipes while the image is built, on Windows/macOS too; Apple-silicon Macs run it through emulation, which is slower):

```bash
git clone https://github.com/CHOICHI-HWAN/TaqmanPrimerProbeValidator.git && cd TaqmanPrimerProbeValidator
docker compose run --rm app ./test.sh                                 # check the installation
docker compose up --build                                             # dashboard at http://localhost:8765
```

Your `config/`, `data/` and `output/` stay in the project folder (it is mounted into the container); the port is published on this computer only. On Linux with a user id other than 1000 run `export UID GID=$(id -g)` first. Run the pipeline in the container with `docker compose run --rm app snakemake --cores 4`.

## Running the tool

*Required input:* one or more **primer/probe sets** (and, optionally, **standard-material** sequences). The genomes are downloaded for you.

**Start the dashboard** — the interface is in Korean by default; the **EN** button at the top switches it to English.

```bash
./start.sh            # http://localhost:8765   (127.0.0.1 only — there is no login)
```

**Enter your primer/probe sets** on the dashboard page **📝 Primer input / manage** (Excel download/upload supported), or edit `config/primers.tsv` (tab-separated):

| column | meaning |
|---|---|
| `primer_name` | display name (a permanent id `P001, P002 …` is assigned on save) |
| `segment` | `S` or `L` |
| `forward_primer`, `reverse_primer`, `probe` | 5′→3′ sequence, IUPAC degenerate bases allowed |
| `fluorophore`, `source`, `remark` | dye, origin (vendor / paper), free note |
| `proceed` | `True` = include in the analysis |

**Download the genomes and analyse everything** — use the buttons **Update Data** and **Re-run Analysis** in the sidebar, or on the command line:

```bash
snakemake --cores 4
```

**Re-run a single set**

```bash
snakemake --cores 4 output/primers/P001/final/validated_ids.txt
```

**Analyse one new set quickly** (no pipeline run): sidebar **+ New Primer Set Analysis**.

**Choose the host scope** — sidebar “Host scope” (human · animal · unknown · all). The same choice is available to scripts:

```bash
curl 'http://localhost:8765/api/sets?host=animal'
```

**Literature primers** — sidebar **📚 Literature primers**: a list of this virus's TaqMan primer/probe sets collected from papers, with the source of each. The list starts empty and is stored only on your computer (`config/literature/<virus>.tsv`, git-ignored). Every entry needs a source; “verified against the paper” can only be ticked together with the place where you checked it (e.g. a table), and everything else is shown as *unverified*. One click adds an entry to the analysis list.

**Open the dashboard from another computer on a trusted network**

```bash
python3 webapp/server.py --host 0.0.0.0 --port 8765
```

## Output

| file | content |
|---|---|
| `output/summary/summary.tsv` | coverage and validated % per set (primary host scope, column `host_scope`) |
| `output/summary/summary_by_lineage.tsv` | validated genomes per lineage (LI–LVII) |
| `output/summary/group_summary.tsv` | union coverage of each panel |
| `output/primers/<ID>/alignment/mismatch_table.tsv` | per genome: F / probe / R mismatches, 3′-end status, positions |
| `output/primers/<ID>/final/validated_ids.txt` | accessions that pass |
| `output/primers/<ID>/msa/msa.json` | amplicon alignment shown in the dashboard |

## What is not in this repository

Primer, probe, standard-material and genome (FASTA) **sequences and analysis results are kept out of version control** — they live in `config/`, `data/` and `output/`, which are git-ignored,
and `tests/test_no_sequences_in_repo.py` checks automatically and fails if a sequence slips in. Tests generate their nucleotide strings (`tests/seqgen.py`). Vendor names in this public copy are neutral (VendorA …).

## Third-party software, data and limitations

**Licence.** This project's GPL-3.0-or-later licence covers the code written for it. It does not apply to the software and data below. Details: [THIRD_PARTY_LICENSES.md](THIRD_PARTY_LICENSES.md).

- **chichipes** is this project's own search engine (GPL-3.0-or-later, released separately under the tags `chichipes-v*`; MFEprimer is not used or included). It was written from published thermodynamics and black-box comparison with MFEprimer 4.2.4, without using or decompiling MFEprimer code.
- **Genome data** are downloaded at run time and are not stored in this repository. LASV genomes and metadata come from Nextstrain (data.nextstrain.org, GenBank-derived). Nextstrain notes that some records are included with the data providers' permission before publication, so being public does not mean unrestricted reuse or redistribution: acknowledge the original sequence submitters (the `authors` column) and cite Nextstrain when you publish results, and check the terms before redistributing the downloaded sequences or metadata.

**Limitations — in silico only.** The results are computational predictions from known genome sequences and the stated rules (each primer ≤ 1 mismatch with an intact 3′ end, probe an exact match inside the amplicon). They **cannot show whether a set really binds, amplifies or detects in a reaction**: that also depends on reaction conditions, polymerase and chemistry, secondary structure, template quality and amount, and on genomes that are missing from the database or contain sequencing errors. Coverage is relative to the genomes that happen to be available (biased towards what has been sequenced, and where), and is not an estimate of clinical sensitivity or specificity. Confirm every set experimentally before any diagnostic use. For research use only.

## Citation

There is no publication for this tool yet. Please cite the software as below, **and** the tools it builds on.

**This software** — on GitHub, **“Cite this repository”** (right sidebar, built from [CITATION.cff](CITATION.cff)) gives APA and BibTeX; or use:

```bibtex
@software{choi_taqman_primer_probe_validator_2026,
  author  = {Choi, Chihwan},
  title   = {TaqMan Primer/Probe Validator},
  year    = {2026},
  version = {0.37.1},
  url     = {https://github.com/CHOICHI-HWAN/TaqmanPrimerProbeValidator}
}
```

**Tools it builds on:** **chichipes** (MFEprimer-4.2.4 compatible engine, this project) and its reference **MFEprimer-3.0** (Wang K, et al. *Nucleic Acids Res.* 2019, doi:10.1093/nar/gkz351), MAFFT (Katoh & Standley 2013), pixy (Korunes & Samuk 2021), Snakemake (Mölder et al. 2021), Nextstrain (Hadfield et al. 2018).

Third-party licences: [THIRD_PARTY_LICENSES.md](THIRD_PARTY_LICENSES.md) · [CHANGELOG.md](CHANGELOG.md) · [GPL-3.0-or-later](LICENSE)
