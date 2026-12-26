<!-- task_key=red_team_audit:rock2_BROAD_02802 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Red-Team Audit Dossier: `rock2_BROAD_02802` — MK-0557 vs. ROCK2 (`CHEMBL2973`)

**Audit Verdict:** `DOWNGRADE_RISK` *(replaces `prior_verdict`: `UNCERTAIN_NEEDS_DATA`)*
**Audit Tier:** Tier 4 Deep Research Pro | **Primary Target:** ROCK2 (`CHEMBL2973`, UniProt `O75116`)
**Prior Reason Challenged:** The prior assessment understated both a **fatal stereochemical identity mismatch** in the docked ligand and a **non-canonical, hinge-free, unstable MD binding mode**, while overstating the absence of *all* PK data (rodent PK/CSF/P-gp/CL *are* disclosed in ChEMBL) and omitting a **10 mg/day Phase 2a trial (`NCT00482430`)**.

---

## 1. Executive Summary & Prior-Verdict Challenge

MK-0557 (`CHEMBL595573`, CAS `328232-95-7`) is a discontinued Merck/Banyu Phase 3 **NPY5R antagonist** (`Ki = 1.6 nM`, `IC50 = 1.26–1.3 nM`) that demonstrated acceptable 52-week clinical tolerability at **1 mg/day** in obesity trials but zero clinically meaningful weight-loss efficacy (`PMID:17011500`, `PMID:17426325`, `PMID:17712121`). Independent multi-source red-teaming uncovers **three major downgrading liabilities** that supersede `UNCERTAIN_NEEDS_DATA`:

1. **Compound / Diastereomer Identity Mismatch (Critical):** The `BROAD_02802` input SMILES does **not** encode clinical MK-0557. Exact ChEMBL resolution shows the docked SMILES (`O=C1O[C@]2(CC[C@@H](C(=O)Nc3ccn(-c4ccccc4F)n3)CC2)c2cnccc21`) maps to **`CHEMBL4591460`** (`InChIKey: RMYZIRFUCOMQRH-XLOAEROZSA-N`, stereolayer `/t14-,22+`), a **non-clinical diastereomer** with **0 clinical trials, 0 NPY5R data**, and only 3 inactive SARS-CoV-2 screening entries. Clinical *trans*-MK-0557 is **`CHEMBL595573`** (`O=C1O[C@]2(CC[C@H](C(=O)Nc3ccn(-c4ccccc4F)n3)CC2)c2cnccc21`, `InChIKey: RMYZIRFUCOMQRH-CAJLXGCNSA-N`, `/t14-,22-`; `PMID:19720539`). Thus, the pipeline docking score (`-10.076 kcal/mol`) and MD trajectory (`RMSD = 4.014 Å`) do **not** even represent the clinical drug entity.
2. **Non-Canonical Hinge-Free Pose & Unstable MD on a Rigid Scaffold:** Mapping the 10 contact residues against UniProt `O75116` shows **0/10 contacts with the ROCK2 hinge (`GLU170–TYR171–MET172`)**, which anchors canonical Type I/II ROCK2 inhibitors. Combined with severe pose drift (`md_rmsd_mean_A = 4.014 Å`) for a rigid spiro-lactone (`RTB = 3`) and low structural similarity to known ROCK2 actives (`max_tanimoto = 0.2568`), the pose fits a **P-loop/catalytic-mouth decoy**, not a productive ATP-competitive binder.
3. **Massive Selectivity Inversion & Unbound Exposure Gap:** True MK-0557 (`CHEMBL595573`) is **100% uncharacterized across the kinome** (`79` unique ChEMBL targets, `0` kinases), while saturating human brain NPY5R (~90–98% occupancy) at just **1 mg/day** (`PMID:17011500`). Achieving free plasma concentrations (`Cmax,u`) comparable to FDA-approved ROCK2 benchmark **belumosudil** (`Ki = 100–105 nM`, `CHEMBL2005186`) would require unvalidated high doses with >100× supramaximal NPY5R blockade and emerging off-target liabilities (`DRD3 Ki = 3.57 µM`).

**Nuanced corrections to `prior_reason`:** (a) Rodent PK, hepatocyte clearance, brain/CSF penetration, LogD, and LLC-PK1 P-gp efflux *are* publicly disclosed in `CHEMBL1152582` (`PMID:19720539`); only **human** `%F`, `Cmax`, `PPB`, and `t1/2` remain undisclosed. (b) Human dosing was **not** capped at 1 mg/day: `NCT00482430` dosed **10 mg tablet QD × 15 wk** in schizophrenia (n=50), though results were never posted.

