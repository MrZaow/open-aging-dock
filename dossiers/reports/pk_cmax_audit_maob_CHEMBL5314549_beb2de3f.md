<!-- task_key=pk_cmax_audit:maob_CHEMBL5314549 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Clinical Pharmacokinetics Audit: Vamagloxistat (`CHEMBL5314549`) for MAO-B

## 1. Compound & Target Identity
- **Candidate:** Vamagloxistat (`BBP-711`, `ORF-229`, UNII `YV7H6F9E6V`, `CAS 2408241-62-1`, PubChem `CID 147368503`, `CHEMBL5314549`)
- **Structure / SMILES:** `O=C(O)c1nn[nH]c1Oc1ccc(-c2ccc(C3CC(F)(F)C3)cc2)cc1` (`C19H15F2N3O3`, MW `371.34 g/mol`)
- **Physicochemical Profile:** `XLogP = 4.2` (ChEMBL `alogp = 4.47`), `TPSA = 88.10 Å²`, `HBD = 2`, `HBA = 4`, rotatable bonds = `5`, acidic `1H-1,2,3-triazole-5-carboxylic acid` moiety.
- **Intended vs. Audited Target:** Experimentally, Vamagloxistat is a **glycolate oxidase (GO / HAO1)** inhibitor (`IC50 = 15.4 nM`, `KD = 6.31 nM`) developed for Primary Hyperoxaluria Type 1 (PH1) and recurrent calcium oxalate kidney stones. ChEMBL records **0 bioactivity or mechanism entries** for `CHEMBL5314549` against **Monoamine oxidase B (MAO-B)** (auditing a computational hit: consensus `-12.073 kcal/mol`, `STABLE_BINDER`).

---

## 2. Human Dosing & Clinical Trial Verification
- **Regulatory Status:** Unapproved investigational small molecule (`first_approval: null`, ChEMBL `max_phase: 2.0`). **No FDA or EMA label exists.**
- **ClinicalTrials.gov:**
  - **`NCT04876924`** (*A Study of BBP-711 (ORF-229) in Healthy Adult Volunteers*; sponsor: Cantero Therapeutics, a BridgeBio company; `N = 92`, completed Feb 2022, `hasResults: False`).
  - **Regimen Evaluated:** Oral suspension in Single Ascending Doses (**SAD: 40–3,000 mg**), Multiple Ascending Doses (**MAD: 75–1,000 mg once daily [QD]**), and SAD food-effect cohorts.
  - **Aging / Neurodegeneration Trials:** **0 trials** found on ClinicalTrials.gov for aging, age-related disorders, or CNS/MAO-B indications (planned Phase 2/3 studies focused on PH1 and recurrent nephrolithiasis).

---

## 3. Pharmacokinetic Parameters & BBB Penetration
| Parameter | Verified Human / Preclinical Evidence | Source / Audit Status |
| :--- | :--- | :--- |
| **Oral Dose & Regimen** | 75–1,000 mg QD (MAD); 40–3,000 mg (SAD) | `NCT04876924` / BridgeBio Phase 1 disclosures |
| **Oral Bioavailability (`%F`)** | **Not publicly disclosed** in humans (favorable oral PK in rodents) | Unreported (`NCT04876924` `hasResults: False`; 0 PubMed PK papers) |
| **Total & Unbound `Cmax`** | **Not publicly disclosed** (quantitative `Cmax`/`AUC` withheld) | `Cmax` was a secondary endpoint in `NCT04876924` without posted results |
| **Plasma Protein Binding (`fu`)** | **Not publicly disclosed** (expected low `fu` given lipophilic acid, `XLogP 4.2`) | Unreported in ChEMBL/PubMed |
| **`Tmax` & Half-Life (`t1/2`)** | `Tmax ~2.5 h`; terminal `t1/2 ~26 h` (supports QD dosing) | BridgeBio Phase 1 clinical summary |
| **Tissue Distribution & BBB** | **Hepatotropic** (`liver AUC0-24hr > plasma`); **no BBB/CSF data** | Carboxylate + `TPSA 88.10 Å²` strongly limits passive CNS/BBB entry |
| **Safety / Tolerability** | Well-tolerated up to 3,000 mg SAD and 1,000 mg QD MAD (mild-to-moderate AEs) | Phase 1 healthy volunteer disclosures (`NCT04876924`) |

---

## 4. Potency vs. Unbound Exposure & Verdict
- **Exposure–Potency Gap:** Because quantitative human `Cmax`, `fu`, and `%F` remain unpublished (`0` PubMed PK articles; `NCT04876924` has no posted numerical PK data), unbound human plasma `Cmax,u` cannot be verified. Furthermore, Vamagloxistat has **no experimentally confirmed MAO-B potency** (`0` ChEMBL records).
- **CNS Target Barrier:** MAO-B modulation for aging/neuroprotection requires **unbound brain exposure (`Cb,u`)**. Vamagloxistat's ionized carboxylic acid group at physiological pH (`TPSA 88.10 Å²`) and hepatotropic distribution (`liver AUC0-24hr > plasma`) are optimized for hepatic GO inhibition (>95% target engagement, 10–15-fold plasma glycolate increase) rather than BBB penetration, making effective unbound brain concentrations for MAO-B unlikely.
- **Safety:** Not blocked by clinical toxicity (clean Phase 1 up to 3,000 mg SAD / 1,000 mg QD).

### **Verdict: `PK_LOW_EXPOSURE`**
Quantitative human `Cmax`, `fu`, and `%F` are undisclosed, experimental MAO-B potency is absent, and the hepatotropic carboxylic-acid scaffold (`TPSA 88.10 Å²`) predicts insufficient unbound CNS exposure to engage brain MAO-B.