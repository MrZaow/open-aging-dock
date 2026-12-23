## Tier 1 Primary Audit: Isosteviol (`BROAD_02300`) vs. 11β-HSD1 (`CHEMBL4235` / UniProt `P28845`)

### 1. Verdict & Regimen Classification
- **Audit Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Prospective Regimen Fit:** **`CHRONIC_DAILY_CANDIDATE`** *(contingent on biochemical `IC50` confirmation and oral PK/formulation validation; not `REJECTED_CLINICAL_SAFETY` and not `INTERMITTENT_PULSE_ONLY`)*

---

### 2. Structural & Docking Assessment
- **Identity:** Isosteviol (`CHEMBL462653`, PubChem `CID 99514`, `CAS 27975-19-5`), an *ent*-beyerane tetracyclic diterpene derived from acid hydrolysis of *Stevia rebaudiana* stevioside (`MW 318.46`, `XLogP 4.3`, `PSA 54.37 Å²`, `HBD 1`, `HBA 2`, `RotB 1`, `QED 0.7772`, `0` Lipinski violations).
- **Docking & Pocket Engagement:** Strong consensus score of **`-10.628 kcal/mol`** (`conf1: -10.151 kcal/mol`, `conf2: -11.105 kcal/mol`) against human 11β-HSD1 (`CHEMBL4235`, UniProt `P28845`), with `15` binding-site contacts and `2` polar interactions. Notably, the docked pose engages catalytic **`SER170_A`** and the **`NDP501_A`** (NADPH) cofactor alongside hydrophobic pocket residues (`THR124_A`, `LEU126_A`, `LEU171_A`, `ALA172_A`, `LEU215_A`, `GLY216_A`, `LEU217_A`, `ALA226_A`).
- **Chemical Novelty:** `max_tanimoto = 0.2432` vs. known `CHEMBL4235` ligands indicates scaffold novelty relative to standard non-steroidal 11β-HSD1 inhibitors, despite sharing a rigid polycyclic carboxylic acid topology analogous to triterpenoid inhibitors (e.g., glycyrrhetinic acid).

---

### 3. PubMed Novelty & ChEMBL Target Validation
- **Literature Precedent (`PMID:18201205`):** In a 9-week *in vivo* study in diabetic KKAy mice (`20 mg/kg/day` oral in chow), isosteviol improved insulin sensitivity, lowered triglycerides and body weight, and significantly altered **`11-beta-HSD-1` (`HSD11B1`)** mRNA expression in isolated pancreatic islets alongside key β-cell regulatory genes (`GLUT2`, `Ins1`, `Ins2`, `Pdx1`).
- **Biochemical Assay Gap:** Neither ChEMBL (`CHEMBL462653`) nor PubMed/EuropePMC reports a direct recombinant human 11β-HSD1 (`P28845`) enzymatic **`IC50`** or **`Ki`** for isosteviol. Thus, direct catalytic inhibition of 11β-HSD1 reductase activity (cortisone → cortisol) remains **unverified**.

---

### 4. Oral Bioavailability, First-Pass Metabolism & Clinical PK Realism
- **Zero Human Clinical PK Data:** ClinicalTrials.gov shows **`0` registered clinical trials**, and ChEMBL lists `max_phase: null` (despite BroadHub's `"Phase 2"` annotation, which appears to reflect broader steviol glycoside/preclinical *isosteviol sodium* status rather than Phase 2 human testing of free oral isosteviol). No human oral `%F` or unbound plasma `Cmax` values exist for isosteviol.
- **Severe Acid-pH Solubility Limitation (`PMID:34589404`):** Isosteviol displays negligible solubility in gastric/acidic media (**`<20.00 ng/mL`** at pH 1.0 and pH 4.5) and poor pure-water solubility (**`129.58 ng/mL`**, ~`0.41 uM`), increasing to `20,074.30 ng/mL` (~`63 uM`) only at pH 6.8. While rodent studies report ~60.4% oral `%F` in Sprague-Dawley rats, specialized delivery (e.g., cyclodextrin metal-organic frameworks `STV@CD-MOF` in `PMID:34589404`, sodium salt `STVNa` in `PMID:39783228`, or phytosome/lipid encapsulation) is likely needed for reliable human absorption.
- **First-Pass Glucuronidation Risk:** By analogy to oral steviol glycosides in humans (`PMID:36057030`), absorbed diterpene aglycones undergo rapid hepatic UGT glucuronidation (`steviol glucuronide` human `Cmax` ~`1,472–1,886 ng/mL`, `Tmax 8–12 h`, `t1/2 ~14 h`), leaving free unconjugated aglycone nearly undetectable in human plasma. Without human unbound `Cmax` measurements, systemic exposure cannot yet be benchmarked against the predicted nanomolar docking affinity.

---

### 5. Off-Target Pharmacology & Clinical Safety
- **ChEMBL (`CHEMBL462653`) Off-Target Profile:** Clean non-cytotoxic profile across human cancer cell lines (`IC50 > 50,000 nM` in HeLa `CHEMBL399`, Raji `CHEMBL614628`, A549 `CHEMBL392`, SGC-7901 `CHEMBL614909`; `IC50 > 100,000 nM` in PC-3 `CHEMBL390` and HCT-116 `CHEMBL394`). Minimal activity on `HDAC6` (`CHEMBL1865`, `11.5%` / `-3.58%` inhibition) and `SARS-CoV-2` (`CHEMBL4303835`, `IC50 = 19.95–20.0 uM`). Notably, potent vasorelaxation (`EC50 = 57.41 nM`) was recorded in isolated rat aorta (`CHEMBL613606`).
- **Safety Gaps:** No human DILI, hERG (`CHEMBL240`), or black-box warnings are reported; 9-week oral dosing in KKAy mice (`20 mg/kg/day`, `PMID:18201205`) was well tolerated, and the parent steviol glycoside class (`E960`) holds an EFSA ADI of `4 mg/kg bw/day` steviol equivalents (`PMID:39502654`). However, dedicated human GLP safety, hERG patch-clamp, and chronic hepatic/endocrine profiling for free isosteviol remain incomplete.

---

### 6. Lab & OTC Access
- **CAS & Commercial Availability:** Confirmed `CAS 27975-19-5` (`CID 99514`), commercially available from fine-chemical vendors as a research reagent.
- **OTC Status:** **Not available as a standardized OTC supplement or generic drug.** Commercial *Stevia* OTC products contain steviol glycosides (stevioside/rebaudioside A), which gut microbiota convert to *steviol*—not *isosteviol* (an acid-rearranged structural isomer).

---

### 7. Recommended Tier 2 Validation Steps
1. **Biochemical Assay:** Measure direct human recombinant 11β-HSD1 (`P28845` / `CHEMBL4235`) enzymatic `IC50`/`Ki` (and 11β-HSD2 selectivity) for isosteviol vs. carbenoxolone.
2. **ADME/PK & Formulation:** Determine human hepatocyte UGT glucuronidation rate, plasma protein binding (`fu`), Caco-2 permeability, and evaluate salt/cyclodextrin (`STV@CD-MOF`) or lipid formulation to bypass pH 1–4.5 insolubility (`<20 ng/mL`).
3. **Safety Panel:** Run standard hERG (`CHEMBL240`) and HepG2/primary hepatocyte cytotoxicity screens before *in vivo* aging-target progression.