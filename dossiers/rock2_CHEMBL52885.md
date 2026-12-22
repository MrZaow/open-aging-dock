# Tier 1 Primary Audit: CHEMBL52885 (`ENMD-981693` / `MKC-1` / `Ro 31-7453`) vs. ROCK2 (`CHEMBL2973`)

**Audit Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Fit Classification:** `REJECTED_CLINICAL_SAFETY` *(unsuitable for `CHRONIC_DAILY_CANDIDATE` and `INTERMITTENT_PULSE_ONLY` geroprotective repurposing)*

---

## 1. Critical Compound Identity & ChEMBL Curation Anomaly
A structural verification check uncovered a **ChEMBL synonym/preferred-name conflation** on `CHEMBL52885`:
- **Actual Docked Structure (`CHEMBL52885`, PubChem CID `5327686`):** `Cn1cc(C2=C(c3cn(C)c4cc([N+](=O)[O-])ccc34)C(=O)NC2=O)c2ccccc21` (MW `400.4 g/mol`, XLogP `2.6`, TPSA `102`) is **MKC-1 / Ro 31-7453 / R-440** (CAS `125313-92-0`), an orally active **bisindolylmaleimide** antimitotic/cell-cycle inhibitor. ChEMBL erroneously lists `ENMD-981693` as its `pref_name` and mixes `Enmd-2076 free base` into its synonyms.
- **True `ENMD-981693` / `ENMD-2076` (`CHEMBL482968`, PubChem CID `16041424`):** `Cc1cc(Nc2cc(N3CCN(C)CC3)nc(/C=C/c3ccccc3)n2)n[nH]1` (MW `375.5 g/mol`, XLogP `3.7`; CAS `934353-76-1`, `934353-77-2`, `1291074-87-7`) is a distinct **styryl-aminopyrimidine** Aurora A/angiogenic multi-kinase inhibitor.

Crucially, **both** the docked molecule (MKC-1 / Ro 31-7453) and the mis-assigned clinical name (ENMD-2076 / ENMD-981693) are cytotoxic/anti-angiogenic oncology agents with severe clinical toxicities incompatible with aging repurposing.

---

## 2. Target & Docking Assessment — ROCK2 (`CHEMBL2973`, UniProt `O75116`)
- **Docking & Structural Novelty:** `CHEMBL52885` achieved a strong consensus binding score of `-10.098 kcal/mol` (`conf1: -9.793`, `conf2: -10.402 kcal/mol`) with `15` contacts (`3` polar) across `ALA119_A`, `ARG100_A`, `ASP232_A`, `GLU105_A`, `GLU140_A`, `GLU170_A`, `GLY101_A`, `GLY104_A`, `ILE98_A`, `LEU122_A`, low similarity to known ROCK2 actives (`max_tanimoto = 0.1857`), and low drug-likeness (`QED = 0.3244`).
- **PubMed Novelty:** `0` PubMed records associate either `MKC-1` / `Ro 31-7453` or `ENMD-2076` / `ENMD-981693` with `ROCK2`.
- **Known ChEMBL Pharmacology & Off-Targets:**
  - *Docked structure (`CHEMBL52885`, MKC-1):* 1 quantitative ChEMBL record against **Protein kinase C gamma type** (`CHEMBL3604`, `IC50 = 1100.0 nM`, `pChEMBL = 5.96`), consistent with bisindolylmaleimide PKC-scaffold activity, alongside reported downstream inhibition of **tubulin**, **importin-β**, and the **mTOR/AKT** pathway (`PMID:21800081`, `PMID:21225315`).
  - *Mis-mapped name (`CHEMBL482968`, ENMD-2076):* Potent multi-kinase inhibition of **FLT3** (`CHEMBL1974`, `IC50 = 3.0 nM`), **Aurora kinase A** (`CHEMBL4722`, `IC50 = 14.0 nM`), **Src** (`CHEMBL267`, `IC50 = 20.0 nM`), **VEGFR2** (`CHEMBL279`, `IC50 = 36.0 nM`), **PDGFRα** (`CHEMBL2007`, `IC50 = 56.0 nM`), **ABL1** (`CHEMBL1862`, `IC50 = 81.0–295.0 nM`), **FGFR1** (`CHEMBL3650`, `IC50 = 93.0 nM`), **c-Kit** (`CHEMBL1936`, `IC50 = 120.0 nM`), and **Aurora kinase B** (`CHEMBL2185`, `IC50 = 290.0 nM`).

---

