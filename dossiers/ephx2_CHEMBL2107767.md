## Primary Scientific Audit: Paliroden (`CHEMBL2107767`) vs. Soluble Epoxide Hydrolase (`EPHX2` / `CHEMBL2409`)

**Audit Verdict:** `UNCERTAIN_NEEDS_DATA`  
**Regimen Fit Classification:** `INTERMITTENT_PULSE_ONLY` *(provisional — not cleared as `CHRONIC_DAILY_CANDIDATE` due to missing human oral PK, hERG/safety profiling, and experimental sEH potency; not `REJECTED_CLINICAL_SAFETY` given absence of documented severe clinical toxicity or black-box warnings)*

---

### 1. Compound Identity & Commercial Availability
- **Preferred Name / Synonyms:** Paliroden (`SR57667B`, `SR-57667`, `SR57667 BASE`, `CIL001`)
- **Identifiers:** `CHEMBL2107767` (Max Phase `2.0`), PubChem `CID 11567682`, CAS `188396-77-2`
- **Physicochemical Profile:** `C26H24F3N`, MW `407.48 Da`, `XLogP = 6.6` (`ALogP = 6.70`), `PSA = 3.24 Å²`, HBD `0`, HBA `1`, rotatable bonds `5`, `QED = 0.4546` (1 Lipinski Ro5 violation due to high lipophilicity).
- **Commercial / OTC Status:** **Investigational only (not approved, not OTC).** Developed by Sanofi-Aventis and discontinued after Phase 2 neurodegeneration trials (~2007); currently repositioned as `CIL001` (Cilcare) for local middle-ear delivery. Commercially available solely as a laboratory research chemical (e.g., MedChemExpress, Nordic BioSite).

---

### 2. Target Novelty & Structural Binding Rationale
- **Target:** Human Bifunctional Epoxide Hydrolase 2 (`EPHX2` / sEH; `CHEMBL2409`; `UniProt: P34913`).
- **Docking & Scaffold Novelty:** Consensus score **`-11.261 kcal/mol`** (`conf1`: `-10.967 kcal/mol`; `conf2`: `-11.554 kcal/mol`) with `max_tanimoto = 0.1667` vs. known `CHEMBL2409` ligands. It forms 10 pocket contacts (2 polar) across `ASP335_A, GLN384_A, LEU408_A, LEU499_A, MET339_A, TRP336_A, TRP525_A, TYR383_A, TYR466_A, VAL498_A`, engaging core sEH catalytic triad/oxyanion-hole residues (`ASP335`, `TYR383`, `TYR466`).
- **Literature & Database Novelty:**
  - **ChEMBL:** `0` bioactivity records (`IC50`/`Ki`/`Kd` in `nM` or `uM`) for `CHEMBL2107767` against `CHEMBL2409` or any other target (`chembl_total_nM_records = 0`; `0` mechanism entries).
  - **PubMed:** Only `1` indexed publication exists for paliroden (`PMID:16472201`, *Curr Alzheimer Res* 2006 Feb, evaluating adult brain neurogenesis vs. xaliproden) and `0` publications linking paliroden to `EPHX2` or soluble epoxide hydrolase.
  - **Assessment:** Highly novel computational repurposing hit lacking the canonical urea/amide sEH pharmacophore, but **experimentally unvalidated** (no biochemical `IC50` or `Ki` available).

---

### 3. Pharmacology & Off-Target Landscape
- Paliroden is a substituted tetrahydropyridine follow-on analogue of xaliproden (`SR57746A`), characterized preclinically as a non-peptide neurotrophic/neurogenesis stimulant (`PMID:16472201`).
- Unlike xaliproden (a known `5-HT1A` agonist), no quantitative `nM`/`uM` receptor or enzyme binding profile (`IC50`/`Ki`) for `CHEMBL2107767` is deposited in ChEMBL or PubChem BioAssay (`404 PUGREST.NotFound`). Off-target selectivity (e.g., `5-HT1A`, monoaminergic transporters, CYP enzymes, `hERG`) remains unquantified in public datasets.

---

### 4. Human Oral Bioavailability (%F), PK (Cmax), and Exposure-Potency Margin
- **Clinical Dosing Context:** Historically administered **orally** in four completed Sanofi Phase 2 trials (e.g., ~`4 mg/day` fixed oral dosing cited in Parkinson's PET imaging protocols; `NCT00228150` [n=564], `NCT00220272` [n=183], `NCT00285025` [n=500], `NCT00285077` [n=390]). All four studies list `hasResults: False` on ClinicalTrials.gov.
- **Route Shift (`CIL001`):** Active Phase 1/2 trials (`NCT07472907` [n=135] and `NCT07826507` [n=60], `NOT_YET_RECRUITING`, start 2027-01) switch to a **single unilateral transtympanic injection (0.4 mL)** for cochlear synaptopathy/tinnitus, intentionally bypassing systemic circulation.
- **PK Gap vs. Affinity:** Neither human oral `%F`, first-pass gut/hepatic clearance, plasma protein binding (`fu`), nor unbound human `Cmax` is published (`pubmed_pk_safety = []`). Given extreme lipophilicity (`XLogP = 6.6`, `PSA = 3.24 Å²`), extensive plasma protein binding (very low `fu`) and high hepatic metabolism are expected, making free systemic `Cmax` likely low (`nM` or sub-`nM` range at `4 mg` oral) and insufficient to confirm target engagement without an empirical `EPHX2` `IC50` and human PK dataset.

---

### 5. Clinical Safety & Regimen Fit Assessment
- **Human Safety History:** No FDA black-box warning (`black_box_warning = 0`), not an industrial/non-drug chemical, and previously dosed chronically in ~1,637 Phase 2 neurodegeneration patients (`NCT00228150`, `NCT00220272`, `NCT00285025`, `NCT00285077` including a long-term extension) before 2007 discontinuation (commonly attributed to Phase 2 efficacy failure in AD/PD rather than publicly reported acute toxicity).
- **Critical Safety Gaps:** Because Phase 2 trial results were never posted (`hasResults: False`) and ChEMBL/PubChem lack `hERG` `IC50`, DILI, cytotoxicity, and carcinogenicity readouts, cardiac ion-channel risk (`hERG` liability typical of lipophilic basic amines with `XLogP 6.6`) and chronic systemic toxicity remain unverified.
- **Recommended Next Gates:** (1) Biochemical `EPHX2` (`UniProt: P34913`) `IC50`/`Ki` assay in `nM`/`uM`; (2) `hERG` patch-clamp `IC50` and hepatocyte cytotoxicity/DILI screen; (3) human plasma `fu` and oral PK (`%F`, unbound `Cmax`) profiling before considering systemic chronic dosing.