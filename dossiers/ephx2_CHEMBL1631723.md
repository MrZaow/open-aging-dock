## Tier 1 Primary Audit: Progerinin (`CHEMBL1631723`) vs. Soluble Epoxide Hydrolase (`EPHX2` / `CHEMBL2409`)

### 1. Candidate & Target Identity
- **Compound:** Progerinin (`SLC-D011`, `CHEMBL1631723`, PubChem CID `46220467`, **CAS `2249696-72-6`**), molecular formula $\text{C}_{23}\text{H}_{22}\text{O}_4$, MW `362.43 Da`, `XLogP 4.6`, PSA `48.67 Å²`, `0` Lipinski Ro5 violations, QED `0.6363`.
- **Target:** Bifunctional epoxide hydrolase 2 (`sEH` / `EPHX2`, `CHEMBL2409`, **`UniProt: P34913`**).
- **Commercial / Regulatory Status:** Investigational **Phase 2** small molecule (PRG S&T / Sentynl Therapeutics). **Not FDA/EMA-approved and not available OTC** as a systemic drug (available only as a research reagent; an exploratory topical serum study appeared in 2025).

---

### 2. Target Novelty & Structural Rationale
- **Literature & ChEMBL Novelty:** Complete novelty against `EPHX2`. ChEMBL contains `0` nM/uM potency records for `CHEMBL1631723` against `CHEMBL2409` (`UniProt: P34913`), and only two non-target assay records (`CHEMBL1629471`: `33.8%` inhibition in B16-F10 and `-12.53%` ADMET activity). Published peer-reviewed studies characterize Progerinin exclusively as a **progerin–lamin A protein–protein interaction inhibitor** (`PMID: 33398110`, *Commun Biol* 2021; cardiac rescue in HGPS mice `PMID: 37174632`, 2023), with **no prior published link to sEH/EPHX2** (no experimental EPHX2 `IC50` or `Ki` reported).
- **Docking & Pocket Geometry:** Consensus docking score is **`-11.467 kcal/mol`** (`conf1`: `-11.12 kcal/mol`; `conf2`: `-11.815 kcal/mol`) with `10` contacts (`2` polar) engaging canonical `EPHX2` hydrolase active-site residues (`ASP335_A`, `TYR383_A`, `TYR466_A`, `TRP336_A`, `LEU408_A`, `MET419_A`, `LEU499_A`, `PHE267_A`, `PHE387_A`, `TRP525_A`). `max_tanimoto = 0.1839` confirms a structurally novel scaffold relative to known `EPHX2` inhibitors, though **`md_verdict` is `null`** (no molecular dynamics stability confirmation yet).

---

### 3. Pharmacokinetics, Oral Bioavailability (%F), and Unbound Cmax vs. Affinity
- **Preclinical PK (`PMID: 33398110`):** Optimized from rapid-clearance precursor `JH4`, Progerinin achieved **~70% oral bioavailability (`%F`)** in mouse PK studies and extended HGPS mouse lifespan at `50 mg/kg/day` PO (`20 mg/kg` IP twice weekly).
- **Human Clinical Dosing & PK Gap:** Evaluated in three ClinicalTrials.gov entries—all currently **`hasResults: False`**:
  - **`NCT04512963`** (Phase 1 SAD/MAD + food effect in healthy volunteers, `COMPLETED`)
  - **`NCT06775041`** (Phase 2 HGPS dose-optimization/PK/safety, `500–1500 mg/day` PO split BID via sachets alone or + lonafarnib, `COMPLETED`)
  - **`NCT05847179`** (Phase 2 Werner Syndrome open-label safety/tolerability, `RECRUITING`)
- **Exposure vs. Affinity Assessment:** Because human `Cmax`, `AUC`, `t1/2`, human `%F`, and unbound fraction (`fu`) remain unpublished (`hasResults: False`), **unbound human plasma `Cmax,u` cannot be quantified**. Given `XLogP 4.6`, substantial plasma protein binding is expected, which could reduce `Cmax,u` below the low-`nM` to sub-`uM` range typically required even if docking (`-11.467 kcal/mol`) translates to nanomolar `Ki`.

---

### 4. Clinical Safety & Regimen Classification
- **Safety Profile:** Preclinical literature (`PMID: 33398110`, `PMID: 37174632`) reports favorable tolerability without flagged hERG cardiotoxicity, and Phase 1 (`NCT04512963`) plus Phase 2 HGPS (`NCT06775041`) completed without public clinical holds or black-box warnings. However, human TEAE, SAE, DLT, DILI, and QTc/hERG margins remain unpublished/proprietary (`hasResults: False`). Coumarin-derived scaffolds also warrant monitoring for CYP-mediated metabolism and hepatic safety upon chronic dosing.
- **Regimen Fit:** **`CHRONIC_DAILY_CANDIDATE` (provisional / data-gated)** — Progerinin is formulated for chronic daily oral BID administration (`500–1500 mg/day`) rather than intermittent cytotoxic pulsing, making it conceptually compatible with chronic `EPHX2` geroprotection *if* human safety and exposure margins are confirmed.

---

### 5. Decision & Next Steps
**Verdict: `UNCERTAIN_NEEDS_DATA`** — High structural novelty (`max_tanimoto 0.1839`) and strong catalytic-pocket docking (`-11.467 kcal/mol` on `UniProt: P34913`), supported by ~70% preclinical oral `%F` and Phase 2 clinical advancement, but blocked from promotion until: (1) recombinant human `EPHX2` biochemical `IC50`/`Ki` (in `nM`/`uM`) and MD simulation confirm true target engagement, and (2) human Phase 1/2 PK (`Cmax`, `fu`, `%F`) and safety/DILI/hERG datasets from `NCT04512963` / `NCT06775041` become available.