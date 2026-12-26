<!-- task_key=pk_cmax_audit:15pgdh_AI_DES_5e025525 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Clinical PK & Cmax Audit: `PIP-AMIDE-ACID` (`15pgdh_AI_DES_5e025525`)

## 1. Candidate Identity & Database Verification
- **Candidate / Mol ID:** `15pgdh_AI_DES_5e025525` (`AI_DES_5e025525`, `PIP-AMIDE-ACID`)
- **Development Phase:** `AI Design` (de novo computational hit)
- **Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`)
- **Canonical SMILES:** `N#Cc1cccc(C2CCCN(C(=O)Cc3ccc(C(=O)O)cc3)C2)c1`
- **Calculated Composition / Topological Descriptors:** Formula `C21H20N2O3`, MW `348.40 g/mol`, TPSA `81.40 Å²`, 1 HBD (`-COOH`), 4 HBA, 4 rotatable bonds.
- **Public Chemical & Literature Footprint:**
  - **PubChem:** Not indexed (`HTTP Error 404: PUGREST.NotFound`; PUG-REST SMILES lookup returned `CID: 0`). A 2D similarity search (threshold 85%) yielded only generic carboxylic-acid/amide scaffolds (`CID 10550213`, `649340`, `10761890`, `131955102`, `10251725`) lacking the meta-benzonitrile-piperidine motif.
  - **ChEMBL:** `0` exact matches and `0` structural analogs at ≥70% similarity.
  - **PubMed:** `0` novelty hits and `0` PK/safety publications.
  - **FDA/EMA Labels:** None (unregistered preclinical/in-silico entity).

## 2. Human PK Parameter Audit
| PK Parameter | Verified Human Value | Evidence / Structural Assessment |
| :--- | :--- | :--- |
| **Human Oral Dose / Regimen** | **N/A** (no clinical or OTC dosing) | Novel AI-designed molecule; never dosed in humans. |
| **Oral Bioavailability (`%F`)** | **N/A** (unmeasured) | Neutral/acidic MW `348.40 Da` and TPSA `81.40 Å²` fall within oral Rule-of-5 space, but intestinal permeability (`Papp`) and first-pass clearance are unknown. |
| **Plasma Protein Binding (`fu`)** | **N/A** (unmeasured) | Para-substituted benzoic acid moiety is ionized (`-COO⁻`) at pH 7.4; aromatic carboxylic acids typically exhibit high albumin binding (`fu` often `<0.05–0.10`). |
| **Peak Plasma `Cmax` (Total & Unbound)** | **N/A** (0 verified human exposure) | No Phase 1 SAD/MAD or preclinical PK concentrations exist. |
| **Half-Life (`t1/2`)** | **N/A** (unmeasured) | Potential metabolic liabilities include benzoic acid acyl-glucuronidation and piperidine/benzylic oxidation. |
| **BBB Penetration** | **N/A** (predicted low passive CNS entry) | Anionic carboxylate at physiological pH 7.4 plus TPSA `81.40 Å²` strongly restricts passive blood–brain barrier permeation (`Kp,uu` expected low; acceptable only if peripheral 15-PGDH inhibition such as muscle/tissue regeneration is intended). |

## 3. Potency vs. Unbound Human `Cmax` Comparison
- **Computational Docking / MD:** Consensus score `-10.959 kcal/mol` (`md_verdict: STABLE_BINDER`).
- **Biochemical Potency (`IC50` / `Ki`):** Unmeasured (no ChEMBL bioassay or published enzymatic data).
- **Exposure Margin (`Cmax,u / IC50`):** Cannot be computed (`0` verified human `Cmax,u` and `0` measured `IC50`). Consequently, target coverage in vivo cannot be demonstrated at this stage.

## 4. ClinicalTrials.gov Audit (Candidate vs. Target Benchmark)
- **False-Positive Pre-Fetched Hits:** All 5 trials in the pre-fetched sample (`NCT03860844`, `NCT00402727`, `NCT00488189`, `NCT02466438`, `NCT06972537`) matched the `"PIP"` substring in `PIP-AMIDE-ACID` and actually evaluate **piperacillin-tazobactam** (or isatuximab). None involve `PIP-AMIDE-ACID` or `15-PGDH`.
- **15-PGDH Target-Class Aging Trials (Benchmark Only):** Clinical validation of oral small-molecule 15-PGDH inhibition for aging is underway with Epirium Bio's **MF-300** (structurally distinct from `PIP-AMIDE-ACID`):
  - **`NCT07613684`** (*Completed*, Phase 1, `N=100` healthy volunteers): Oral MF-300 SAD (`75–800 mg`) and MAD (`75–200 mg`). Publicly summarized PK reports rapid absorption (`Tmax` `1.17–2.58 h`), half-life `12.2–15.9 h` supporting once-daily dosing, dose-dependent exposure, and urinary PGE-MUM target engagement (exact human total/unbound `Cmax` nM/µM and `%F` remain undisclosed).
  - **`NCT07921420`** (*Not yet recruiting*, Phase 2, est. `N=225`): Oral MF-300 (`75 mg` and `200 mg` tablets) for **Age-Related Sarcopenia**.
  - **`NCT07751263`** (*Not yet recruiting*, observational): 15-PGDH biomarker study in osteoarthritis and ankylosing spondylitis.

## 5. Verdict & Recommended Next Steps
- **Verdict:** **`PK_LOW_EXPOSURE`** — `PIP-AMIDE-ACID` is an untested AI-designed scaffold with zero PubChem, ChEMBL, PubMed, or human clinical PK records (`%F`, `fu`, and unbound `Cmax` are all unestablished), and its anionic carboxylate + TPSA `81.40 Å²` predict low passive BBB exposure if CNS activity were required.
- **Preclinical Gating Path:** Measure biochemical `15-PGDH` `IC50` and cellular PGE2 rescue → screen Caco-2/PAMPA permeability, human plasma `fu`, and hepatocyte/UGT stability → run single-dose mouse oral/IV PK (`%F`, `Cmax,u`, muscle-to-plasma and brain-to-plasma ratios) before any aging efficacy claims.