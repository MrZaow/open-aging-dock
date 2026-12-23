# Tier 1 Primary Audit: Drospirenone (`BROAD_01534`) vs. 11β-HSD1 (`CHEMBL4235`)

## Executive Verdict: `REJECTED_CLINICAL_SAFETY`

Although **drospirenone** (`CHEMBL1509`, PubChem CID `68873`, CAS `67392-87-4`) achieved a strong consensus docking score (`-13.696 kcal/mol`; `conf1: -13.011`, `conf2: -14.381 kcal/mol`) with low structural similarity (`max_tanimoto = 0.1705`) to known 11β-HSD1 inhibitors, it is **rejected for clinical safety and endocrine off-target liabilities** as a systemic 11β-HSD1 geroprotective repurposing candidate.

---

## 1. Structural & Target Binding Summary
- **Target:** 11-beta-hydroxysteroid dehydrogenase 1 (11β-HSD1; `CHEMBL4235`, UniProt `P28845`).
- **Docking Pose:** 16 total contacts (1 polar), engaging key active-site and cofactor residues including `SER170_A`, `NDP501_A`, `THR124_A`, `ILE121_A`, `LEU126_A`, `LEU171_A`, `GLY216_A`, `LEU217_A`, `ALA223_A`, and `MET233_A`.
- **Physicochemical Profile:** MW `366.5`, `XLogP = 3.5`, `0` rotatable bonds, `QED = 0.6003`, `phase = Launched`.

---

## 2. PubMed Novelty & ChEMBL Pharmacology
- **Target Novelty (`CHEMBL4235`):** ChEMBL records **0** bioactivity measurements for `CHEMBL1509` against `CHEMBL4235`. While pre-fetched `pubmed_novelty` returned no dedicated 11β-HSD1 aging/metabolic studies, direct PubMed lookup identified `PMID:28257955`, an *in vitro* study showing that sex hormones (including drospirenone) significantly inhibit 11β-HSD1 alongside aldo-keto reductases (`AKR1B10`, `AKR1C1`, `AKR1C2`, `AKR1C4`) during carbonyl-reduction detoxification of the tobacco carcinogen NNK. No confirmed `IC50` or `Ki` for drospirenone on human 11β-HSD1 cortisol regeneration is established in ChEMBL.
- **Primary & Off-Target Steroid Receptor Pharmacology (`CHEMBL1509`):**
  - **Mineralocorticoid Receptor (`CHEMBL1994`):** Potent **antagonist** (~8-fold antimineralocorticoid potency of spironolactone; RBA ~100% of aldosterone).
  - **Progesterone Receptor (`CHEMBL208`):** Potent **agonist** (`IC50 = 43.3 nM` in ChEMBL; literature range `2–43.3 nM`).
  - **Androgen Receptor (`CHEMBL1871`):** Weak **antagonist** (`IC50 = 630.0 nM` in ChEMBL).

---

## 3. Oral Bioavailability, Human PK & Dose Realism
- **Oral Absorption & Metabolism:** Well absorbed orally with human absolute bioavailability **`%F = 76–85%`** (dose-proportional `1–10 mg`). Undergoes extensive hepatic and extrahepatic metabolism (lactone ring opening to the inactive acid form, reduction/sulfation to 4,5-dihydrodrospirenone-3-sulfate, and `CYP3A4`-mediated oxidation); terminal half-life `t1/2 ~ 30 h` (`25–33 h`). No specialized delivery formulation (liposomal/phytosomal) is needed.
- **Clinical `Cmax` & Free Fraction:**
  - `Slynd` (4 mg monotherapy): single-dose `Cmax ~ 27 ng/mL` (`~73.7 nM` total); steady-state `Cmax ~ 41 ng/mL` (`~111.9 nM` total after ~10 days; `Tmax = 2–6 h`).
  - `Yaz` (3 mg + 0.02 mg ethinyl estradiol): single-dose `Cmax ~ 38 ng/mL` (`~103.7 nM` total; `Tmax = 1.5–2 h`).
  - **Plasma Protein Binding:** **`95–97%`** bound to serum albumin (negligible SHBG/CBG binding).
  - **Unbound `Cmax,u`:** Only **`~3.4–5.6 nM`** at 4 mg steady-state (`~2.2–3.7 nM` single dose).
- **PK/Target Mismatch:** At `3.4–5.6 nM` unbound, drospirenone fully engages `CHEMBL1994` (MR) and overlaps `CHEMBL208` (PR `IC50 = 2–43.3 nM`), leaving **no endocrine-sparing window** to selectively inhibit `CHEMBL4235` (`P28845`) in vivo.

---

## 4. Clinical Safety & Regimen Classification
- **Classification:** `REJECTED_CLINICAL_SAFETY` (unsuitable for either `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` systemic repurposing).
- **Endocrine Toxicity:** Potent progestogenic (`CHEMBL208`), antimineralocorticoid (`CHEMBL1994`), and antiandrogenic (`CHEMBL1871`) activity causes unacceptable systemic sex-hormone disruption across general aging populations (including men and postmenopausal adults; e.g., `PMID:43152802` monitors testosterone/sexual function even in premenopausal women).
- **Hyperkalemia & Renal/Drug Contraindications:** Potent MR antagonism induces potassium retention; FDA labeling contraindicates use in renal impairment, hepatic dysfunction, and adrenal insufficiency, and warns against co-administration with ACE inhibitors, ARBs, potassium-sparing diuretics, or NSAIDs—standard co-medications in older adults.
- **Thromboembolic & Carcinogen-Detoxification Risks:** Combined drospirenone formulations carry an FDA Boxed Warning for smoking and serious cardiovascular/thromboembolic events (`PMID:42965049` examines VTE signals in EudraVigilance/FAERS), and monotherapy carries thromboembolic and hepatic tumor warnings. Furthermore, `PMID:28257955` demonstrates inhibition of 11β-HSD1/AKR-mediated NNK detoxification *in vitro*.
- **Clinical Trial Context:** Sampled trials (`NCT00413062`, `NCT00640224`, `NCT04256200`, `NCT07340190`) evaluate contraception, endometriosis, or PCOS—none support systemic 11β-HSD1 geroprotection.

---

## 5. Chemical Access & Regulatory Status
- **Identifiers:** CAS `67392-87-4` | PubChem CID `68873` | `CHEMBL1509`.
- **Availability:** Commercially available as a prescription-only (Rx) generic pharmaceutical (e.g., drospirenone `4 mg` or combined with ethinyl estradiol `3 mg` / estetrol, `PMID:42976648`) and from research chemical vendors; **not available OTC**.