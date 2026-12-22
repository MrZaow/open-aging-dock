## Tier 1 Primary Audit: Motugivatrep (`CHEMBL5095073`) vs. sEH / EPHX2 (`CHEMBL2409`)

### 1. Compound Identity & Commercial / Regulatory Status
- **Name / Synonyms:** Motugivatrep (INN), `SJP-0132`, brand name *Avarept* (Mochida / Senju Pharmaceutical).
- **Identifiers:** `CHEMBL5095073`, PubChem CID `137350798`, CAS `920332-28-1`.
- **Physicochemical Properties:** MW `403.4 g/mol`, `XLogP = 3.7`, `RotatableBondCount = 2`, `QED = 0.7329`.
- **Commercial / OTC Availability:** Approved/marketed in Japan as a **prescription 0.3% ophthalmic suspension** for dry eye disease (DED); **not available OTC**. Research-grade chemical material is listed by specialty chemical vendors, but no oral pharmaceutical product exists.

---

### 2. Target Novelty & ChEMBL Pharmacology
- **Target:** Human soluble epoxide hydrolase (`EPHX2` / sEH, `CHEMBL2409`, UniProt `P34913`).
- **Literature Novelty:** EuropePMC/PubMed searches (`"motugivatrep" OR "SJP-0132" OR "920332-28-1"` combined with `EPHX2` / `epoxide hydrolase` / `sEH`) returned **0 hits**, confirming complete novelty of the `EPHX2` repurposing hypothesis.
- **ChEMBL Bioactivity & Known Mechanism:** `CHEMBL5095073` has **0 `nM` bioactivity records** (`IC50`/`Ki`) and **0 mechanism entries** in ChEMBL37 (`max_phase = 2.0`, `oral = false`). Published literature (`PMID:42749621`, `PMID:43113350`) establishes motugivatrep as a **selective TRPV1 ion channel antagonist** (evaluated with Cerep off-target ligand-binding profiling in `PMID:42749621`). Direct biochemical inhibition (`IC50` or `Ki`) against `CHEMBL2409` (`P34913`) is completely unverified experimentally.
- **Structural & Docking Profile:** `max_tanimoto = 0.2346` indicates a structurally novel scaffold relative to known `EPHX2` ligands. Consensus docking score is **`-11.261 kcal/mol`** (`conf1_kcal = -11.807`, `conf2_kcal = -10.716`), forming `13` total contacts (`4` polar) across `ASP335_A, ASP496_A, GLN384_A, LEU417_A, LEU499_A, MET419_A, PHE267_A, PHE497_A, TRP336_A, TRP525_A`. Molecular dynamics validation has not yet been run (`md_verdict: null`).

---

### 3. Human PK, Oral Bioavailability (%F) & Exposure Margin
- **Oral Bioavailability (`%F`) & First-Pass Metabolism:** **Unknown in humans.** Motugivatrep has been developed exclusively as a topical ophthalmic drop (`NCT04139122`, `NCT06717152`); no human oral PK, `%F`, or gut-liver first-pass clearance data are published.
- **Clinical Plasma `Cmax` vs. Predicted Affinity:** In Phase 1/2 SAD/MAD trial `NCT04139122` (`PMID:41554419`), topical ocular dosing yielded sub-nanomolar to low-nanomolar total plasma concentrations:
  - **0.3% single ocular dose:** mean `Cmax = 0.10228 ng/mL` (`~0.25 nM` total plasma at MW `403.4`).
  - **0.3% 4-week multiple ocular dose** (the Phase 3 QID regimen in `PMID:42824517` and `PMID:42936767`): mean `Cmax = 0.14077 ng/mL` (`~0.35 nM` total plasma; `AUC0-last = 0.32305 hr*ng/mL`).
  - **1% 4-week multiple ocular dose** (highest tested ocular strength): mean `Cmax = 0.63273 ng/mL` (`~1.57 nM` total plasma; single-dose 1% `Cmax = 0.69275 ng/mL` or `~1.72 nM`).
- **Exposure Gap:** An idealized thermodynamic conversion of `-11.261 kcal/mol` implies `Kd ~ 5.5 nM` (assuming uncalibrated docking accuracy). Even ignoring plasma protein binding (`XLogP = 3.7` suggests substantial protein binding, making unbound `Cmax` lower still), clinical 0.3% ocular total plasma `Cmax` (`0.35 nM`) is **~16-fold below** this idealized `5.5 nM` threshold and unlikely to engage systemic `EPHX2` meaningfully without an oral formulation.

---

### 4. Clinical Safety & Regimen Fit Classification
- **Clinical Safety:** No FDA black-box warning (`black_box_warning = 0` in ChEMBL37). In the 52-week Phase 3 open-label safety study (`PMID:42936767`, `n = 162`, 0.3% QID), TEAEs occurred in 45.1% and TRAEs in 14.8% (mostly mild; common ocular TRAE: eye discharge 3.1%; non-ocular TRAE: feeling cold 7.4%, reflecting peripheral TRPV1 modulation; 3 moderate non-ocular events resolved after discontinuation). The 8-week Phase 3 RCT (`PMID:42824517`, `n = 535`) and Phase 2b trial (`PMID:41352685`) likewise showed favorable tolerability.
- **Carcinogenicity & Class Caveat:** Negative for skin tumor promotion in a 7-week Tg-rasH2 mouse two-stage skin carcinogenesis assay up to `750 µg/animal/day` (`PMID:42422506`). However, systemic/oral exposure to TRPV1 antagonists carries a known class liability of on-target hyperthermia and impaired noxious heat sensation that has not been tested in humans for oral motugivatrep.
- **Regimen Fit Classification:** **`CHRONIC_DAILY_CANDIDATE`** *(provisional/conditional)*. Long-term 52-week QID human safety (`PMID:42936767`) supports chronic daily tolerability at ocular exposures (`Cmax ~ 0.35 nM`), and sustained `EPHX2` inhibition requires chronic daily coverage rather than `INTERMITTENT_PULSE_ONLY`. It is **not** `REJECTED_CLINICAL_SAFETY`, but systemic repurposing cannot advance without (1) MD stability testing, (2) biochemical `EPHX2` `IC50`/`Ki` confirmation on `P34913`, and (3) oral PK (`%F`, unbound `Cmax`) plus systemic thermoregulatory safety profiling.