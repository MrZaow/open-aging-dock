<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL113750 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Tier 10 Clinical PK & Exposure Audit: `15pgdh_CHEMBL113750`

## 1. Candidate Overview
- **Candidate ID:** `15pgdh_CHEMBL113750`
- **Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`)
- **Molecule:** `CHEMBL113750` | PubChem CID `10640029` | BindingDB `BDBM50091638`
- **IUPAC Name:** `5-[3-(4-Benzyl-piperidin-1-yl)-prop-1-ynyl]-1H-indole`
- **SMILES:** `C(#Cc1ccc2[nH]ccc2c1)CN1CCC(Cc2ccccc2)CC1`
- **Development Phase:** Preclinical / `Catalog` (ChEMBL `max_phase: None`, `oral: False`, no `pref_name`, no CAS registry entry in PubChem)
- **In Silico Profile:** Consensus score `-10.968 kcal/mol`; MD verdict `STABLE_BINDER`
- **Physicochemical Properties (ChEMBL / PubChem):** Formula `C23H24N2`, MW `328.46 g/mol`, `XLogP = 5` (`ALogP = 4.47`), `PSA = 19.03 Å²`, `HBD = 1`, `HBA = 1`, rotatable bonds `3–4`, `QED = 0.70`, Ro5 violations `0`.

## 2. Human Dosing & Pharmacokinetic Parameters
No FDA/EMA drug label, human clinical PK study, or published animal PK dataset exists for `CHEMBL113750`:

| Parameter | Value / Status | Evidence Source |
| :--- | :--- | :--- |
| **Human Oral Dosing Regimen** | None established (preclinical catalog analog) | ChEMBL (`max_phase: None`, `oral: False`); ClinicalTrials.gov (`0` trials) |
| **Oral Bioavailability (`%F`)** | Not determined (`N/A`) | ChEMBL / EuropePMC / PubChem (`CHEMBL1133639`, PMID `10978188`) |
| **Plasma Protein Binding (`fu`)** | Not determined (`N/A`); likely low `fu` given `XLogP = 5` | PubChem CID `10640029` / ChEMBL properties |
| **Human Total `Cmax`** | None / unmeasured (`N/A`) | No human administration records |
| **Human Unbound `Cmax`** | None / unmeasured (`N/A`) | No human administration records |
| **Elimination Half-Life (`t1/2`)** | Not determined (`N/A`) | No human or preclinical PK records |
| **BBB Penetration** | Unmeasured (`N/A`); CNS-penetrant physicochemical space (`PSA = 19.03 Å²`, `MW = 328.46`, `XLogP = 5`) | PubChem / ChEMBL; SAR series in PMID `10978188` |

## 3. Target Potency, Off-Target Activity & Exposure Comparison
- **15-PGDH Potency:** No experimental `15-PGDH` enzymatic `IC50` or `Kd` is reported in ChEMBL, PubChem BioAssay, or EuropePMC for `CHEMBL113750`. Support is strictly computational (`-10.968 kcal/mol`, `STABLE_BINDER`).
- **Known Experimental Bioactivity (Off-Target):** In ChEMBL (`CHEMBL1133639`; *J. Med. Chem.* 2000, 43, 3408–3419; PMID `10978188`; DOI `10.1021/jm000023o`), `CHEMBL113750` was tested against cloned rat/human NMDA receptor subtypes (`CHEMBL2015`, Glutamate receptor ionotropic, NMDA 1) expressed in *Xenopus* oocytes:
  - **NR1A/2B:** `IC50 = 15,000 nM` (`15 µM`, `pChEMBL = 4.82`)
  - **NR1A/2A:** `IC50 > 100,000 nM`
  - **NR1A/2C:** `IC50 > 100,000 nM`
  - In PMID `10978188`, the indole subseries displayed weaker NR1A/2B activity than the phenol/benzimidazolone leads and was not advanced to oral *in vivo* 6-OHDA rat testing or PK characterization (unlike benzimidazolone compound 46b).
- **PK vs. Potency Gap:** Because human oral dosing, `%F`, `fu`, and `Cmax` are entirely uncharacterized (`0 nM` / `N/A` human exposure), no unbound human plasma `Cmax` is available to reach or exceed a therapeutic `15-PGDH` `IC50`. Furthermore, high lipophilicity (`XLogP = 5`) poses typical metabolic clearance, solubility, and high plasma protein binding hurdles, alongside micromolar NMDA NR1A/2B off-target activity and low PSA (`19.03 Å²`) indicating potential CNS penetration risk.

## 4. ClinicalTrials.gov Audit
- **Total Trials Found:** `0` (`clinical_trials_count: 0` in pre-fetched API evidence; `0` studies returned on live ClinicalTrials.gov v2 API query for `CHEMBL113750` / `benzylpiperidine indole`).
- **Aging / Age-Related Trials:** None (`0` NCT IDs).

## 5. Verdict: `PK_LOW_EXPOSURE`
`CHEMBL113750` (`5-[3-(4-benzylpiperidin-1-yl)prop-1-yn-1-yl]-1H-indole`) is an unapproved preclinical catalog screening molecule with **no human dosing regimen, no established oral bioavailability (`%F`), no human `Cmax` (total or unbound), and zero clinical trials**. Consequently, human systemic exposure is absent/unestablished (`PK_LOW_EXPOSURE`) and cannot currently support chronic or pulsed `15-PGDH` target engagement without full preclinical ADME/PK characterization and safety profiling (including CNS/NMDA off-target evaluation).