---

## 2. Structural Identity, Stereochemistry & ROCK2 Binding-Mode Audit

| Attribute | Task Input (`BROAD_02802` / `CHEMBL4591460`) | Clinical MK-0557 (`CHEMBL595573`) | Audit Impact |
| :--- | :--- | :--- | :--- |
| **Canonical SMILES** | `O=C1O[C@]2(CC[C@@H](C(=O)Nc3ccn(-c4ccccc4F)n3)CC2)c2cnccc21` | `O=C1O[C@]2(CC[C@H](C(=O)Nc3ccn(-c4ccccc4F)n3)CC2)c2cnccc21` | Inverted C1/C4 spirocyclohexane geometry |
| **InChI Stereolayer / Key** | `/t14-,22+` / `RMYZIRFUCOMQRH-XLOAEROZSA-N` | `/t14-,22-` / `RMYZIRFUCOMQRH-CAJLXGCNSA-N` | Distinct diastereomers (*trans* confirmed for `CHEMBL595573` in `PMID:19720539`) |
| **Max Phase / Oral / Warnings** | Unannotated (`None`, 0 trials) | Phase 3 (`3.0`), oral trials, 0 ChEMBL warnings | Pipeline inherits clinical phase incorrectly |
| **Physicochemical (`ChEMBL`)** | MW `406.42`, ALogP `3.60`, PSA `86.11 Å²`, HBD `1`, HBA `6`, RTB `3`, QED `0.67` | Identical 2D descriptors; **LogD₇.₄ = `3.2`** (`CHEMBL1152582`) | Drug-like CNS profile, low flexibility (`RTB = 3`) |
| **ChEMBL Bioactivity** | 3 rows: SARS-CoV-2 3CL-Pro `7.09%` @ 20 µM (`CHEMBL4495564`); antiviral `0.16%` (`CHEMBL4495565`) | 153 rows / 79 targets: hNPY5R `IC50 1.26–1.3 nM`, `Ki 1.6 nM`; DRD3 `Ki 3.57 µM`; **0 kinases** | Zero experimental ROCK2 evidence for either isomer |

