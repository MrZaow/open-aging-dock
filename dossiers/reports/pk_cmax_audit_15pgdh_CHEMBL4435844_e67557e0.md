<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL4435844 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Tier 10 PK Cmax Audit: `CHEMBL4435844` (Target: 15-PGDH)

## 1. Candidate Identity & Development Status
- **Candidate ID / ChEMBL ID:** `15pgdh_CHEMBL4435844` / `CHEMBL4435844`
- **PubChem / BindingDB / InChIKey:** PubChem `CID 155511477` | `BDBM50506881` | `HQTNGNNCVJXQRC-UHFFFAOYSA-N`
- **IUPAC Name:** `7-[2-(3,4-dihydro-1H-isoquinolin-2-yl)ethoxy]-3,4-dimethylchromen-2-one`
- **SMILES:** `Cc1c(C)c2ccc(OCCN3CCc4ccccc4C3)cc2oc1=O`
- **Physicochemical Profile:** Formula `C22H23NO3`, MW `349.43 g/mol`, ALogP `3.85` (XLogP `3.7`), TPSA `42.68 Å²` (ChEMBL) / `38.8 Å²` (PubChem), HBD `0`, HBA `4`, Rotatable Bonds `4`, Lipinski Ro5 violations `0`, QED `0.67`.
- **Clinical / Regulatory Status:** `max_phase = null` (preclinical catalog/medicinal-chemistry compound; no FDA/EMA drug label, no OTC status, `0` ChEMBL mechanism records, `0` ChEMBL drug warnings).

## 2. Human Dosing, Bioavailability & PK Parameters
| Parameter | Value | Evidence Source |
| :--- | :--- | :--- |
| **Human Oral / OTC / Clinical Dose** | `N/A` (not dosed in humans) | ChEMBL (`max_phase: null`), ClinicalTrials.gov (`0` studies) |
| **Oral Bioavailability (`%F`)** | `N/A` (no human or animal PK reported) | PubMed (`0` PK papers), ChEMBL (`CHEMBL4325869`) |
| **Plasma Protein Binding (`fu`)** | `N/A` (unmeasured) | PubMed / ChEMBL |
| **Human Peak Plasma `Cmax` (Total & Unbound)** | `N/A` (effectively `0 nM` verified in humans) | No human clinical PK data |
| **Elimination Half-Life (`t1/2`)** | `N/A` (unmeasured) | PubMed / ChEMBL |
| **BBB Penetration** | `N/A` (no experimental brain/plasma ratio) | In silico profile (MW `349.43`, HBD `0`, TPSA `38.8–42.7 Å²`, XLogP `3.7`) suggests passive permeability plausibility, but weak P-gp/ABCB1 interaction (`IC50 = 15,000 nM`) and zero in vivo PK data |

## 3. Target Potency Comparison & ClinicalTrials.gov Check
- **Experimental Bioactivity (ChEMBL / PubMed):** The sole primary literature record for `CHEMBL4435844` is ChEMBL document `CHEMBL4325869` (**PMID `30384046`**, DOI `10.1016/j.ejmech.2018.10.043`, Rullo et al., *Eur J Med Chem* 2019), an in vitro medicinal chemistry SAR study of 1,2,3,4-tetrahydroisoquinoline/2H-chromen-2-one conjugates as P-glycoprotein modulators:
  - `CHEMBL4302` (ABCB1 / MDR1 / P-gp, MDCK calcein-AM efflux): `IC50 = 15,000 nM` (`15 µM`, `pChEMBL = 4.82`)
  - `CHEMBL3004` (MRP1, MDCK calcein-AM efflux): `IC50 > 100,000 nM` (`>100 µM`, selectivity index `SI > 7.0`)
- **15-PGDH Potency vs. Human Unbound `Cmax`:** No experimental biochemical or cellular `IC50`/`Ki` against human 15-PGDH exists in ChEMBL, PubChem, or PubMed; target engagement is supported solely by computational scoring (`consensus_kcal = -10.518`, `md_verdict = STABLE_BINDER`). With no human dosing regimen and no measured `%F`, `fu`, or plasma `Cmax`, verified human unbound exposure (`N/A` / `0 nM`) cannot be demonstrated to reach any plausible nanomolar or micromolar 15-PGDH `IC50`.
- **ClinicalTrials.gov Check:** `0` trials found (`clinical_trials_count = 0`; verified via ClinicalTrials.gov v2 API search for `CHEMBL4435844`, InChIKey `HQTNGNNCVJXQRC-UHFFFAOYSA-N`, and `"3,4-dimethylchromen-2-one"`). No aging or age-related clinical trials exist.

## 4. Audit Verdict: `PK_LOW_EXPOSURE`
`CHEMBL4435844` is an early preclinical tool compound from a 2019 in vitro P-gp/MRP1 SAR series (`PMID 30384046`) with no human dosing regimen, no `%F`, no `fu`, no `Cmax`, no `t1/2`, no BBB PK data, and zero clinical trials. Because human systemic unbound exposure is unestablished (`N/A` / `0 nM`) and no experimental 15-PGDH potency data exist, it cannot meet human PK reachability criteria and is classified as **`PK_LOW_EXPOSURE`**.