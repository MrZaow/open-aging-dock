<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL16303 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Tier 10 Clinical Pharmacokinetics Audit: `15pgdh_CHEMBL16303`

## 1. Compound Identity & Regulatory Status
- **Candidate ID:** `15pgdh_CHEMBL16303` (`CHEMBL16303` / PubChem `CID 44270821`)
- **Chemical Name:** `6-[4-(2H-tetrazol-5-yl)phenyl]-1,2,3,4,4a,5,6,7,8,8a-decahydroisoquinoline-3-carboxylic acid`
- **InChIKey:** `SXLQOFYKBAOYAZ-UHFFFAOYSA-N`
- **SMILES:** `O=C(O)C1CC2CC(c3ccc(-c4nn[nH]n4)cc3)CCC2CN1`
- **Development Phase:** `Catalog` / Preclinical (`max_phase: null`, `dosed_ingredient: false`, `first_approval: null`, no CAS registry number in PubChem).
- **Literature Provenance:** Described in Bleisch et al., *Bioorg. Med. Chem. Lett.* 1997, 7(9), 1161–1166 (DOI: `10.1016/S0960-894X(97)00185-6`, ChEMBL document `CHEMBL1129921`). Note that `CHEMBL16303` is a *para*-phenyl-spaced analog and is distinct from the clinical candidate tezampanel (`CHEMBL14935` / `CHEMBL3989703`, which carries an ethyl spacer).

---

## 2. Human Dosing, Oral Bioavailability (%F), Plasma Cmax & BBB Penetration
| PK Parameter | Verified Human Value | Evidence Source / Notes |
| :--- | :--- | :--- |
| **FDA / EMA Label** | None | Unapproved preclinical tool compound (`max_phase: null`) |
| **Oral / Clinical Dosing Regimen** | None established | No human dosing records (`pubmed_pk_safety: []`, `clinical_trials_count: 0`) |
| **Oral Bioavailability (`%F`)** | Unknown / Not reported | Zwitterionic diacid/tetrazole (`MW 327.39`, `XLogP 0`, `ALogP 1.81`, `TPSA 104 Å²`, `HBD 3`) suggests poor passive oral absorption without prodrug formulation |
| **Protein Binding (`fu`)** | Unknown / Not reported | No human plasma protein binding data available |
| **Peak Plasma `Cmax` (Total & Unbound)** | Unknown / Not established | Zero human PK studies in PubMed or ChEMBL |
| **Half-Life (`t1/2`)** | Unknown / Not reported | No human or published mammalian PK parameters |
| **BBB Penetration** | Unknown / Likely restricted | Polar zwitterionic scaffold (`TPSA 104 Å²`, `XLogP 0`, `3` H-bond donors) predicts poor passive CNS permeability |

---

## 3. Target Potency Comparison & ClinicalTrials.gov Check
- **Primary Audit Target (`15-PGDH`):**
  - Computational docking/MD indicates `consensus_kcal = -10.122` kcal/mol (`STABLE_BINDER`), but **zero experimental `15-PGDH` biochemical or cellular IC50/Ki records** exist in ChEMBL or PubMed (`pubmed_novelty: []`).
- **Known Experimental Pharmacology (ChEMBL `CHEMBL1129921`, 12 records):**
  - **AMPA receptor (`CHEMBL2093871`):** `[3H]AMPA` binding IC50 in rat brain membranes (`CHEMBL644177`) = `1,300 nM` (`pChEMBL 5.89`), `3,200 nM` (`pChEMBL 5.50`), and `55,400 nM` (`pChEMBL 4.26`); cortical slice AMPA depolarization IC50 (`CHEMBL783636`) = `13,400 nM` (`pChEMBL 4.87`), `14,900 nM` (`pChEMBL 4.83`), and `58,700 nM` (`pChEMBL 4.23`).
  - **NMDA receptor (`CHEMBL1907608`):** `[3H]-CGS-19,755` binding (`CHEMBL749992`) and cortical slice depolarization (`CHEMBL783638`) IC50 = `98,000 nM` (`pChEMBL 4.01`) to `>100,000 nM`.
- **Exposure vs. Potency Gap:** Because human oral `%F` and unbound plasma `Cmax` are completely uncharacterized (effectively `0 nM` verified human exposure), target coverage of `15-PGDH` cannot be established. Even if systemic exposure were achieved, micromolar AMPA antagonism (`1.3–58.7 µM`) poses a potential glutamatergic off-target liability.
- **ClinicalTrials.gov Check:** `0` registered trials (`clinical_trials_count: 0`; no aging or age-related clinical studies).

---

## 4. Final Verdict: `PK_LOW_EXPOSURE`
`CHEMBL16303` (`CID 44270821`) is an unapproved preclinical catalog molecule with no FDA/EMA label, zero ClinicalTrials.gov entries, zero PubMed human PK/safety records, and unfavorable polar zwitterionic physicochemical properties (`TPSA 104 Å²`, `XLogP 0`, `3` HBD) for oral absorption and BBB penetration. Without human dosing, `%F`, or unbound `Cmax` evidence, systemic exposure to engage `15-PGDH` is unverified and unsupported.