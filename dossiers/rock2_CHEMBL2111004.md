## Tier 1 Primary Audit: PARANYLINE (`CHEMBL2111004`) vs. ROCK2 (`CHEMBL2973` / `UniProt:O75116`)

### 1. Executive Summary & Regimen Classification
- **Audit Verdict / Regimen Fit:** `REJECTED_CLINICAL_SAFETY` (unsuitable for `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` human aging repurposing).
- **Rationale:** Although flagged as `Phase 2` (`max_phase: 2.0`) in ChEMBL37-Clinical, Paranyline (`CHEMBL2111004`, INN `Renytoline`, historical code `MER-27`, CAS `1729-61-9`) is an unapproved, discontinued legacy anti-inflammatory candidate (`first_approval: null`, `oral: false`, `clinical_trials_count: 0`) with zero published human oral bioavailability (`%F`), `Cmax`, or toxicological data. Crucially, its only mammalian bioassay in ChEMBL demonstrates direct cytotoxicity in `Vero C1008` cells (`CHEMBL4303840`, `CC50 = 2920.0 nM`), which is more potent than its reported antiviral `IC50` against `SARS-CoV-2` (`CHEMBL4303835`, `3467.37–3470.0 nM`), and there is no biochemical or MD validation against ROCK2 (`UniProt:O75116`).

---

### 2. Target & Structural Novelty (ROCK2, `CHEMBL2973`)
- **PubMed Novelty:** `0` publications linking Paranyline / Renytoline / `MER-27` to ROCK2 (`O75116`), Rho-associated kinases, or aging/longevity (`pubmed_novelty = []`). The only historical PubMed record specifically indexing the compound (`PMID:13634183`, 1959) describes `MER-27` as *"a suppressant of non-bacterial pneumonia in mice"*.
- **Structural Novelty:** High structural novelty relative to known ROCK2 ligands (`max_tanimoto = 0.1385`), `QED = 0.4139`, MW `296.37–296.4 g/mol` (`C21H16N2`), `XLogP = 4.1` (`alogp = 4.54`), `PSA = 49.87`, `HBD = 2`, `HBA = 1`, `RotatableBondCount = 2`.
- **Docking & MD Status:** Consensus docking score `-9.963 kcal/mol` (`conf1 = -9.935`, `conf2 = -9.99 kcal/mol`) with `14` contacts (`2` polar) engaging ATP-pocket / hinge and catalytic-site residues (`ILE98_A, ARG100_A, GLY101_A, ALA119_A, LYS121_A, MET169_A, GLU170_A, LEU221_A, ALA231_A, ASP232_A`). However, `md_verdict` is `null` (no molecular dynamics stability or MM/GBSA interaction energy computed), and no ROCK2 biochemical `IC50` or `Ki` exists.

---

### 3. ChEMBL Pharmacology & Off-Target / Cytotoxicity Profile
- **ChEMBL Mechanisms & Indications:** `mechanisms = []`, `drug_indications = []` (no curated molecular target or clinical indication in ChEMBL).
- **ChEMBL Bioactivities (`5` nM records total):**
  - `CHEMBL4303835` (`SARS-CoV-2`): `IC50 = 3470.0 nM` and `3467.37 nM` (two active records), plus two inactive records (`IC50 > 100000.0 nM`).
  - `CHEMBL4303840` (`Vero C1008` mammalian kidney epithelial cells): `CC50 = 2920.0 nM` (`2.92 uM`).
- **Interpretation:** Mammalian cytotoxicity (`CC50 = 2920.0 nM`) occurs at a lower concentration than the measured antiviral `IC50` (`3467.37–3470.0 nM`), indicating non-specific cellular toxicity (selectivity index `< 1`) rather than clean target engagement.

---

### 4. Human Pharmacokinetics, Oral `%F`, & Clinical Exposure vs. Affinity
- **Oral Bioavailability (`%F`) & First-Pass Metabolism:** Unknown (`pubmed_pk_safety = []`; ChEMBL annotations: `oral: false`, `parenteral: false`, `topical: false`). Structurally, Paranyline combines a strongly basic benzamidine (`N=C(N)-`, typically protonated at physiological pH) with a lipophilic planar tricyclic fluorene core (`XLogP = 4.1`), a motif prone to poor passive intestinal permeability, high plasma protein/phospholipid binding, and promiscuous off-target binding (e.g., serine proteases, hERG/cardiac ion channels).
- **Human `Cmax` vs. Affinity:** Unquantified (`clinical_trials_count = 0`; no published human dosing, plasma `Cmax`, or unbound exposure data). Consequently, a therapeutic window between unbound human plasma `Cmax` and any hypothetical ROCK2 `IC50`/`Ki` cannot be established.

---

### 5. Clinical Safety, Regulatory Status, & Commercial Availability
- **Regulatory & Clinical Status:** Never FDA-approved (`first_approval: null`), `withdrawn_flag: false`, `black_box_warning: 0` (reflecting absence of marketing approval rather than clean post-marketing safety), `0` trials on ClinicalTrials.gov. No regulatory toxicology package (hERG, DILI, Ames/genotoxicity, chronic repeat-dose NOAEL, or carcinogenicity) is available in public literature.
- **CAS & Commercial Availability:** Verified as CAS `1729-61-9` (`PubChem CID:160409`). Not available as an approved prescription or OTC supplement; sold strictly as a research-grade chemical / screening library compound (e.g., ReFRAME repurposing collection).

---

### 6. Required Preclinical Gate (If Pursued Strictly as a Chemical Probe)
Before any further interest as a tool scaffold (not a clinical repurposing candidate), the compound would require: (1) recombinant ROCK2 (`UniProt:O75116`) biochemical `IC50`/`Ki` + kinome selectivity panel, (2) MD simulation (`md_verdict`), (3) hERG, Ames, and HepG2/primary hepatocyte cytotoxicity profiling, and (4) hepatocyte/microsomal intrinsic clearance and Caco-2 permeability to assess oral `%F`.