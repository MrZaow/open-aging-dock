<!-- task_key=pk_cmax_audit:cd38_BROAD_04024 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Sirtinol -> CD38 (`cd38_BROAD_04024`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Regulatory Status and PK Data Availability
- **Identity & Status**: Preclinical naphthol-benzamide sirtuin tool (`BROAD_04024`, `(R)-sirtinol`, PubChem `CID 1376646`, `UXJFDYIHRJGPFS-GOSISDBHSA-N`, `CHEMBL380797`, `max_phase=None`, `oral=false`). OpenFDA returned not found; ClinicalTrials.gov v2 returned `0` trials.
- **PK Gaps**: Zero human PK (`Cmax`, oral `%F`, `fu`, `t1/2`, `CL`) and zero quantitative ChEMBL animal PK parameters exist. A 2025 DIPG study qualitatively detected sirtinol in mouse brain by LC-MS/MS, without quantitative `Cmax`, `%F`, or `fu` data, and reviews emphasize poor PK/bioavailability (`PMID:42038401`, `PMID:42931143`).

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL380797`)**: `MW 394.47`, **`ALogP 5.79`** (`1` Ro5 violation), `PSA 61.69 Å²`, `HBD 2`, `QED 0.42`, `97` bioactivities (`37` with `pChEMBL`), `0` `hERG` hits.
- **Targets vs. CD38**: Zero `CD38` bioactivity (`-10.701 kcal/mol` docking only, `md_verdict: null`). Displays weak micromolar inhibition across **`SIRT2` (`IC50 = 7,620 nM` `PMID:37939864`; `38,000–103,400 nM` `PMID:16302818`, `PMID:21306906`, `PMID:24340169`)**, **`SIRT1` (`IC50 = 37,000–131,000 nM`)**, neutrophil elastase release (`IC50 = 1,920 nM`, `PMID:37939864`), and *P. falciparum* (`IC50 = 9,000–12,900 nM`, `PMID:18212103`, `PMID:28241112`).
- **Toxicity / Chelation**: Normal neonatal foreskin fibroblasts tolerated `>25,000 nM` (`PMID:18212103`); glioma MTT `IC50` was `33.9–39.3 µM`. Functions as a `3:1` tridentate `Fe3+` chelator depleting labile iron and driving oxidative stress at `~30–50 µM` (`PMID:37397370`, `PMID:42729990`).

## 3. Conclusion
- High lipophilicity (`ALogP 5.79`), absent human/quantitative PK, weak micromolar-only pharmacology (`7.6–131 µM`), iron-chelation liability, and zero `CD38` hits dictate `PK_LOW_EXPOSURE`.