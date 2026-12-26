# Tier 1 Primary Audit: DROPRENILAMINE (`CHEMBL2106278`) vs. 15-PGDH (`CHEMBL1293255`)

## 1. Executive Summary & Verdict
- **Audit Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit Classification:** `REJECTED_CLINICAL_SAFETY` (unsuitable for either `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` geroprotective dosing)
- **Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`, `CHEMBL1293255`, UniProt `P15428`)
- **Candidate:** Droprenilamine (`CHEMBL2106278`, PubChem `CID:65470`, CAS `57653-27-7` free base / `59182-63-7` HCl, `MG 8926`, formerly *Valcor*)

Although droprenilamine shows strong *in silico* binding stability and structural novelty against 15-PGDH (`consensus = -10.161 kcal/mol`, `max_tanimoto = 0.2031`, MD `STABLE_BINDER`), it is an obsolete, clinically discontinued `3,3-diphenylpropylamine` antianginal/vasodilator structurally analogous to prenylamine (`CHEMBL542`). It exhibits direct cardiac sinoatrial node slow $\text{Ca}^{2+}$-channel suppression at `10 uM` (`PMID:9127964`), carries class-wide QT-prolongation / *Torsades de Pointes* risk, has extreme lipophilicity (`XLogP = 7.1`, `PSA = 12.03`), lacks ChEMBL oral status (`oral = false`) and human PK/safety data (`0` ClinicalTrials.gov records), and has zero experimental 15-PGDH potency validation.

---

## 2. Computational Binding & Target Novelty (`15-PGDH` / `P15428`)
- **Docking & MD Profile:** Consensus affinity `-10.161 kcal/mol` (`conf1 = -9.904`, `conf2 = -10.418 kcal/mol`), `QED = 0.6092`, `18` protein-ligand contacts (`1` polar) engaging `ALA140_A, ASN95_A, GLN147_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, LEU191_A`. MD confirms `STABLE_BINDER` (`RMSD mean = 1.683 A`, interaction energy `-32.92 kcal/mol`).
- **Scaffold & Literature Novelty:** High structural novelty vs. known 15-PGDH ligands (`max_tanimoto = 0.2031`). PubMed search for `droprenilamine OR "MG 8926" OR MG8926` against `15-PGDH`/`HPGD`/aging returned **0 publications** (entire PubMed corpus for droprenilamine is only **2 papers**: `PMID:9127964`, `PMID:837018`). No experimental `IC50` or `Ki` against `P15428` exists in ChEMBL or PubMed.

---

## 3. ChEMBL Pharmacology & Known Off-Targets
- **ChEMBL Record (`CHEMBL2106278`):** Classified as a small molecule (`max_phase = 2.0`, `withdrawn_flag = false`, `oral = false`), with **0 annotated mechanisms** and **0 bioactivity rows** in ChEMBL.
- **Established Cardiovascular Pharmacology:** Droprenilamine (`MG 8926`) is a cyclohexyl analog of prenylamine (`3,3-diphenylpropylamine` class) developed as a coronary vasodilator and antiarrhythmic:
  - In isolated rabbit sinoatrial (SA) node (`PMID:9127964`), `10 uM` (`10,000 nM`) `MG 8926` significantly prolonged cycle length and decreased diastolic depolarization rate and action potential upstroke velocity via slow $\text{Ca}^{2+}$-channel inhibition (stronger than equimolar `10 uM` prenylamine).
  - In anesthetized greyhounds and guinea pigs (`PMID:837018`), `1–5 mg/kg` IV suppressed coronary-ligation and ouabain-induced arrhythmias and reduced myocardial ischemia markers.

---

## 4. Human Oral Bioavailability (%F), PK & Exposure vs. Predicted Affinity
- **Missing Human PK:** No published human oral bioavailability (`%F`), unbound plasma `Cmax`, `Tmax`, `t1/2`, or standardized modern human clinical dosing regimen exists (`0` trials on ClinicalTrials.gov; ChEMBL `oral = false`).
- **Physicochemical Liabilities:** `MW = 335.5 Da`, `XLogP = 7.1` (PubChem) / `alogp = 6.16` (ChEMBL), `PSA = 12.03 A^2`, `8` rotatable bonds (`SMILES: CC(CC1CCCCC1)NCCC(c1ccccc1)c1ccccc1`). Extreme lipophilicity (`XLogP = 7.1`) combined with a basic secondary amine predicts poor aqueous solubility, extensive CYP-mediated hepatic first-pass metabolism, high nonspecific plasma protein binding (very low unbound fraction $f_u$), and tissue sequestration.
- **Exposure Gap:** Without verified human oral `%F`, unbound `Cmax`, or experimental 15-PGDH `IC50`/`Ki`, systemic target engagement cannot be established, whereas cardiac ion-channel modulation occurs in the low micromolar (`10 uM`) range (`PMID:9127964`).

---

## 5. Clinical Safety, Class Liability & Commercial Status
- **Cardiac & Class Safety Liability:**
  1. Direct SA-node automaticity and conduction depression (`10 uM`, `PMID:9127964`), posing bradycardia, AV/SA-block, and hemodynamic risks in older adults.
  2. Shares the `3,3-diphenylpropylamine` pharmacophore of **prenylamine** (`CHEMBL542`, which shows `KCNH2`/hERG binding `AC50 > 30000 nM` in `CHEMBL5291721` membrane filtration assay yet was clinically withdrawn worldwide for acquired QT prolongation and *Torsades de Pointes*).
  3. Lacks modern GLP hERG patch-clamp, DILI, genotoxicity, or chronic carcinogenicity safety packages.
- **CAS Verification & Commercial Availability:**
  - Verified CAS: **`57653-27-7`** (free base; `CHEMBL2106278`, `CID:65470`, `UNII-31IPX0ZD7R`, `KEGG D03915`, `CHEBI:135426`, `DTXSID10866639`) and **`59182-63-7`** (HCl salt).
  - Commercial/Regulatory Status: Formerly marketed in Italy by Maggioni under the trade name *Valcor*, subsequently discontinued/withdrawn from clinical therapy as safer antianginals emerged and prenylamine-class arrhythmia risks curtailed use. **Not available OTC or as an approved prescription product**; available only as a chemical reference standard.