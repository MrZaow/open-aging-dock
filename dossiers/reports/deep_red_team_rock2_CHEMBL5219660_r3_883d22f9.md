<!-- task_key=deep_red_team:rock2_CHEMBL5219660:r3 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

# Tier 6 Deep Red-Team Audit: `JT-001` (`CHEMBL5219660`) vs. ROCK2 (`CHEMBL2973`)

**Verdict:** `DOWNGRADE_RISK`  
**Regimen & Safety Classification:** `REJECTED_CLINICAL_SAFETY`

---

## Critical Identity & Phase-Annotation Artifact
The candidate record assigns `CHEMBL5219660` (`JT-001`) to **Phase 3** and links five ClinicalTrials.gov records (`NCT05355077`, `NCT06093230`, `NCT05279235`, `NCT06093308`, `NCT06165965`). This is a **database name-collision artifact**:
* All five `NCT` records—including `NCT05279235` (*"Efficacy and Safety of JT001 (VV116) Compared With Favipiravir"*)—evaluate **VV116 (mindeudesivir)**, an oral nucleoside antiviral developed by Junshi Biosciences/Vigonvita.
* By contrast, `CHEMBL5219660` (`PubChem CID: 135240787`, `CAS: 2238819-65-1`, MW `402.5 g/mol`, SMILES `O=C(Nc1c2c(cc3c1CCC3)CCC2)NS(=O)(=O)c1cnn2c1OCCC2`, IUPAC `1-(6,7-dihydro-5H-pyrazolo[5,1-b][1,3]oxazin-3-ylsulfonyl)-3-(1,2,3,5,6,7-hexahydro-s-indacen-4-yl)urea`) is **Jecure Therapeutics' preclinical NLRP3 inflammasome inhibitor JT001 / NLRP3-IN-19**.
* Consequently, `CHEMBL5219660` has **no human clinical safety or PK validation** (`ChEMBL max_phase = 3.0` is an upstream cross-mapping error).

---

## 1. Patent / Freedom-to-Operate (FTO) & Prior Art
* **Active Patent Barrier:** Jecure Therapeutics (acquired by Genentech/Roche in 2018) filed composition-of-matter/genus patent coverage for this `6,7-dihydro-5H-pyrazolo[5,1-b][1,3]oxazine-3-sulfonylurea` NLRP3 series, including **WO2018136890A1** (*"Chemical compounds as inhibitors of interleukin-1 activity"*).
* **FTO Assessment:** No generic expiry or open-source FTO exists; composition-of-matter protection from 2018 filings would remain active into ~2038, and aging/fibrosis/NASH method-of-use space around this scaffold is owned by Jecure/Genentech.

---

## 2. PubMed Novelty & ChEMBL Close-Analog Selectivity
* **Zero ROCK2 Validation:** Direct ChEMBL queries confirm **0 bioactivity records** against `CHEMBL2973` (ROCK2) for both `CHEMBL5219660` and its sole >=0.70 Tanimoto analog in ChEMBL (`CHEMBL5418177`, 96.1% Tanimoto similarity, `max_phase = None`, `THP-1` `IC50 = 200.0 nM`). PubMed searches also show **no published evidence** of JT-001 inhibiting or modulating ROCK2; the `-10.389 kcal/mol` docking/MD score (`STABLE_BINDER`) is strictly an unvalidated *in silico* prediction.
* **Primary Target (NLRP3 Inflammasome):** All verified experimental potency is for **NLRP3** (`CHEMBL1741208` / `PMID: 36279149`, `PMID: 37308266`, `PMID: 37639823`):
  * Human PBMC IL-1β inhibition: `IC50 = 63.0 nM` (`pChEMBL = 7.20`)
  * Human whole blood IL-1β inhibition: `IC50 = 1210.0 nM` (`pChEMBL = 5.92`), `IC90 = 6490.0 nM`
  * Preclinical efficacy in murine NASH/liver fibrosis and Muckle-Wells syndrome models (`PMID: 37308266`).

---

