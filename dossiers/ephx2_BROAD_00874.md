# OpenAgingLab Tier 1 Primary Audit: CA-4948 (Emavusertib) vs. EPHX2 (sEH)

**Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Fit Classification:** `REJECTED_CLINICAL_SAFETY` *(unsuitable for `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` geroprotective repurposing due to dose-limiting rhabdomyolysis, FDA partial clinical hold history, and potent IRAK4/FLT3 immunosuppression/myelosuppression)*

---

## 1. Compound & Target Identity
- **Candidate:** CA-4948 (Emavusertib; `BROAD_00874`), ChEMBL ID `CHEMBL4783351`, PubChem `CID:118224238`, verified **CAS `1801343-74-7`**.
- **Physicochemical Profile:** MW `417.4` g/mol, XLogP `1.5`, 4 rotatable bonds, QED `0.5132`.
- **Commercial / Regulatory Status:** Investigational Phase 1/2 oncology small molecule (Curis, Inc.). **Not FDA/EMA-approved** and **not available OTC** (available strictly as a research-grade reagent from chemical vendors).
- **Target:** Human soluble epoxide hydrolase (`EPHX2` / sEH; `CHEMBL2409`, `UniProt:P34913`), a key aging/cardiometabolic/neuroinflammation target hydrolyzing protective epoxyeicosatrienoic acids (EETs).

---

## 2. Novelty & Structural Docking Assessment
- **Literature Novelty:** PubMed novelty search against `EPHX2` / sEH returned **0 publications** (`pubmed_novelty: []`), and no public ChEMBL bioactivity records link `CHEMBL4783351` to `CHEMBL2409`. Thus, predicted sEH engagement is **structurally novel** (`max_tanimoto = 0.2353` vs. known sEH ligands).
- **Binding Pose & Catalytic Site Contacts:** Consensus docking affinity is strong at **`-11.344 kcal/mol`** (`conf1: -11.233 kcal/mol`, `conf2: -11.454 kcal/mol`) with **10 pocket contacts** (2 polar). Crucially, CA-4948 directly contacts all three residues of the human sEH (`UniProt:P34913`) epoxide hydrolase catalytic triad—nucleophile **`ASP335_A`** and proton-donating **`TYR383_A`** / **`TYR466_A`**—alongside active-site hydrophobic lining residues (`TRP336_A`, `MET339_A`, `PHE381_A`, `GLN384_A`, `MET419_A`, `VAL498_A`, `TRP525_A`).
- **Validation Gap:** Molecular dynamics (`md_verdict: null`) and biochemical sEH `IC50`/`Ki` assays have not yet been performed.

---

## 3. Known Pharmacology & Off-Target Dominance
- **Primary Potency:** CA-4948 is a selective, ATP-competitive oral **IRAK4** inhibitor (`IC50` ≈ **31.7–57 nM**; `PMID:33335659`, `CHEMBL4783351`) with potent dual activity against wild-type and mutant **FLT3** (e.g., FLT3-ITD) and **CLK** kinases (`PMID:36675328`, `PMID:40532500`).
- **Off-Target Liability:** Even if CA-4948 inhibits `EPHX2` in the low-to-mid nanomolar range, clinical systemic exposure cannot be separated from potent nanomolar **IRAK4** (TLR/IL-1R innate immune blockade) and **FLT3** (hematopoietic progenitor suppression) inhibition.

---

## 4. Human Pharmacokinetics & Exposure vs. Predicted Affinity
- **Oral Bioavailability (%F) & Clearance:** Preclinical rat PK shows ~**71% oral bioavailability**, translating to rapid oral absorption in humans (`Tmax` ~0.5–8 h) with a plasma terminal half-life `T1/2` ≈ **2.7–6 hours**.
- **Clinical Exposure (`Cmax`):** In Phase 1/2 oncology trials (oral BID tablets, 50–400 mg BID), geometric mean total plasma `Cmax` reaches **~893 ng/mL (~2.14 µM)** at 50 mg BID and **~4,000–7,080 ng/mL (~9.6–17.0 µM)** at 300–400 mg BID (mean **~5,087 ng/mL / ~12.2 µM** in AML combination cohorts).
- **Unbound Exposure Margin:** Although exact human plasma protein binding (`fu`) is not publicly disclosed in clinical abstracts, assuming typical small-molecule kinase inhibitor `fu` (~0.01–0.10), estimated unbound `Cmax` at 50–300 mg BID (~20 nM to >1 µM) substantially exceeds IRAK4 `IC50` (31.7–57 nM) and would likely engage any sub-micromolar sEH binding—meaning systemic target engagement is pharmacologically plausible, but inseparably coupled to primary kinase toxicity.

---

## 5. Clinical Safety & Geroprotection Feasibility
- **Dose-Limiting Toxicity & FDA Partial Clinical Hold:** Grade 3+ **rhabdomyolysis** is a confirmed, dose-dependent DLT at 300–500 mg BID. On **April 4, 2022**, the FDA placed a **partial clinical hold** on the TakeAim Leukemia trial (`NCT04278768`; currently `SUSPENDED` after completing cohort dosing) following a patient death involving rhabdomyolysis (hold lifted July 2023 under enhanced safety monitoring and dose restrictions).
- **Trial Attrition:** Five active/recent trials exist (e.g., `NCT06439836`, `NCT07271667`, `NCT05669352`, `NCT05564390` in oncology), while **`NCT05178342`** (Phase 2 in lower-risk MDS anemia) was **`TERMINATED`** prematurely per trial protocol.
- **Conclusion:** Despite novel predicted binding to the `EPHX2` (`UniProt:P34913`) catalytic triad (`-11.344 kcal/mol`, `max_tanimoto = 0.2353`), CA-4948 (`CHEMBL4783351`) is an unapproved oncology kinase inhibitor with severe rhabdomyolysis, myelosuppression (FLT3), and innate immunosuppression (IRAK4) risks. It is **rejected** for aging/longevity repurposing (`REJECTED_CLINICAL_SAFETY`); only non-kinase structural analogs engineered away from IRAK4/FLT3 and myotoxicity would merit exploration.