## 3. Human Oral PK, Bioavailability & Clinical Exposure
- **MKC-1 / Ro 31-7453 (`CHEMBL52885`, CID `5327686`):** Orally bioavailable in Phase 1/2 solid-tumor and hematologic trials (`NCT00016250`, `NCT00506402`, `NCT00306631`, `NCT00656461`, `NCT00568646`). Exhibits rapid absorption (`Tmax ≈ 4 h`), linear PK across parent and two active metabolites, and `t1/2 ≈ 9 h`, with high inter-patient PK variability in absorption, metabolism, and excretion (`PMID:15310782`, `PMID:15240525`). Clinical dosing spans `150–320 mg/day` continuous (`PMID:21800081`, `PMID:21225315`), `125 mg/m²` BID × 14 days q4w (`PMID:15240525`), and `1000 mg/day` × 4 days q3w (`PMID:15310782`). Exact human `%F` and unbound plasma `Cmax` are not reported in retrieved abstracts, but achieving systemic exposures in oncology regimens produced severe dose-limiting toxicity with minimal clinical benefit.
- **ENMD-2076 (`CHEMBL482968`, CID `16041424`):** Orally bioavailable in Phase 1/2 trials (`NCT01639248`, `NCT01719744`, `NCT01914510`, `NCT02234986`, `NCT01104675`) with `Tmax ≈ 3–7.8 h`, long elimination `t1/2 ≈ 27.3–38.3 h`, RP2D `225–275 mg/day` continuous oral (`PMID:27406088`, `PMID:30071865`, `PMID:31089155`), and Day 1 `60 mg/m²` mean total plasma `Cmax = 7.8 ± 7.8 ng/mL` (~`21 nM`).

---

## 4. Clinical Safety & Toxicity Assessment
Both compounds fail geroprotective safety thresholds for either chronic daily or intermittent pulse dosing:
1. **Fatal & Dose-Limiting Myelosuppression (Docked MKC-1 / Ro 31-7453):**
   - In a Phase 2 trial at `100 mg/m²` BID (14/28d) / `150 mg/day` continuous oral (`PMID:21800081`), MKC-1 caused **Grade 5 (fatal) pancytopenia**, plus Grade 3/4 cytopenias (lymphopenia, anemia), hyperbilirubinemia, pneumonia, mucositis, and hypoalbuminemia; development was halted for substantial toxicity and lack of efficacy.
   - Phase 1 studies (`PMID:15310782`, `PMID:15240525`) reported dose-limiting **myelosuppression** and **stomatitis/mucositis**, including **1 death from neutropenic sepsis** (`PMID:15310782`), plus elevated LFTs and alopecia.
   - The docked scaffold also contains an aromatic **6-nitroindole** moiety and bisindolylmaleimide antimitotic core (tubulin/importin-β disruption).
2. **Cardiovascular, GI & Mitotic Toxicities (Mis-mapped ENMD-2076):**
   - Continuous oral ENMD-2076 (`225–275 mg/day`) caused **Grade ≥3 hypertension in 28–60%** of patients (`PMID:30108107`, `PMID:31089155`), Grade 3 **proteinuria** (10%, `PMID:30108107`), and DLTs including **Grade 3 QTc prolongation**, **syncope**, and **typhlitis** (`PMID:27406088`), alongside preclinical G2/M arrest and **aneuploidy** (`PMID:30048249`).

---

## 5. CAS Verification & Commercial / OTC Status
- **MKC-1 / Ro 31-7453 (`CHEMBL52885`, CID `5327686`):** CAS `125313-92-0`. Discontinued/investigational oncology agent; research-grade chemical supply only. **Not FDA/EMA-approved and not OTC.**
- **ENMD-981693 / ENMD-2076 (`CHEMBL482968`, CID `16041424`):** CAS `934353-76-1` (free base), `934353-77-2` / `1291074-87-7` (tartrate salts). Investigational oncology agent; research-grade supply only. **Not FDA/EMA-approved and not OTC.**

---

## 6. Conclusion
Despite novel predicted ROCK2 (`CHEMBL2973`) docking (`-10.098 kcal/mol`, `0` PubMed ROCK2 hits), `CHEMBL52885` (MKC-1 / Ro 31-7453, mislabeled `ENMD-981693` in ChEMBL) is **rejected (`REJECTED_CLINICAL_SAFETY`)** due to fatal pancytopenia, neutropenic sepsis, dose-limiting myelosuppression/mucositis, hepatobiliary LFT elevations, and antimitotic/nitroaromatic liabilities—and the mis-assigned ENMD-2076 (`CHEMBL482968`) is equally unsafe (Grade 3 hypertension, QTc prolongation, aneuploidy).