## 3. Oral Bioavailability, PK & Clinical Dose Realism
* **Preclinical PK (`CHEMBL5214989` / `PMID: 36279149`):**
  * **Low-to-moderate oral bioavailability (`%F`):** `17.0%` (cynomolgus monkey), `18.0%` (CD-1 mouse), `28.0%` (Beagle dog), and `30.0%` (Sprague-Dawley rat) at 1 mg/kg.
  * **Permeability & Solubility:** Moderate MDCK `Papp = 1.8 × 10^-6 cm/s` and kinetic solubility `102 µM` (`102,000 nM`).
  * **Systemic Clearance & Half-Life:** Low IV clearance (`1.0–2.4 mL/min/kg` across mouse/rat/dog/cyno; human hepatocyte `CL < 6.2 mL/min/kg`), low `Vdss` (`0.08–0.2 L/kg`), and short IV `T1/2` (`1.1–2.9 h`).
* **Unbound Exposure Liability:** Human plasma protein binding (`PPB`) is **`98.6%`** (`fu = 0.014`), driving a ~19-fold potency shift from PBMC (`63 nM`) to human whole blood (`1210 nM`). Because **human clinical PK/Cmax for `CAS 2238819-65-1` does not exist** (no Phase 1 trial has been conducted on this molecule), unbound plasma `Cmax` at safe human doses cannot be verified and cannot justify chronic ROCK2 engagement. Formulation changes (e.g., lipidic/amorphous dispersion) would not resolve the underlying toxicity liabilities below.

---

## 4. Safety, Toxicity Flags & Counter-Screen Requirements
* **Severe Class DILI Liability:** `PMID: 36279149` explicitly describes discovering **GDC-2394** (the direct 6-(S)-methylamino clinical successor on the identical `hexahydro-s-indacene` sulfonylurea + `pyrazolo[5,1-b][1,3]oxazine` core) to *"overcome preclinical safety obstacles"* in the JT-001 series. Even after optimization, Genentech's Phase 1 trial of **GDC-2394** (`PMID: 37350225`, *Clin Transl Sci* 2023) was **halted after two healthy volunteers developed Grade 4 drug-induced liver injury (DILI)** despite favorable PK and PD.
* **Preclinical Renal Toxicity Signal:** ChEMBL document `CHEMBL5214989` (`PMID: 36279149`) records 14-day cynomolgus monkey renal toxicity endpoints for `CHEMBL5219660` at `100–300 mg/kg/day` (kidney weight increase, BUN elevation, and retrograde nephropathy).
* **hERG & Cytotoxicity:** Preclinical hERG (`CHEMBL240`) inhibition was low (`4.1%` at `1 µM`, `9.7%` at `10 µM`), and acute human hepatocyte (`CHEMBL613690`) cytotoxicity was `IC50 > 100 µM`—showing that standard *in vitro* hepatocyte viability screens failed to predict clinical Grade 4 DILI in this chemotype.
* **AMES / QT / Mandatory Counter-Screens (if ever revisited preclinically):**
  1. **Primary-target biochemical & cellular counter-screen:** Enzymatic ROCK2 (`CHEMBL2973`) and ROCK1 `IC50` + cellular p-MYPT1 inhibition vs. NLRP3 (`CHEMBL1741208`) selectivity.
  2. **Genotoxicity & Cardiac:** AMES mutagenicity assay and full hERG/Cav1.2/Nav1.5 patch-clamp + *in vivo* QT telemetry (not publicly reported for `CHEMBL5219660`).
  3. **Mechanistic DILI & Renal Safety:** Reactive metabolite trapping (GSH/cyanide), BSEP/MRP2 bile-acid transporter inhibition, mitochondrial toxicity, and 14-day repeat-dose hepatic/renal histopathology—especially given GDC-2394's clinical Grade 4 DILI failure.

---

## 5. Lab & OTC Access
* **CAS Number:** `2238819-65-1` (verified).
* **Availability:** Available strictly as a **preclinical research reagent** from specialty chemical vendors (e.g., MedChemExpress, Adooq). **Not FDA/EMA-approved, not available OTC, and not a cheap generic.**

---

## Summary Decision
`CHEMBL5219660` (`JT-001`) must be downgraded (`DOWNGRADE_RISK` / `REJECTED_CLINICAL_SAFETY`): its Phase 3 annotation is a false match to antiviral VV116, it lacks any experimental ROCK2 activity, it is covered by Jecure/Genentech patent `WO2018136890A1`, and its `hexahydro-s-indacene` pyrazolo-oxazine sulfonylurea chemotype carries **unacceptable clinical Grade 4 DILI risk** (`PMID: 37350225`).