**Important SAR nuance:** In structurally related spirocyclic NPY5R analogs (`PMID:22445286`, `CHEMBL2016500`), *cis*/*trans* isomers `7a` and `8a` were equipotent on **NPY5R** (`Ki ≤ 1 nM`). That does *not* imply equivalence in the rigid ATP cleft of ROCK2, where 3D vector projection across the 1,4-spirocyclohexane dictates hinge vs. P-loop geometry.

### ROCK2 (`O75116`) Contact-Residue Forensics
| ROCK2 Structural Motif (`O75116`) | Canonical Sequence | Docked Contacts (`BROAD_02802`) | Count | Evaluation |
| :--- | :--- | :--- | :---: | :--- |
| **P-loop (Gly-rich loop)** | `V95-K96-V97-I98-G99-R100-G101-A102-F103` | `ILE98_A, GLY99_A, ARG100_A, GLY101_A, ALA102_A, PHE103_A` | **6 / 10** | Dominant outer-rim interaction; flexible loop |
| **Catalytic Lysine (β3)** | `Y118-A119-M120-K121` | `LYS121_A` | 1 / 10 | Non-specific polar/cation contact |
| **Hinge Region (mandatory anchor)** | `V168-M169-E170-Y171-M172-P173` | **NONE** | **0 / 10** | **Critical miss** — lacks `MET172`/`GLU170` H-bonds |
| **Catalytic Loop (HRD-adjacent)** | `D218-N219-M220-L221` | `ASP218_A, LEU221_A` | 2 / 10 | Peripheral lower-pocket contacts |
| **DFG Motif** | `L230-A231-D232-F233-G234` | `ASP232_A` | 1 / 10 | Partial contact; no DFG-out back-pocket reach |

*Interpretation:* A neutral spiro-lactone + arylpyrazole amide lacking a canonical hinge donor–acceptor motif, making 0/10 hinge contacts and drifting **`4.014 Å` mean RMSD** (despite only 3 rotatable bonds), with `md_interaction_kcal = -32.34 kcal/mol` and `max_tanimoto = 0.2568`, strongly indicates a **non-productive docking pose**.

---

## 3. Pharmacokinetics, Free-Concentration Math & ROCK2 Benchmark Comparison

### Disclosed Preclinical & Clinical Exposure (`CHEMBL595573`)
| Parameter | Verified Value | Source |
| :--- | :--- | :--- |
| **Human NPY5R `IC50` / `Ki`** | `1.3 nM` / `1.259 nM` / `1.6 nM` (`pChEMBL 8.80–8.90`) | `CHEMBL1152582`, `CHEMBL1287671`, `CHEMBL2016500` |
| **Rat NPY5R `IC50`** | `2.1 nM` (`pChEMBL 8.68`) | `CHEMBL1152582` (`PMID:19720539`) |
| **Rat Hepatocyte `CL`** | `9.0 mL·min⁻¹·kg⁻¹` (low metabolic clearance) | `CHEMBL1152582` |
| **Rat `10 mg/kg PO` (2 h)** | Plasma **`1.59 µM`** (`646.2 ng/mL`); Brain **`2.15 nmol/g`** (`Kp = 1.35`); CSF **`0.152 µM`** (`61.8 ng/mL`) | `CHEMBL1152582` |
| **Rat CSF / Plasma Ratio (2 h)** | **`0.096` (`9.6%`)** — empirical free-fraction surrogate (low efflux) | Calculated from `CHEMBL1152582` |
| **LLC-PK1 P-gp Efflux Ratio (3 h)** | Human MDR1: **`1.05`**; Mouse MDR1a: **`1.74`** (no active efflux) | `CHEMBL1152582` |
| **Mouse Ex Vivo Brain Occupancy** | Active at total plasma **`10–20 ng/mL` (`24.6–49.2 nM`)** | `CHEMBL1152582` |
| **Rat Unbound Brain / hNPY5R `Ki`** | **`20.0×`** at `5 mg/kg BID` (≈ `32 nM` unbound brain) | `CHEMBL2016500` (`PMID:22445286`) |
| **Human Brain PET (`[11C]MK-0233`)** | ~`90–98%` central NPY5R occupancy at **`1 mg/day` PO** | `PMID:17011500` / secondary reports |
| **Human `%F`, `Cmax`, `PPB`, `t1/2`** | **Not publicly disclosed** | Verified literature gap |

### Free-Concentration (`Cmax,u`) Sensitivity Analysis vs. Targets
Because LLC-PK1 efflux is negligible (`1.05`), rat `CSF/plasma = 0.096` bounds plausible `fu,p` at roughly **`0.01–0.10`**. Anchoring on human 1 mg/day ≥90% CNS occupancy (`Cmax,u ≈ 1–5 nM`) and linear scaling to the Phase 2a `10 mg QD` regimen:

| Regimen Scenario | Assumed `Cmax,tot` | Assumed `fu,p` | Est. `Cmax,u` | `Cmax,u / NPY5R` (`1.6 nM`) | `Cmax,u / ROCK2` (`100 nM`*) | `Cmax,u / ROCK2` (`1 µM`†) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **MK-0557 `1 mg QD` (low)** | `10 nM` (`4.1 ng/mL`) | `0.05` | `0.5 nM` | `0.3×` | **`0.005×`** | `0.0005×` |
| **MK-0557 `1 mg QD` (mid/high)** | `50 nM` (`20.3 ng/mL`) | `0.05–0.10` | `2.5–5.0 nM` | `1.6–3.1×` | **`0.025–0.050×`** | `0.0025–0.005×` |
| **MK-0557 `10 mg QD` (`NCT00482430`)** | `250 nM` (`102 ng/mL`) | `0.05–0.10` | `12.5–25.0 nM` | `7.8–15.6×` | **`0.125–0.250×`** | `0.013–0.025×` |
| **MK-0557 `10 mg QD` (optimistic)** | `500 nM` (`203 ng/mL`) | `0.10` | `50.0 nM` | `31.2×` | **`0.500×`** | `0.050×` |
| **Belumosudil `200 mg QD` (FDA, fed)** | `5,282 nM` (`2,390 ng/mL`) | `0.001` (HSA) / `0.014` (AAG) | `5.3–73.9 nM` | N/A | **`0.05–0.74×`** (`Ki 100–105 nM`) | N/A |

*\*Hypothetical optimistic ROCK2 potency equal to FDA-approved belumosudil (`CHEMBL2005186`, `IC50/Ki = 100–105 nM`). †More realistic potency for a weak hinge-free repurposing hit (`IC50 = 1 µM`).*
- Other ROCK2 clinical benchmarks confirm sub-100 nM to low-nM potency is standard: **netarsudil** (`CHEMBL4594250`, topical, `IC50 = 11.2 nM`, `Ki = 1.0–4.2 nM`), **ripasudil** (`CHEMBL3426621`, `IC50 = 3.8–197 nM`, `ROCK1 = 51 nM`), **fasudil** (`CHEMBL541388`, `IC50 = 508.8 nM`).
- **Takeaway:** Even if MK-0557 miraculously matched belumosudil (`100 nM`), `1 mg/day` misses target by **20–200×**; reaching `Cmax,u ≈ 50–100 nM` would force **10–40 mg/day+** chronic exposure (>30–60× NPY5R saturation) where clinical safety is completely unposted.

---

## 4. Safety, Off-Target Selectivity, Novelty & FTO

### Clinical Trial Inventory (ClinicalTrials.gov v2 — All `hasResults = False`)
| NCT ID | Protocol | Phase / N | Indication & Regimen | Status / Dates | Key Published Outcome |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`NCT00092859`** | `0557-011` | Ph3 / `1,500` | Obesity (1-yr efficacy / 2-yr safety) | Completed (`2003–2005`) | Unposted on CT.gov; cf. 52-wk `n=1,661` (`PMID:17011500`): ~1.1–1.6 kg diff vs. placebo |
| **`NCT00092872`** | `0557-012` | Ph3 / `359` | Obesity post-VLCD regain (`1 mg/d × 52 wk`) | Completed (`2003–2005`) | `+1.5` vs `+3.1 kg` (`p=0.014`); no BP/lipid/insulin/QoL diff (`PMID:17426325`) |
| **`NCT00533481`** | `0557-015` | Ph2 / `497` | Obesity + sibutramine or orlistat (`1 mg/d × 24 wk`) | Completed (`2004`) | Null combo delta (`-0.1 kg`, `p=0.89`; `-0.9 kg`, `p=0.25`); no SAEs (`PMID:17712121`) |
| **`NCT00533598`** | `0557-006` | Ph2 / N/A | Obesity dose-ranging | Completed (`2002–2003`) | Unposted (reflected in `PMID:17011500` 12-wk POC) |
| **`NCT00482430`** | `0557-027` | Ph2a / `50` | Schizophrenia cognition (**`10 mg QD × 15 wk` crossover**) | Completed (`2007–2008`) | **Unposted, unpublished** — key missing high-dose safety record |

### Off-Target & Geroprotection Screening Forensics
- **PDSP CNS Panel (`CHEMBL5442175` / `CHEMBL5442219`, 10 µM):** Clean across adrenergic, muscarinic, histamine, serotonin, opioid, sigma, and monoamine transporter panels (`-38.6%` to `+22.2%` inhibition), **except `DRD3` (`CHEMBL234`): `73.22%` inhibition, `Ki = 3,566.15 nM` (`pChEMBL 5.45`)**.
- **PRESTO-Tango GPCR Panel (`CHEMBL5209801`):** **`C5AR1` (`CHEMBL2373`) `49.53%` inhibition**; all other tested receptors `<15%`.
- **Autophagy / ER-phagy Check (`CHEMBL5724700`, U2OS, `PMID:37558952`):** *Warning against false positive!* Values jump identically at **60 h** across a 20× dose span (**`114.17%`** @ `0.5 µM`, **`114.41%`** @ `2.0 µM`, **`114.45%`** @ `10.0 µM`) while 12–36 h remain flat (`-2.65%` to `+3.98%`). This is a **dose-independent 60 h assay artifact**, not genuine ER-phagy induction (general autophagy `CHEMBL5724701`: `-12.6%` to `+13.3%`). DNA glycosylase panel (`CHEMBL5665443`): negative.
- **Hidden Chronic Safety Gaps:** Zero public quantitative **hERG/QT** `IC50`, **CYP3A4/2D6 DDI**, or high-dose **DILI/hepatotoxicity** readouts. Note: gut-microbiota metabolism is an emerging liability across GPCR drugs (`PMID:40181149`, 2025), and the neutral spiro-lactone carries theoretical esterase/lactonase cleavage liability (untested publicly for MK-0557).
- **BBB & Delivery:** Excellent passive CNS penetration (rat `Kp = 1.35`, `ER = 1.05`, `PSA = 86.1 Å²`). No formulation workaround is needed for absorption—the barrier is **potency & selectivity**, not permeability.
- **Novelty & Patent/FTO:** Zero PubMed/EuropePMC publications linking MK-0557 to ROCK2 or aging hallmarks (NPY signaling appears in oncology/metastasis reviews, e.g. `PMID:39760953`, `PMID:40595538`, unrelated to ROCK2). Primary composition-of-matter patents **`WO2001014376`** / **`US6,335,345`** (Banyu/Merck, filed Aug 11, 2000; granted Jan 1, 2002) are **expired** (20-yr term lapsed ~2020), giving clear basic FTO.

---

## 5. Risk Matrix

| Dimension | Finding | Severity | Evidence |
| :--- | :--- | :---: | :--- |
| **Chemical / Stereo Identity** | Docked `BROAD_02802` is non-clinical diastereomer `CHEMBL4591460` (`/t14-,22+`), NOT clinical *trans*-MK-0557 `CHEMBL595573` (`/t14-,22-`) | **CRITICAL** | ChEMBL API; `PMID:19720539` |
| **ROCK2 Binding Pose / MD** | `0/10` hinge contacts (`GLU170–MET172` absent); `RMSD = 4.014 Å` (`MARGINAL_BINDER`) on rigid core (`RTB = 3`); `max_tanimoto = 0.2568` | **HIGH** | Task JSON; UniProt `O75116` |
| **Target Potency / Novelty** | Zero ROCK2, ROCK1, or kinome bioactivity across 79 tested ChEMBL targets or literature | **HIGH** | ChEMBL API; EuropePMC |
| **Primary-Target Selectivity** | Extreme `NPY5R` dominance (`Ki = 1.6 nM`, >90% brain occupancy at 1 mg/d); severe `Cmax,u` gap vs. ROCK2 (`0.005–0.5×`) | **HIGH** | `CHEMBL2016500`; `PMID:17011500` |
| **Human PK / Safety Disclosure** | Human `%F`, `Cmax`, `PPB`, `t1/2`, hERG, CYP, and `NCT00092859`/`NCT00482430` (10 mg/d) results unposted | **MEDIUM** | ClinicalTrials.gov v2; ChEMBL |
| **Off-Target Liability** | `DRD3 Ki = 3.57 µM`; `C5AR1` 49.5% inhib; 60 h ER-phagy `114%` is flat artifact; 1 mg/d × 52 wk clinical AE clean | **MEDIUM** | `CHEMBL5442175`; `CHEMBL5724700` |
| **BBB / Formulation** | Strong passive BBB penetration (`Kp 1.35`, `CSF/plasma 0.096`, `ER 1.05`); formulation is not the bottleneck | **LOW** | `CHEMBL1152582` |
| **Patent / FTO** | Core Banyu/Merck patent `US6,335,345` (`WO2001014376`, filed 2000) is expired | **LOW** | USPTO / Google Patents |

---

## 6. Final Verdict & Minimal Gating Rescue Path

**Verdict: `DOWNGRADE_RISK`.** Deprioritize `rock2_BROAD_02802` immediately. Do not advance into cellular aging/fibrosis models or in vivo testing based on the current computational hit. Only reopen if **all three** low-cost gating checks pass:
1. **In silico fix:** Re-dock true clinical *trans*-MK-0557 (`CHEMBL595573`) alongside `CHEMBL4591460` using hinge-constrained ROCK2 crystal structures and confirm stable `<2.0 Å` RMSD engagement of `MET172`.
2. **Wet-lab counter-screen:** Measure biochemical **ROCK2 / ROCK1 `IC50`** (`1 nM–10 µM`, ATP = `Km` and `1 mM`) on **both** diastereomers in parallel with **NPY5R** counter-binding; require **`ROCK2 IC50 ≤ 100 nM`** (belumosudil parity) to justify further investment.
3. **Safety gate (only if active):** Quantify human `fu,p`, hERG `IC50`, CYP3A4/2D6 inhibition, and confirm acceptable margin over `NPY5R`, `DRD3`, and `C5AR1`.