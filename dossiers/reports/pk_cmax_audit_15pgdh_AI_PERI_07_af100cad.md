<!-- task_key=pk_cmax_audit:15pgdh_AI_PERI_07 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Clinical Pharmacokinetics Audit: `15pgdh_AI_PERI_07`

## 1. Executive Summary & Verdict
- **Candidate:** `AI_PERI_07` (`15pgdh_AI_PERI_07`, *alkyne-free amide + para-CONH2*)
- **Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH` / `HPGD`, `CHEMBL1293255`)
- **SMILES:** `NC(=O)c1ccc(CC2CCN(C(=O)c3ccc4[nH]nnc4c3)CC2)cc1`
- **Development Stage:** `AI De Novo` (in silico `consensus_kcal = -10.641`, `md_verdict = STABLE_BINDER`)
- **Verdict:** **`PK_LOW_EXPOSURE`**

`AI_PERI_07` is a novel `AI De Novo` chemical entity absent from PubChem (`HTTP 404: PUGREST.NotFound`) and ChEMBL exact-structure records, with **zero** human or preclinical pharmacokinetic (PK) measurements. Because human oral dosing, oral bioavailability (`%F`), plasma protein binding (`fu`), and peak plasma concentrations (`Cmax` total and unbound) are completely unestablished—and because its polar surface area predicts restricted blood-brain barrier (BBB) permeability—it cannot be classified as `PK_REACHABLE_CHRONIC` and is assigned **`PK_LOW_EXPOSURE`** pending experimental ADME/PK profiling.

---

## 2. Human PK Parameters & Label Availability (`AI_PERI_07`)
| Parameter | `AI_PERI_07` (Observed) | Benchmark: **MF-300** (Clinical 15-PGDH Inhibitor) |
| :--- | :--- | :--- |
| **Regulatory Status / Labels** | None (`AI De Novo`) | Phase 1 Completed (`NCT07613684`), Phase 2 Planned (`NCT07921420`) |
| **Typical Oral Regimen** | N/A (not dosed in humans) | Oral 75–800 mg SAD; 75–200 mg QD MAD (`NCT07613684`); 75 / 200 mg oral tablet (`NCT07921420`) |
| **Oral Bioavailability (`%F`)** | Unknown (unmeasured) | Not publicly disclosed in numeric `%` |
| **Plasma Protein Binding (`fu`)** | Unknown (unmeasured) | Not publicly disclosed |
| **Peak Plasma `Cmax` (Total)** | N/A (unmeasured) | Dose-related (>dose-proportional) across 75–800 mg; numeric value not itemized in public abstracts |
| **Peak Plasma `Cmax` (Unbound)** | N/A (unmeasured) | Not publicly disclosed |
| **Absorption (`Tmax`) & Half-Life (`t1/2`)** | Unknown | `Tmax` 1.17–2.58 h; `t1/2` 12.2–15.9 h (supports QD dosing) |
| **BBB Penetration** | Predicted low / peripherally restricted | Peripheral target (sarcopenia); CNS PK not disclosed |

*Note on pre-fetched evidence:* Pre-fetched `pubmed_novelty` returned 0 hits, and `pubmed_pk_safety` returned a single unrelated BRAF-inhibitor paper (`PMID: 26080731`).

---

## 3. Structure-Based ADME, Exposure & BBB Assessment
Inspection of `NC(=O)c1ccc(CC2CCN(C(=O)c3ccc4[nH]nnc4c3)CC2)cc1` yields the molecular formula **`C20H21N5O2`** (MW ≈ **363.42 Da**), combining a `1H-1,2,3-benzotriazole-5-carbonyl` piperidine amide with a `4-carbamoylbenzyl` (`para-CONH2`) moiety. ChEMBL similarity searching identifies synthetic benzotriazole-amide-piperidine analogs (`CHEMBL4895916` at 59.6% Tanimoto, `CHEMBL4906821` at 58.1%, `CHEMBL4558800` at 55.8%), confirming synthetic tractability.

- **Oral Absorption Risks:** Molecular weight (363.4 Da) satisfies Lipinski criteria, and removing the alkyne avoids reactive metabolite/CYP time-dependent inactivation alerts. However, the combination of a primary benzamide (`-CONH2`) and an acidic/tautomeric benzotriazole `NH` creates an elevated topological polar surface area (**TPSA ≈ 105 Å²**) and **2–3 H-bond donor groups** (3 donor NH protons), which often increases gut-wall efflux (P-gp/BCRP) and limits passive intestinal permeability (`%F`).
- **BBB Penetration:** With TPSA > 90 Å² and multiple H-bond donors, **CNS/BBB penetration is predicted to be low** (`Kp,uu << 0.1`), consistent with the compound's `PERI` (peripherally restricted) design goal. This is favorable for peripheral musculoskeletal/tissue-regeneration indications (avoiding central PGE2 perturbation) but unsuitable if CNS 15-PGDH inhibition (e.g., Parkinson's neuroprotection reported in `PMID: 42398271`) is intended.

---

## 4. Target Potency Comparison & ClinicalTrials.gov Landscape
- **Potency vs. Unbound `Cmax`:** `AI_PERI_07` has only an in silico docking/MD score (`consensus_kcal = -10.641`, `STABLE_BINDER`) and no experimental `IC50` or `Ki`. By contrast, the clinical benchmark **MF-300** (Epirium Bio) inhibits human 15-PGDH at **`IC50 = 0.8 nM`** (literature range `0.8–1.6 nM`), and the tool probe **SW033291** exhibits `Ki ≈ 0.1 nM`. To achieve `PK_REACHABLE_CHRONIC`, `AI_PERI_07` would need to confirm low-nanomolar/sub-nanomolar biochemical `IC50` *and* achieve unbound human `Cmax` ≥ `IC50` at a tolerated oral dose.
- **Aging & Age-Related Clinical Trials (ClinicalTrials.gov):**
  - **`NCT07921420`** (*NOT_YET_RECRUITING*, Phase 2, Epirium Bio): *MF-300 for Treatment of Age-Related Sarcopenia* (75 mg and 200 mg oral tablets vs. placebo; primary endpoint: 5-times chair stand test).
  - **`NCT07613684`** (*COMPLETED*, Phase 1, Epirium Bio): *Single and Multiple Ascending Dosing Administration of MF-300 in Healthy Participants* (non-elderly 18–65 y and elderly >65–75 y cohorts; PK endpoints `Cmax`, `Tmax`, `t1/2`, `AUC0-∞`, `Ctrough`).
  - **`NCT07751263`** (*NOT_YET_RECRUITING*, Observational): *15-Hydroxyprostaglandin Dehydrogenase in Osteoarthritis and Ankylosing Spondylitis*.
- **Supporting Aging Literature:** Inhibition of the 15-PGDH "gerozyme" restores aged skeletal muscle mass and strength (`PMID: 33303683`, *Science* 2021; `PMID: 43017731`, 2026; `PMID: 42706321`, 2026).

---

## 5. Conclusion & Next Experimental Gates
While the 15-PGDH mechanism has advancing clinical validation in age-related sarcopenia (`NCT07613684`, `NCT07921420`), `AI_PERI_07` currently has **no measured human PK, `%F`, `fu`, `Cmax`, or enzymatic `IC50`**. Verdict: **`PK_LOW_EXPOSURE`** (unestablished exposure; predicted low BBB penetration). Required gating experiments before re-evaluation: (1) recombinant human 15-PGDH `IC50`, (2) Caco-2/MDCK permeability & P-gp efflux ratio, (3) mouse/human hepatocyte `CLint` and plasma `fu`, and (4) rodent oral PK (`%F`, `t1/2`, unbound `Cmax` vs. `IC50`).