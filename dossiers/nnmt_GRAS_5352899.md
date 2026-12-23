# Primary Audit: 3-Butylidenephthalide (`nnmt_GRAS_5352899`) vs. NNMT (`CHEMBL2346486`)

## 1. Executive Verdict & Regimen Classification
- **Audit Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen & Safety Classification:** **`INTERMITTENT_PULSE_ONLY`** (conditional on unpublished human oral PK/MTD data from `NCT03651349`; unsuitable for unmonitored chronic daily dosing until systemic safety and oral target engagement are established).
- **Summary:** 3-Butylidenephthalide (`CHEMBL1765390`, PubChem CID `5352899`) shows strong, novel in-silico binding to human Nicotinamide N-methyltransferase (NNMT; `CHEMBL2346486`, UniProt `P40261`, EC `2.1.1.1`) with `STABLE_BINDER` MD behavior (`0.713 Å` mean RMSD, `-30.76 kcal/mol` interaction energy), zero prior PubMed literature linking it to NNMT, and high structural novelty (`max_tanimoto = 0.12`). However, human oral bioavailability (`%F`) and unbound plasma `Cmax` remain unpublished, rodent extract PK suggests low systemic plasma levels (`~0.7–38 ng/mL`) due to rapid first-pass clearance, and its primary clinical pharmacology involves pro-apoptotic/anticancer signaling requiring specialized delivery (`Cerebraca` intracranial wafer or nanocarriers).

---

## 2. Target & Novelty Assessment (PubMed & ChEMBL)
- **Target:** Human NNMT (`CHEMBL2346486`, UniProt `P40261`).
- **PubMed Novelty:** **0 hits** for `(butylidenephthalide AND (NNMT OR "nicotinamide N-methyltransferase"))`. Neither 3-butylidenephthalide nor its *Angelica sinensis* phthalide scaffold has been published as an NNMT inhibitor or modulator.
- **Structural & Computational Profile:**
  - Consensus docking: `-9.037 kcal/mol` (`conf1: -9.011 kcal/mol`, `conf2: -9.063 kcal/mol`), `12` contacts (`1` polar) across `TYR20_A, LEU164_A, ASP167_A, ALA198_A, SER201_A, TYR204_A, SER213_A, TYR242_A, ALA247_A, ASN249_A`.
  - MD stability: `STABLE_BINDER`, `0.713 Å` mean RMSD, `-30.76 kcal/mol` interaction energy.
  - Physicochemical properties: MW `188.22 g/mol`, XLogP `3.2` (ALogP `3.00`), PSA `26.30 Å²`, `2` rotatable bonds, `0` Ro5 violations, `QED = 0.6667`.
- **ChEMBL Pharmacology & Off-Targets (`CHEMBL1765390`):**
  - `50` bioactivity records exist, mostly low-potency or inactive percent-activity screens (`CHEMBL1764997`).
  - Quantitative `IC50`/`Ki` records are restricted to weak non-human/glycosidase off-targets: yeast oligo-1,6-glucosidase (`CHEMBL5848`, `Ki = 4860 nM`, `IC50 = 2,350,000 nM`), alpha-mannosidase (`CHEMBL3392945`, `IC50 = 41,000 nM`), tissue alpha-L-fucosidase (`CHEMBL3545`, `IC50 = 82,000 nM`), and MAL62 alpha-glucosidase (`CHEMBL4357`, `IC50 = 2,350,000 nM`).
  - No `IC50`/`Ki` records exist in ChEMBL for NNMT (`CHEMBL2346486`) or hERG. Literature reports pathway-level anticancer/pro-apoptotic effects (Axl/mTOR, PD-L1/MGMT downregulation: `PMID:35646111`, `PMID:35205800`, `PMID:41938512`) and neuroprotective calcium-homeostasis effects (`PMID:39509425`).

---

## 3. Oral Bioavailability, Human PK/Cmax & Delivery Check
- **Oral Absorption (`%F`) & First-Pass Metabolism:** Quantitative human oral `%F` is **not established in peer-reviewed literature**. Preclinical alkylphthalide PK (e.g., from *Angelica sinensis* / *Chuanxiong* extracts and Chaigui granules, `PMID:32446142`) indicates rapid absorption followed by extensive hepatic first-pass metabolism and rapid clearance, producing low systemic plasma `Cmax` (`~0.7–38 ng/mL`, roughly `3.7–200 nM` total plasma before protein binding).
- **Clinical Trials & Realistic Dose vs. Affinity:**
  - `NCT03651349` (Phase 1, `ACTIVE_NOT_RECRUITING`) evaluates oral synthetic `(Z)`-butylidenephthalide (`HK-001`) in healthy volunteers across 7 cohorts (`50 mg` to `525 mg BID` for 14 days) to determine MTD and plasma PK, but **no human Cmax or MTD results are posted/published yet**.
  - Because oral systemic exposure is limited by rapid metabolism, clinical oncology programs pivoted to direct local intracranial controlled-release copolymer implants (`Cerebraca wafer`, `NCT03234595` Phase I/IIa `COMPLETED`, `NCT07349693` Phase II/III `NOT_YET_RECRUITING`; `PMID:35266889`, `PMID:35205800`) or cyclodextrin-consolidated liposomes / nano-liposomes (`PMID:32575820`, `PMID:34220320`).
  - **Delivery Verdict:** Trace dietary/GRAS intake or unformulated OTC herbal extracts cannot achieve reliable systemic unbound `Cmax` for target engagement; lipidic/cyclodextrin formulation or awaiting `HK-001` (`NCT03651349`) oral PK data is required.

---

## 4. Clinical Safety & Regimen Fit
- **Safety Flags:** `black_box_warning = 0` in ChEMBL (`CHEMBL1765390`); FEMA GRAS (`3333`) and JECFA (`1170`) clearance applies only to micro-dose flavoring use, **not** chronic pharmacological dosing. No clinical hERG or DILI toxicity has been established, and local intracranial `Cerebraca` wafer delivery was tolerated in compassionate/Phase I glioma settings (`PMID:35266889`).
- **Key Risk:** At higher concentrations, butylidenephthalide exhibits **cytotoxic/pro-apoptotic activity** in tumor models (`PMID:34220320`, `PMID:41938512`; note also `PMID:40983653` Expression of Concern on an older A549 apoptosis study). Without published `NCT03651349` MTD/PK data, **chronic daily systemic dosing is premature**, supporting `INTERMITTENT_PULSE_ONLY` classification pending safety/PK validation.

---

## 5. Lab & OTC Access
- **CAS Numbers:** `551-08-6` (3-butylidenephthalide) and `76681-73-7` (stereoisomer).
- **Commercial Availability:** Readily available as an analytical/research standard from major chemical vendors (e.g., Cayman Chemical, MedChemExpress, Selleckchem) and as a FEMA `3333` flavoring ingredient. **Not** available as a pure standardized OTC single-ingredient dietary supplement (only present in variable trace amounts in *Angelica sinensis* / *Ligusticum* extracts).

## 6. Recommended Next Experimental Steps
1. Run an in-vitro human NNMT (`P40261`) biochemical `IC50`/`Ki` assay using purified synthetic `(Z)`-3-butylidenephthalide (`CAS 551-08-6`) to confirm whether `-9.037 kcal/mol` docking translates to sub-micromolar inhibition.
2. Monitor or obtain `NCT03651349` (`HK-001`) human oral `Cmax`, `%F`, protein-binding (`fu`), and 14-day MTD readouts, plus a hERG/HepG2 cytotoxicity counter-screen.