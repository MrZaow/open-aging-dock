<!-- task_key=red_team_audit:rock2_CHEMBL5219660 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

# Red-Team Audit: `rock2_CHEMBL5219660` (`JT-001`)

## Verdict: `DOWNGRADE_RISK` (Clinical-Stage Misannotation + Preclinical Nephrotoxicity + Poor PK/Unbound Exposure)

The prior `PROMISING_NOVEL` verdict (*"Oral Phase 3 NLRP3 inflammasome inhibitor"*) fails critical provenance, safety, and PK verification. Before spending additional GPU MD compute on `ROCK2`, this candidate should be **downgraded** for three independent reasons:

---

### 1. Severe Database Collision: "Phase 3" Is a Synonym Artifact
* **Actual Identity:** `CHEMBL5219660` (CAS `2238819-65-1`, PubChem CID `135240787`, sold by research vendors as **NLRP3-IN-19** / **JT-001**) is an **abandoned preclinical sulfonylurea NLRP3 inhibitor** (`1-(6,7-dihydro-5H-pyrazolo[5,1-b][1,3]oxazin-3-ylsulfonyl)-3-(1,2,3,5,6,7-hexahydro-s-indacen-4-yl)urea`) discovered by Jecure/Genentech and disclosed as a preclinical lead in **PMID `36279149`** (`CHEMBL5214989`, McBride et al., *J. Med. Chem.* 2022, DOI `10.1021/acs.jmedchem.2c01250`).
* **Why ChEMBL Shows `max_phase = 3.0`:** Automated synonym matching erroneously mapped `"JT-001"` / `"JT001"` onto **two unrelated clinical programs**:
  1. **VV116 (mindeudesivir / JT001):** An oral deuterated nucleoside antiviral for COVID-19 (`NCT05279235`, `NCT05355077`, `NCT06093230`, `NCT06093308`, `NCT05242042`, `NCT05341609`, `NCT05582629`).
  2. **Jeil Pharmaceutical's `JT-001`:** An antidiabetic fixed-dose component in Type 2 diabetes (`NCT05101135`, `NCT06165965`).
* **Conclusion:** `CHEMBL5219660` (`2238819-65-1`) has **zero human clinical trials** and **zero human PK/safety data**.

---

### 2. PubMed & Target Novelty (`ROCK2`)
* **Literature Check:** Neither PubMed/EuropePMC (`PMID 36279149`, `PMID 37639823` / `CHEMBL5532640`) nor ChEMBL contains any biochemical or cellular evidence that `CHEMBL5219660` inhibits or modulates **ROCK2** (`Rho-associated protein kinase 2`).
* **Mechanistic Plausibility Risk:** Its `hexahydro-s-indacen-4-yl sulfonylurea` scaffold is a canonical MCC950-class NLRP3 NACHT-domain binder (`CHEMBL1741208`, PBMC `IC50 = 63.0 nM`), lacking a typical kinase hinge-binding motif. The predicted `-10.389 kcal/mol` consensus score and `1.802 Å` MD RMSD are unvalidated *in silico* predictions without any kinase counter-screen.

---

### 3. Oral Bioavailability, Plasma Protein Binding & PK Realism
Data from `CHEMBL5214989` (`PMID 36279149`) show steep exposure barriers:
* **Low Oral Bioavailability (`%F` at 1 mg/kg):** Cynomolgus monkey `17.0%`, CD-1 mouse `18.0%`, Beagle dog `28.0%`, Sprague-Dawley rat `30.0%`.
* **Low Permeability & Short Half-Life:** MDCK `Papp = 1.8 × 10^-6 cm/s`; low Vdss (`0.08–0.2 L/kg`); rapid IV `T1/2` of `1.1 h` (rat), `1.4 h` (cyno), `1.9 h` (mouse), and `2.9 h` (dog).
* **Severe Plasma Protein Binding & Serum Shift:** Human `PPB = 98.6%` (`fu = 0.014`). Consequently, NLRP3 potency drops **19.2-fold** from human PBMC (`IC50 = 63.0 nM`) to human whole blood (`IC50 = 1210.0 nM`, `IC90 = 6490.0 nM`).
* **Clinical PK/Dose Realism:** No human unbound `Cmax` exists. Achieving micromolar total plasma levels to reach `fu`-corrected target engagement would require high oral dosing, directly colliding with its preclinical renal safety ceiling.

---

### 4. Regimen & Safety Classification: `REJECTED_CLINICAL_SAFETY`
* **Preclinical Nephrotoxicity (Hard Stop):** Per `CHEMBL5214989` (`PMID 36279149`), 14-day repeat-dose administration of `CHEMBL5219660` in cynomolgus monkeys at `100–300 mg/kg/day` caused **retrograde nephropathy**, **increased BUN**, and **increased kidney weight**. Overcoming this preclinical safety obstacle was the explicit rationale for synthesizing backup analog GDC-2394.
* **Other Safety Markers:** While hERG (`CHEMBL240`: `4.1%` inh at 1 µM, `9.7%` at 10 µM) and human hepatocyte cytotoxicity (`CHEMBL613690`: `IC50 > 100,000 nM`) appear benign, the non-human primate renal pathology precludes `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` aging use.

---

### 5. Lab & OTC Access
* **CAS:** `2238819-65-1` (CID `135240787`).
* **Availability:** Sold strictly as a preclinical research reagent (`NLRP3-IN-19` / `JT-001` via MedChemExpress, Adooq). **Not** an approved generic, **not** OTC, and **not** viable for human repurposing.