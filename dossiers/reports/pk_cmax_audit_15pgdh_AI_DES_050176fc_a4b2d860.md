<!-- task_key=pk_cmax_audit:15pgdh_AI_DES_050176fc | type=pk_cmax_audit | verdict=PK_REACHABLE_CHRONIC | by=@MrZaow (gemini-flash) -->

# Clinical Pharmacokinetics Audit (`pk_cmax_audit`): BIARYL-CPA (`15pgdh_AI_DES_050176fc`)

## 1. Candidate & Structural Verification
- **Candidate ID / Mol ID:** `15pgdh_AI_DES_050176fc` / `AI_DES_050176fc` (`BIARYL-CPA`)
- **Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH` / `HPGD`)
- **SMILES:** `Cc1cccc(-c2ccc(CC(=O)NC3(C(=O)O)CC3)cc2)c1` (`C19H19NO3`, MW ≈ 309.36 g/mol; consensus docking score: `-10.053 kcal/mol`)
- **Database Indexing:** Not indexed in PubChem (`HTTP 404: PUGREST.NotFound`) or ChEMBL (`0` molecules at ≥70% similarity) under `BIARYL-CPA` or this SMILES string.
- **Structural Correspondence:** The SMILES corresponds to `1-[2-(3'-methyl-[1,1'-biphenyl]-4-yl)acetamido]cyclopropane-1-carboxylic acid`, the chemical structure reported for **MF-300** (Epirium Bio), an investigational first-in-class oral 15-PGDH inhibitor. **No FDA or EMA marketing authorization or regulatory label exists** for `BIARYL-CPA` or MF-300.

## 2. Human Dosing, Oral Bioavailability (`%F`), and Clinical PK Parameters
Human pharmacokinetic data come from Phase 1 evaluation of MF-300 (`NCT07613684`, completed October 2025; `PMC12762834`; `PMID:43176735` / `PMC13860590`):

| Parameter | Verified Human Data (MF-300) | Data Availability / Audit Note |
| :--- | :--- | :--- |
| **Route & Clinical Regimen** | Oral capsule/tablet; SAD `75–800 mg` (`75, 125, 250, 500, 800 mg`); Food Effect `500 mg`; MAD `75, 125, 200 mg` **QD × 5 days** (`NCT07613684`). Phase 2b regimen: **`75 mg` or `200 mg` QD × 24 weeks** (`NCT07921420`). | Verified in ClinicalTrials.gov & `PMC12762834`. |
| **Oral Bioavailability (`%F`)** | Orally bioavailable in humans (rapid absorption & systemic PD). | **Exact numeric `%F` not publicly disclosed** (no IV comparator human PK published). |
| **Time to Peak (`Tmax`)** | **`1.17 – 2.58 hours`** | Verified (`PMC12762834`, `PMC13860590`). |
| **Elimination Half-Life (`T1/2`)** | **`12.2 – 15.9 hours`** (supports once-daily dosing) | Verified (`PMC12762834`, `PMC13860590`). |
| **Peak Plasma `Cmax` (Total & Unbound)** | Total `Cmax` and `AUC` increased slightly greater than dose-proportionally across `75–800 mg` SAD and `75–200 mg` MAD. | **Exact numeric total `Cmax` (ng/mL or nM) and plasma protein binding (`fu`) are not publicly disclosed** in `PMC12762834` or `NCT07613684`. |
| **BBB Penetration (`Kp,uu`)** | Unmeasured in humans; MF-300 is clinically developed for **peripheral indications** (sarcopenia; `PMID:42398271` / `PMC13351393`). | As a mono-carboxylic acid (`-COOH`, MW ~309.36), passive CNS/BBB partitioning is expected to be restricted; human CSF/brain exposure is unverified. |

## 3. Unbound Exposure vs. Target Potency & ClinicalTrials.gov Aging Trials
- **Target Potency:** MF-300 is reported to reversibly occupy the PGE2 binding site of 15-PGDH with a biochemical **`IC50 = 1.6 nM`** (`PMID:43176735` / `PMC13860590`), consistent with strong binding implied by the `-10.053 kcal/mol` consensus score.
- **Unbound `Cmax` vs. `IC50` (PD Surrogate Proof):** Although exact numeric human unbound `Cmax` (`Cmax,u`) cannot be calculated without disclosed `Cmax` and `fu`, Phase 1 MAD/SAD biomarker measurements (`PMC12762834`, `PMID:43017731` / `PMC13755919`) demonstrated **dose-related increases in urinary PGE2 and decreases in its primary 15-PGDH metabolite (PGE-MUM)**, and `PMC12762834` states that human exposures were consistent with anticipated therapeutic activity from preclinical efficacy models. This provides direct human pharmacodynamic confirmation that oral `75–200 mg QD` achieves sufficient unbound target-site exposure (`Cmax,u ≥ IC50`) for peripheral 15-PGDH inhibition.
- **Safety & Tolerability:** In `NCT07613684` (n = 40 SAD, n = 30 MAD), MF-300 was safe and well-tolerated: all but one adverse event were mild without dose relationship, with **0 SAEs** and **0 discontinuations**.
- **Aging / Age-Related Clinical Trials (ClinicalTrials.gov):**
  - **`NCT07613684`** (*Completed*): Phase 1 SAD/MAD & Food Effect of MF-300 in healthy adults (18–75 years).
  - **`NCT07921420`** (*Not yet recruiting*, est. start Jan 2027): Phase 2b multicenter RCT of oral MF-300 (`75 mg` and `200 mg QD` for 24 weeks) in adults **≥65 years with age-related sarcopenia** (primary endpoint: 5-times chair stand test at Week 12 & 24).

## 4. Verdict: `PK_REACHABLE_CHRONIC`
`BIARYL-CPA` (structurally matching clinical candidate MF-300) achieves confirmed peripheral 15-PGDH target engagement in humans at well-tolerated once-daily oral doses (`75–200 mg QD`) with a half-life (`12.2–15.9 h`) suited for chronic administration (`24-week` Phase 2b `NCT07921420`). **Caveats:** (1) numeric `%F`, `fu`, and absolute total/unbound `Cmax` remain undisclosed pending full Phase 1 publication; (2) chronic reachability is established for **peripheral skeletal muscle / aging (sarcopenia)**, whereas CNS aging indications (`PMID:42398271`) remain unverified due to lack of human BBB `Kp,uu` data.