# Tier 1 Primary Audit: E7449 (BROAD_01553) vs. Monoamine Oxidase B (MAO-B)

**Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Fit Classification:** `REJECTED_CLINICAL_SAFETY` (ineligible for `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY`)

---

## 1. Compound & Target Identity
- **Candidate:** E7449 (also known as **2X-121** or **stenoparib**)
- **Identifiers:** `BROAD_01553` | `CHEMBL3644587` | PubChem CID `135565981` | CAS `1140964-99-3`
- **Physicochemical Profile:** MW `317.3 g/mol`, XLogP `1.1`, Rotatable Bonds `2`, QED `0.7582`
- **Target:** Human Monoamine Oxidase B (MAO-B; `CHEMBL2039`, UniProt `P27338`)
- **Commercial / Regulatory Status:** Investigational Phase 2 oncology drug (no FDA/EMA approval, **not OTC**; available only via clinical trials or as a research reagent). Active/historical trials include `NCT01618136` (Phase 1/2, completed), `NCT02396433` (Phase 1/2, withdrawn), and `NCT03878849` (Phase 2 ovarian cancer, recruiting).

---

## 2. In Silico Docking & Novelty Assessment
- **Docking Affinity:** Consensus score `-11.573 kcal/mol` (`conf1 = -11.885 kcal/mol`, `conf2 = -11.261 kcal/mol`), `8` total contacts (`1` polar).
- **Binding Pocket Engagement:** Contacts key MAO-B catalytic and entrance-cavity residues (`FAD600_A`, `CYS172_A`, `GLN206_A`, `ILE198_A`, `ILE199_A` gating residue, `ILE316_A`, `LEU164_A`, `LEU167_A`, `LEU171_A`, `PHE168_A`).
- **Molecular Dynamics:** Not yet executed (`md_verdict: null`).
- **Chemical & Literature Novelty:** High structural novelty relative to known MAO-B ligands (`max_tanimoto = 0.1803`). PubMed novelty search returned `0` publications linking E7449/stenoparib to MAO-B or aging-related MAO-B modulation (pre-fetched `PMID:23125160` is an unrelated BMJ news piece on MS drug withdrawal).

---

## 3. ChEMBL Pharmacology & Off-Target Selectivity
ChEMBL (`CHEMBL3644587`) and preclinical profiling establish E7449 as an ultra-potent, dual **PARP1/2** and **tankyrase 1/2 (TNKS1/2)** inhibitor with PARP1-trapping activity:
- **PARP1 (`CHEMBL3105`):** `IC50 = 2.0 nM` (also `12.0 nM` in `CHEMBL3638595`)
- **PARP2 (`CHEMBL5366` / `CHEMBL2794`):** `IC50 = 1.0 nM`
- **Tankyrase-1 (`CHEMBL6164`):** `IC50 = 50.0 nM`
- **Tankyrase-2 (`CHEMBL6154`):** `IC50 = 50.0–120.0 nM`
- **Cancer Cell Cytotoxicity:** `IC50 = 2.89 uM` (`2890 nM`, MDA-MB-231, `CHEMBL400`) and `6.71 uM` (`6710 nM`, HCT-116, `CHEMBL394`)
- **MAO-B (`CHEMBL2039`):** No experimental binding or enzymatic inhibition data exist in ChEMBL.

---

## 4. Human Pharmacokinetics, Oral Bioavailability (%F), & Exposure Comparison
- **Oral Bioavailability (%F):** Absolute human `%F` has not been formally reported in the published Phase 1 study (`PMID:32523090`), though E7449 is orally absorbed, non-P-gp substrate, and brain-penetrant in preclinical models.
- **Clinical Dosing & Plasma Cmax (`PMID:32523090`, `NCT01618136`):** Oral once-daily dosing (`50–800 mg QD`, 28-day cycles; MTD = `600 mg QD`; Phase 2 `NCT03878849` utilizes split BID dosing at `600–800 mg/day`):
  - At `50 mg` (lowest dose): mean total `Cmax ≈ 265 ng/mL` (`≈ 0.84 uM`).
  - At `600 mg` (MTD): mean total `Cmax ≈ 2,250 ng/mL` (`≈ 7.09 uM` at MW `317.3 g/mol`).
  - At `800 mg`: mean total `Cmax ≈ 4,430 ng/mL` (`≈ 13.96 uM`).
- **Exposure vs. Target Selectivity Mismatch:** Even assuming high plasma protein binding (e.g., 90–95% bound, `fu ≈ 0.05–0.10`), unbound `Cmax` at the lowest `50 mg` clinical dose (`~42–84 nM`) and at the `600 mg` MTD (`~355–709 nM`) exceeds E7449's `PARP1/2` `IC50` (`1–2 nM`) by **20- to 700-fold** and matches or exceeds `TNKS1/2` `IC50` (`50–120 nM`). Any systemic exposure achieving putative MAO-B occupancy will cause near-complete systemic PARP1/2 and tankyrase inhibition.

---

## 5. Clinical Safety & Longevity Suitability
In the Phase 1 solid-tumor trial (`PMID:32523090`, `n = 41`):
- **Dose-Limiting Toxicities (DLTs):** Severe **fatigue** (`n = 4` at `800 mg`) and **anaphylaxis** (`n = 1` at `600 mg`), establishing `600 mg QD` as MTD.
- **Grade ≥3 Adverse Events:** Treatment-related Grade ≥3 fatigue occurred in `17.1%` (`7/41`) of patients; anemia (~21% all-grade in ovarian cohorts) and GI toxicity (nausea) are also observed.
- **Mechanistic Geroprotection Disqualification:** Chronic or intermittent PARP1/2 trapping impairs base-excision DNA repair and accelerates genomic instability and myelotoxicity (with PARP inhibitors carrying class risks of MDS/AML), while tankyrase 1/2 blockade suppresses canonical Wnt/beta-catenin signaling essential for intestinal, bone, and tissue stem-cell homeostasis.

**Conclusion:** Despite attractive in silico docking (`-11.573 kcal/mol`) and novelty (`max_tanimoto = 0.1803`) against MAO-B (`CHEMBL2039` / UniProt `P27338`), E7449 (`CHEMBL3644587`, CAS `1140964-99-3`) is **rejected (`REJECTED_CLINICAL_SAFETY`)** due to low-nanomolar cytotoxic PARP1/2 (`1–2 nM`) and tankyrase 1/2 (`50–120 nM`) off-target pharmacology, clinical Grade ≥3 fatigue (`17.1%`), and anaphylaxis DLT.