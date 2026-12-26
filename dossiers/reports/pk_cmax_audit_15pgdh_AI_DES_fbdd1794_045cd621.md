<!-- task_key=pk_cmax_audit:15pgdh_AI_DES_fbdd1794 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Tier 10 PK & Cmax Audit: HI-AZETIDINE-ACID (`15pgdh_AI_DES_fbdd1794`)

## 1. Candidate Identity & Database Verification
- **Candidate ID / Mol ID:** `15pgdh_AI_DES_fbdd1794` / `AI_DES_fbdd1794` (`HI-AZETIDINE-ACID`)
- **Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`)
- **SMILES:** `O=C(c1cc2c(O)cccc2[nH]1)N1CC(Cc2ccc(C(=O)O)cc2)C1`
- **Chemical Name (IUPAC-derived):** 4-((1-(4-hydroxy-1H-indole-2-carbonyl)azetidin-3-yl)methyl)benzoic acid
- **Development Phase:** `AI Design` (Consensus docking score: `-10.111 kcal/mol`; `md_verdict`: `null`)
- **Public Registry Status:**
  - **PubChem:** Not found (`HTTP Error 404: PUGREST.NotFound`; exact SMILES query returned `CID: [0]`). Closest 2D analogs (>=85% similarity, e.g., `CID 10071127`, `CID 11048452`) are unrelated bis-substituted 4-hydroxy-1H-indole-2-carboxamides.
  - **ChEMBL:** `0` molecules returned at >=70% similarity (`total_count: 0`).
  - **PubMed / FDA / EMA:** `0` novelty or PK/safety publications (`pubmed_novelty: []`, `pubmed_pk_safety: []`); no FDA or EMA drug label exists.

---

## 2. Human PK Parameters & Physicochemical Exposure Assessment

| Parameter | HI-AZETIDINE-ACID (Observed Human Data) | Structural / ADME Assessment |
| :--- | :--- | :--- |
| **Human Oral / Clinical Dose** | **N/A** (no human or preclinical dosing) | Uncharacterized de novo AI design |
| **Oral Bioavailability (`%F`)** | **N/A** (unmeasured) | `C20H18N2O4`, MW `350.37 Da`, 3 HBD, 4 rotatable bonds |
| **Protein Binding (`fu`)** | **N/A** (unmeasured) | Benzoic acid moiety typically shows high albumin binding (low `fu`) |
| **Peak Plasma `Cmax` (Total & Unbound)** | **N/A** (unmeasured) | Zero systemic exposure data in humans or animals |
| **Elimination Half-Life (`t1/2`)** | **N/A** (unmeasured) | Uncharacterized clearance (potential glucuronidation of phenolic OH / acyl-glucuronide of COOH) |
| **BBB Penetration** | **N/A** (unmeasured) | **Low predicted passive BBB permeability:** TPSA ~`93.6 Å²` (>90 Å²) + carboxylic acid predominantly ionized (`-COO⁻`) at pH 7.4 |

Because `HI-AZETIDINE-ACID` is an un-synthesized or unpublished AI-designed scaffold, there is no empirically measured oral bioavailability (`%F`), unbound fraction (`fu`), half-life, or human plasma `Cmax`. Physicochemically, the molecule complies with Lipinski MW (`350.37 Da`) and HBD (`3`) thresholds, but the free para-benzoic acid combined with the 4-hydroxyindole amide gives a topological polar surface area near `93.6 Å²` and a negative formal charge at physiological pH—properties generally unfavorable for passive CNS/BBB penetration and associated with high plasma protein binding (low `fu`).

---

## 3. Target Potency Comparison & ClinicalTrials.gov Context
- **Predicted vs. Measured Potency:** `HI-AZETIDINE-ACID` has only an *in silico* consensus docking score (`-10.111 kcal/mol`) and **no experimental `IC50` or `Ki` against 15-PGDH**. Consequently, an unbound `Cmax / IC50` coverage ratio cannot be established (`N/A`).
- **Clinical 15-PGDH Benchmark:** Known small-molecule 15-PGDH inhibitors demonstrate low-nanomolar target potency (`SW033291` reported `Ki,app` ~`0.1 nM`, primarily parenteral preclinical tool; `MF-300` reported `IC50` ~`1.6 nM`).
- **ClinicalTrials.gov Audit:**
  - *Pre-fetched sample exclusions:* `NCT00267267` (Torcetrapib/Atorvastatin vs Ezetimibe/Simvastatin, `TERMINATED`, Phase 3) and `NCT02227784` (Evacetrapib, `TERMINATED`, Phase 3) are unrelated CETP-inhibitor cholesterol trials and provide zero evidence for `HI-AZETIDINE-ACID` or 15-PGDH.
  - *Verified 15-PGDH aging/regenerative trials:*
    - `NCT07613684` (`COMPLETED`, Phase 1): Oral `MF-300` SAD (`75–800 mg`), food-effect (`500 mg`), and MAD (`75–200 mg` QD) in healthy participants.
    - `NCT07921420` (`NOT_YET_RECRUITING`, Phase 2): Oral `MF-300` (`75 mg` and `200 mg` tablets) for **Age-Related Sarcopenia** in elderly adults.
    - `NCT07751263` (`NOT_YET_RECRUITING`): 15-PGDH observational/biomarker study in osteoarthritis and ankylosing spondylitis; `NCT01403103` (`WITHDRAWN`): Vitamin D modulation of 15-PGDH in colorectal cancer.

---

## 4. Verdict: `PK_LOW_EXPOSURE`
`HI-AZETIDINE-ACID` (`15pgdh_AI_DES_fbdd1794`) is assigned **`PK_LOW_EXPOSURE`**. As an AI-designed compound absent from PubChem, ChEMBL, PubMed, FDA/EMA labels, and ClinicalTrials.gov, it has **zero verified human oral dose, `%F`, `fu`, or unbound `Cmax`**, no measured 15-PGDH `IC50`, and structural features (`TPSA ~93.6 Å²`, ionized carboxylate at pH 7.4) predicting restricted passive BBB penetration and unverified systemic free exposure. Experimental synthesis, biochemical `IC50` confirmation, plasma protein binding (`fu`), and rodent PK (`%F`, `Cmax,u`, `Kp,uu`) are required before advancing toward chronic aging/sarcopenia regimens.