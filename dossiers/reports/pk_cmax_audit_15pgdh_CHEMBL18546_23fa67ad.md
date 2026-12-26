<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL18546 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Tier 10 Clinical PK & Cmax Audit: `CHEMBL18546` (`15-PGDH`)

## 1. Candidate Identity & Development Phase
- **Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH` / `HPGD`)
- **Candidate:** `CHEMBL18546` (`2-oxo-N-phenyl-1H-quinoline-3-carboxamide` / `2-keto-N-phenyl-1H-quinoline-3-carboxamide`; PubChem CID `13163170`; InChIKey `DZOOMZBMCVCDDF-UHFFFAOYSA-N`)
- **SMILES:** `O=C(Nc1ccccc1)c1cc2ccccc2nc1O` (keto tautomer: `C1=CC=C(C=C1)NC(=O)C2=CC3=CC=CC=C3NC2=O`)
- **Development Phase:** **Catalog / Preclinical** (`max_phase = null` in ChEMBL; no `pref_name`, no CAS registry entry in PubChem CAS lookup, no FDA/EMA drug label).
- **In Silico Docking / MD:** Consensus score `-9.872 kcal/mol` (`STABLE_BINDER`).

---

## 2. Human Dosing, Oral Bioavailability (%F), Plasma Cmax & BBB Penetration
| PK Parameter | `CHEMBL18546` (Verified Human Data) | Notes & Class Context |
| :--- | :--- | :--- |
| **FDA / EMA Label** | None | Preclinical catalog compound; never entered clinical trials. |
| **Human Oral / Clinical Dose** | None established | `0` clinical trials for `CHEMBL18546` on ClinicalTrials.gov. |
| **Oral Bioavailability (%F)** | **Not measured** in humans | Class analogs (4-hydroxy-1-methyl-quinoline-3-carboxamides such as laquinimod) show ~80–90% oral `%F`, but `CHEMBL18546` lacks the 4-OH and N-methyl substituents and has no experimental PK data. |
| **Plasma Protein Binding (`fu`)** | **Not measured** in humans | Class analog laquinimod shows >98% binding (`fu < 0.02`); unknown for `CHEMBL18546`. |
| **Peak Plasma `Cmax` (Total & Unbound)** | **Not measured / 0 nM clinically** | No human or animal PK `Cmax` reported in PubMed (`pubmed_pk_safety = []`) or EuropePMC. |
| **Elimination Half-Life (`t1/2`)** | **Not measured** in humans | Class analogs range from ~26–42 h (roquinimex/linomide) to ~80 h (laquinimod). |
| **BBB Penetration** | **Not measured** | Physicochemical profile (MW `264.28` Da, XLogP `2.4`, TPSA `58.2` Å² [PubChem] / `62.22` Å² [ChEMBL], HBD `2`, HBA `2–3`, rotatable bonds `2`, 0 Ro5 violations) is compatible with passive membrane permeability, but brain `Kp,uu` is unverified. |

---

## 3. Potency vs. Unbound Human Cmax & ClinicalTrials.gov Check
- **Experimental Bioactivity (`CHEMBL18546`):**
  - Only 1 primary medicinal chemistry paper in ChEMBL (`CHEMBL1136663`, **PMID: `12643940`**, *Bioorg Med Chem Lett* 2003, linomide anti-angiogenic SAR):
    - **HUVEC proliferation (`CHEMBL613979`):** `IC50 = 22,260.0 nM` (`22.26 µM`, `pChEMBL = 4.65`)
    - **PC-3 cells (`CHEMBL390`):** `IC50 > 100,000.0 nM` (`>100 µM`)
    - **CAM angiogenesis assay:** `ED50 > 100.0 µg/embryo`
  - **15-PGDH Biochemical Potency:** No experimental 15-PGDH `IC50`/`Ki` exists (`pubmed_novelty = []`).
- **Exposure Comparison:** Because `CHEMBL18546` has **no human dosing and no measured total or unbound `Cmax`**, systemic unbound exposure in humans is **0 nM / unestablished**, failing to cover either its weak measured cellular activity (`22.26 µM`) or any prospective 15-PGDH inhibitory threshold.
- **ClinicalTrials.gov Audit:**
  - `CHEMBL18546` / `2-oxo-N-phenyl-1,2-dihydroquinoline-3-carboxamide`: **0 studies**.
  - Target `15-PGDH` / `HPGD`: **10 studies** retrieved (e.g., `NCT01465113` [Vitamin D supplementation / Barrett's esophagus], `NCT01661764` [Fish oil / colon neoplasia], `NCT01127867` [DHA in obese menopausal women], `NCT06778538` [HPGD/SLCO2A1 expression in ccRCC], `NCT07751263` [15-PGDH in osteoarthritis and ankylosing spondylitis]), none evaluating `CHEMBL18546` or an approved small-molecule 15-PGDH inhibitor for aging.

---

## 4. Safety & Translational Notes
- `CHEMBL18546` is an unsubstituted quinoline-3-carboxamide analog derived from the **roquinimex (linomide)** SAR series (PMID `12643940`). Note that first-generation clinical quinoline-3-carboxamides (roquinimex) were halted due to serosal and cardiovascular inflammatory toxicity, whereas `CHEMBL18546` itself lacks in vivo toxicology or human safety data.

---

## 5. Final Verdict
**Verdict: `PK_LOW_EXPOSURE`**

`CHEMBL18546` is an uncharacterized preclinical catalog compound (`max_phase = null`) with **no human oral dosing regimen, unknown `%F`, unknown `fu`, and 0 nM / unmeasured human plasma `Cmax`**. Without experimental 15-PGDH biochemical validation, mouse/human PK (`%F`, `Cmax,u`, `t1/2`), and quinoline-3-carboxamide safety profiling, clinical target coverage in humans is not established.