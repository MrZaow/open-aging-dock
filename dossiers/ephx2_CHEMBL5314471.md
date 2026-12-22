## Tier 1 Primary Audit: Migoprotafib (`CHEMBL5314471`) on Soluble Epoxide Hydrolase (`EPHX2` / `CHEMBL2409`)

### 1. Verdict & Regimen Classification
- **Audit Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit:** `REJECTED_CLINICAL_SAFETY` (not suitable for `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` aging regimens).
- **Rationale:** Although migoprotafib shows strong in silico docking to the `EPHX2` catalytic pocket (`-11.533 kcal/mol`) and high chemical novelty (`max_tanimoto = 0.1579`), it is an unapproved, oncology-grade allosteric **SHP2 (`PTPN11`) inhibitor** with sub-nanomolar on-target potency (`IC50 < 1 nM`), cellular antiproliferative cytotoxicity (`IC50 = 0.32 uM`), and clinical dose-limiting, hematologic, and hepatic toxicities in Phase I cancer patients (`PMID:39632729`).

---

### 2. Target & Structural Docking Assessment (`EPHX2`, UniProt `P34913`)
- **Predicted Binding:** Consensus docking score `-11.533 kcal/mol` (`conf1 = -10.939 kcal/mol`, `conf2 = -12.127 kcal/mol`), `11` total contacts, `3` polar contacts, `QED = 0.4753`, and `md_verdict = null` (unvalidated by molecular dynamics).
- **Active-Site Engagement:** Interacts with `ASP335_A, GLN384_A, LEU408_A, LEU499_A, MET419_A, PHE497_A, TRP336_A, TRP525_A, TYR383_A, TYR466_A`. This encompasses the C-terminal epoxide hydrolase catalytic nucleophile (`Asp335`) and the epoxide-polarizing/oxyanion tyrosine pair (`Tyr383`, `Tyr466`) of UniProt `P34913`.
- **PubMed Novelty:** `0` publications link migoprotafib (`RLY-1971` / `GDC-1971`) to `EPHX2` or soluble epoxide hydrolase (`pubmed_novelty = []`).

---

### 3. ChEMBL Pharmacology & Off-Target Liability
- **ChEMBL Activity Data:** `CHEMBL5314471` has 1 pre-fetched nM activity record (`CHEMBL612545`, `IC50 < 50.0 nM`, target unchecked) and no recorded activity against `CHEMBL2409` (`EPHX2`).
- **Primary Pharmacology (Major Off-Target Risk for Aging):** Migoprotafib is a selective allosteric inhibitor of **SHP2 (`PTPN11`)**:
  - Wild-type SHP2 `IC50 < 1 nM` (`< 0.001 uM`)
  - SHP2 E76K mutant `IC50 ~ 0.17 uM` (`< 250 nM`)
  - Downstream MAPK/p-ERK reporter `IC90 = 0.012 uM` (`12 nM`)
  - Cellular proliferation inhibition (`KYSE-520`) `IC50 = 0.32 uM`
- **Selectivity Conflict:** Any systemic concentration sufficient to plausibly engage `EPHX2` in vivo will profoundly suppress `SHP2`/MAPK signaling (`< 1 nM` to `12 nM`), creating an untenable therapeutic index for longevity or chronic cardiometabolic/anti-inflammatory `EPHX2` modulation.

---

### 4. Human Pharmacokinetics, Oral Bioavailability & Exposure vs. Affinity
- **Physicochemical Profile (PubChem CID `139512018`):** MW `454.5 g/mol`, `XLogP = 2.4`, `RotatableBondCount = 2`.
- **Clinical PK (`NCT04252339`; `PMID:39632729`, `PMID:41781328`):**
  - Orally bioavailable in humans with rapid absorption (`Tmax = 0.5–2 h`), an effective half-life of `~11–36 h` supporting once-daily (`QD`) dosing, and approximately dose-proportional exposure across `10–100 mg` QD.
  - Capsule and tablet formulations are bioequivalent (GMR `~100%`); high-fat food maintains `AUC` but reduces `Cmax` (GMR `~42%`) and delays absorption (`PMID:41781328`).
  - **Clinical Dosing:** Phase I explored `10–150 mg` QD; MTD = `100 mg` QD; RP2D = `60 mg` QD (`PMID:39632729`).
- **PK & Affinity Gaps:** Exact human absolute oral bioavailability (`%F`), plasma protein binding (`fu`), and absolute unbound plasma `Cmax` (in `nM`/`uM`) are not disclosed in the indexed Phase I summaries. However, given `10–100 mg` QD oral exposure achieving pharmacodynamic `SHP2`/p-ERK suppression (`IC90 = 12 nM`), unbound systemic levels clearly exceed the sub-nanomolar `SHP2` threshold long before safe `EPHX2` target engagement could be isolated.

---

### 5. Clinical Safety & Toxicity Profile
- **Oncology Clinical Trials:** Evaluated exclusively in oncology (`NCT04252339` monotherapy; `NCT04449874` + divarasib; `NCT05487235` + atezolizumab; `NCT05954871` + osimertinib or cetuximab).
- **Documented Human Toxicities (`PMID:39632729`):**
  - **Dose-Limiting Toxicities (DLTs):** Observed at `>= 100 mg` QD (MTD = `100 mg` QD).
  - **Hematologic & Hepatic Signals:** Thrombocytopenia (decreased platelets) and transient AST/ALT transaminase elevations.
  - **Systemic TEAEs:** Diarrhea, peripheral edema, fatigue/asthenia, nausea/constipation, and dyspnea.
  - **Pathway & Cytotoxicity Risk:** Potent antiproliferative/MAPK-suppressive activity (`0.32 uM` in `KYSE-520`) makes chronic or even intermittent administration in healthy aging populations clinically unsafe.
- **Label/hERG/DILI Status:** No FDA label or black-box warning (unapproved Phase 1/2 investigational drug); formal hERG or non-clinical carcinogenicity filings are not publicly indexed, though clinical transaminase elevation (`PMID:39632729`) flags hepatic monitoring liability.

---

### 6. Identity, CAS & Commercial Availability
- **Verified Identifiers:** `CHEMBL5314471` | PubChem CID `139512018` | CAS `2377352-49-1` | Synonyms: Migoprotafib, `GDC-1971`, `RLY-1971`.
- **Availability:** Investigational oncology drug (Relay Therapeutics / Genentech); **not FDA-approved** and **not available OTC**. Supplied strictly as a research reagent by chemical vendors (e.g., Cayman Chemical, MedChemExpress, ProbeChem).