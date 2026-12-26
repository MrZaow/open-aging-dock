<!-- task_key=red_team_audit:maob_CHEMBL2105926 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Red-Team Audit Dossier: BELAPERIDONE (LU-111995, `CHEMBL2105926`) → MAO-B (`CHEMBL2039`)

**Task:** `red_team_audit:maob_CHEMBL2105926` | **Prior Verdict:** `UNCERTAIN_NEEDS_DATA` | **Audited Verdict:** **`DOWNGRADE_RISK`**  
**Target:** Human Monoamine Oxidase B (`UniProt:P27338`, `AOFB_HUMAN`, 520 aa, `CHEMBL2039`) | **Modality:** Discontinued Phase II oral small molecule (quinazoline-2,4-dione; CAS free base `156862-51-0`, fumarate 1:1 `345226-68-8`, FDA UNII `S0QAR4Z7QJ`) | **InChIKey:** `XLJWJFKYRFPJSD-LZQZEXGQSA-N`

---

## 1. Executive Critique of `prior_verdict` & `prior_reason`

We **overturn `UNCERTAIN_NEEDS_DATA` → `DOWNGRADE_RISK`** for direct repurposing in aging/MAO-B indications. The prior review correctly flagged zero MAO-B `IC50` data and potent `5-HT2A`/`D4` pharmacology, but **missed four decisive translational facts**:

1. **Undisclosed PK was overstated (`fu` and preclinical `%F` exist):** Steiner et al. (*Drugs of the Future* 1998, 23(2):191–204) report **~70% absolute oral `%F`** in rat/dog and **~98.6% human plasma protein binding (`fu ≈ 0.014`)**, plus full human metabolite mapping (no CYP3A4 induction). Applying `fu = 0.014` imposes a **71.4× total-to-unbound penalty**, collapsing target-engagement selectivity margins even before human `Cmax` is disclosed.
2. **Pre-fetched PubMed safety signal is synthetic noise:** `PMID:38676653` (*J Am Chem Soc* 2024) is a Pd-catalyzed cyclobutene methodology paper, not PK/safety evidence; similarly `PMID:34211118` (*Nat Chem* 2021) and `PMID:26886789` (*Nature* 2016) cite belaperidone only as a synthetic target motif.
3. **Cardiac proarrhythmic risk is worse than "QT 5–8%":** `PMID:10381770` (Sosunov et al. 1999) documents **+26% Purkinje fiber APD prolongation at `1 μM`**, **reverse use-dependence**, and **early afterdepolarizations (EADs) in 50% of canine M-cell preparations at `3 μM` (CL `2000 ms`)**—a Class III/hERG liability at bradycardic rates relevant to elderly patients. Crucially, its closest structural analog **ketanserin (`CHEMBL51`)** is an open-channel **hERG blocker (`IC50 = 0.11 μM`, `PMID:18574455`)** linked to clinical **Torsades de Pointes (`PMID:2432486`, `PMID:3050936`, `PMID:2648788`)**.
4. **Full off-target GPCR matrix + class failure explain discontinuation:** Beyond `D4`/`5-HT2A`, belaperidone hits **`H1` (`16.5 nM`), `α1` (`19 nM`), `α2` (`50 nM`), `5-HT2C` (`51 nM`), and `D2` (`105 nM`)**—driving unacceptable sedation and orthostatic fall risk in aging cohorts—while the entire `D4`/`5-HT2A` antipsychotic class failed Phase II/III efficacy (`L-745,870`: `PMID:9193198`; `sonepiprazole` `CHEMBL69759`: `PMID:15023570`; `fananserin` `CHEMBL83894`: `PMID:10080558`).

**Overlooked repurposing nuance:** Dual `5-HT2A` antagonism (cf. FDA-approved PD-psychosis drug **pimavanserin**, `5-HT2A Ki = 0.087 nM`, `5-HT2C Ki = 0.44 nM`, mean QTc `+7.3 ms`) plus `MAO-B` inhibition with low `D2` blockade (`no catalepsy`, no human prolactin rise) is *conceptually* attractive for Parkinson's disease psychosis + motor symptoms. That justifies **keeping the core only as a medicinal-chemistry hypothesis for neutral analog design**, not advancing belaperidone itself.

---

## 2. Multi-Source Evidence & Novelty Verification

| Source | Query / Scope | Verified Result | Audit Interpretation |
| :--- | :--- | :--- | :--- |
| **ChEMBL (`CHEMBL2105926`)** | Exact ID + InChIKey connectivity (`XLJWJFKYRFPJSD`) + ≥60% Tanimoto similarity | **0 activity records** across all targets; 0 drug indications/mechanisms; 0 similar ChEMBL hits ≥60% | Genuine novelty; data gap reflects pre-ChEMBL Knoll/BASF era, not lack of biology |
| **ChEMBL MAO-B (`CHEMBL2039`)** | Structural/class comparators (`CHEMBL51`, `CHEMBL42`, `CHEMBL85`, `CHEMBL54`, `CHEMBL708`, `CHEMBL69759`, `CHEMBL83894`, `CHEMBL440294`) | **0 MAO-B records** for ketanserin, clozapine, risperidone, haloperidol, ziprasidone, sonepiprazole, fananserin, pipamperone | No empirical evidence that `quinazolinedione`-amine antipsychotics inhibit MAO-B |
| **PubMed / EuropePMC** | `belaperidone`, `LU-111995`, `LU111995`, `156862-51-0` | **6 PubMed hits** (`PMID:10381770`, `10411583`, `16107943`, `26886789`, `34211118`, `38676653`); **0 MAO-B hits**; BPS abstract `PMID:10589328`; *Drugs Fut.* 1998, 23(2):191–204 | Confirmed high MAO-B novelty; zero clinical efficacy publications post-2000 |
| **ClinicalTrials.gov (v2)** | `belaperidone OR LU-111995 OR LU111995` | **0 registered studies** | Pre-FDAAA German Phase II (`PMID:16107943`); no modern human dataset |
| **Patent / FTO (EPMC + USPTO/WIPO)** | `WO1994000458`, `US6458821`, `WO0144232` | `WO1994000458` (1994, BASF neuroleptics); `US6458821` (filed Jan 2001, granted Oct 2002, Abbott/BASF); `WO0144232` (2001, Nold/Schlecker/Steiner/Thyes, fumarate) | Primary CoM/salt patents **expired (>20 yr)**; clean FTO for new-use or analog IP |

---

## 3. Structural Biology, Physicochemical Profile & Docking Bias Audit

| Property | Belaperidone (`CHEMBL2105926`) | Safinamide (`CHEMBL396778`, Approved Ref.) | Assessment |
| :--- | :--- | :--- | :--- |
| Formula / MW | `C22H22FN3O2` / **379.44 Da** | `C17H19FN2O2` / **302.35 Da** | Larger; fits bipartite MAO-B tunnel (~700 Å³) |
| aLogP / TPSA / HBD / HBA | `2.56` / `58.10 Å²` / `1` / `4` | `2.37` / `64.35 Å²` / `2` / `3` | CNS-penetrant physicochemical window |
| RotB / Arom. Rings / Fsp3 | `4` / `3` / `0.364` (8/22) | `7` / `2` / — | Constrained 3-azabicyclo[3.2.0]heptane; rigid |
| QED / Ro5 / NP-likeness | `0.76` (`0.758`) / `0` / `-0.79` | `0.83` / `0` / `-1.35` | Clean lead-like oral CNS profile |
| Charge at pH 7.4 | **Cationic** (tertiary pyrrolidine N) | Weakly basic/neutralized α-aminoamide | **Major MAO-B risk** (see below) |
| Human PPB / `fu` | **~98.6% / `fu ≈ 0.014`** | **88–90% / `fu ≈ 0.10–0.12`** | **~8× worse free fraction** than safinamide |
| MAO-B / MAO-A Potency | **Unknown** (docking `-12.584 kcal/mol`) | `IC50 = 7.67–80 nM`, `Ki = 450 nM` / `Ki = 365 μM` | Docking alone cannot validate nM activity |

**SAR & Pose Critique (`UniProt:P27338`, `PDB:2V5Z`, 1.6 Å, `PMID:17915852`):**  
The MD-stabilized contact set (`PRO104`, `LEU164`, `PHE168`, `LEU171`, `CYS172`, `ILE198`, `ILE199`, `GLN206`, `ILE316`, `PHE343`; RMSD `1.081 Å`, interaction `-44.52 kcal/mol`) maps canonically onto the bipartite **entrance cavity** (`PRO104`, `LEU164`, `ILE199`, `ILE316`) and **substrate-cavity gate/aromatic cage** (`CYS172`, `GLN206`, `PHE343`) that binds safinamide non-covalently. Moreover, substituted **4(3H)-quinazolinones** are literature-validated reversible MAO-B inhibitors (`PMID:19091581`; `PMID:42610081`). **However, two red flags temper confidence in the `-12.584 kcal/mol` score:**
1. **Basic-amine desolvation & scoring artifact:** Classic reversible MAO-B inhibitors (safinamide, `sembragiline CHEMBL3707394` `IC50=5.9–16 nM`, `lazabemide CHEMBL279390` `IC50=91 nM`) present predominantly neutral or polar-amide surfaces across the hydrophobic `ILE199`-gated tunnel. A protonated `3-azabicyclo[3.2.0]heptane` incurs a large desolvation penalty unless compensated by an anionic anchor (absent in MAO-B's neutral active site)—meaning force-field/MM-GBSA docking scores (`-44.52 kcal/mol`) frequently **overpredict affinity by 100–10,000×**.
2. **Pharmacophore lock-in with GPCR/hERG liability:** The **exact** `p-F-phenyl`–basic-N–`C2H4`–`quinazoline-2,4-dione` triad shared with **ketanserin (`CHEMBL51`)** is the classic **5-HT2A/D4/hERG** pharmacophore. Related 3-azabicyclo[3.2.0]heptane analogs remain predominantly dopaminergic (`PMID:22846798`, `CHEMBL2062374`, 96 records across D1/D2L/D3).

---

## 4. Quantitative Free-Concentration PK / Selectivity / Cardiac Margin Math

Because human `Cmax` is unpublished, we perform an exact **unbound steady-state sensitivity analysis** using verified **human `fu = 0.014`** (Steiner et al. 1998), **`MW = 379.44 Da`**, and assuming `Kp,uu,brain = 1.0` (optimistic upper bound; any P-gp efflux worsens required plasma dose). For reversible competitive MAO-B inhibition at `[S] ≪ Km`, 50% target occupancy requires `Cu,brain ≈ Ki,MAO-B`, so `Ctot,plasma = Cu / fu` (`ng/mL = Ctot[nM] × 379.44 / 1000`). Fractional GPCR occupancy is `RO = Cu / (Cu + Ki)`.

| Hypothetical `MAO-B Ki` (nM) | `Cu,50` Req. (nM) | Req. `Ctot,plasma` (nM / ng/mL) | `D4` RO (`3.1 nM`) | `5-HT2A` RO (`3.3 nM`) | `H1` RO (`16.5 nM`) | `α1` RO (`19 nM`) | `D2` RO (`105 nM`) | Margin vs Canine PF `1 μM` | Margin vs M-cell EAD `3 μM` | Proxy vs Ketanserin hERG (`0.11 μM`) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **1 nM** *(extreme)* | 1 | 71 / **27.1** | 24.4% | 23.3% | 5.7% | 5.0% | 0.9% | 1,000× | 3,000× | 110× |
| **10 nM** | 10 | 714 / **271** | **76.3%** | **75.2%** | 37.7% | 34.5% | 8.7% | 100× | 300× | **11.0×** |
| **50 nM** | 50 | 3,571 / **1,355** | **94.2%** | **93.8%** | **75.2%** | **72.5%** | 32.3% | **20.0×** | 60.0× | **2.2×** |
| **100 nM** | 100 | 7,143 / **2,710** | **97.0%** | **96.8%** | **85.8%** | **84.0%** | **48.8%** | **10.0×** | **30.0×** | **1.1×** |
| **500 nM** | 500 | 35,714 / **13,551** | 99.4% | 99.3% | 96.8% | 96.3% | **82.6%** | **2.0×** | **6.0×** | **0.22×** |
| **1,000 nM** | 1,000 | 71,429 / **27,103** | 99.7% | 99.7% | 98.4% | 98.1% | **90.5%** | **1.0×** | **3.0×** | **0.11×** |

**Reference Benchmark — Approved Safinamide (`CHEMBL396778`, FDA Xadago Label):**  
At **50–100 mg QD**, single-dose `Cmax = 322–646 ng/mL` (`1,065–2,137 nM`); with `fu ≈ 0.11` (`88–90% PPB`), **`Cmax,u ≈ 117–235 nM`** (rising ~2× at steady state, `t1/2 = 20–26 h`, to **`~470 nM`** at 100 mg/day), cleanly exceeding `IC50 = 80 nM` (`Ki = 450 nM`) with `>1,000×` MAO-A selectivity (`Ki = 365 μM`) and zero nM GPCR polypharmacology.

**Translational Takeaway (The Selectivity Trap):** At typical antipsychotic plasma exposures (`Ctot = 50–200 ng/mL`, `Cu = 1.84–7.38 nM`), belaperidone achieves **37–70% `D4`** and **36–69% `5-HT2A`** occupancy (matching its `ED50 = 1.66 mg/kg` rat SNpc potency, `PMID:16107943`). For MAO-B repurposing to avoid **heavy `H1`/`α1`/`5-HT2A`/`D4` dominance and `<30×` hERG/QT margins**, belaperidone would need **`Ki,MAO-B ≤ 1–3 nM`**—an extraordinary, unsubstantiated potency bar for an unscreened cationic tertiary amine. At any realistic docking hit potency (`100–1,000 nM`), **free brain exposure causes ≥84% `α1`/`H1` blockade, 49–91% `D2` blockade, and overt Torsades-zone electrophysiology**.

---

## 5. Chronic Aging Safety, Metabolism & Delivery Workarounds

- **Cardiac (hERG / QTc / EAD):** `PMID:10381770` demonstrates **in vivo QT `+5–8%` & ERP `+5–12%`** (`1–15 mg/kg p.o.`, peak `4 h`), **+26% PF APD at `1 μM`**, and **50% M-cell EADs at `3 μM` (CL `2000 ms`)**. While authors judged it non-arrhythmogenic at normal physiological heart rates, **chronic aging populations** frequently present with bradycardia, hypokalemia, structural heart disease, and QT-prolonging comedications—mirroring ketanserin's clinical TdP hazard (`PMID:2432486`).
- **On-target GPCR Burden (Chronic vs Pulse):** Unlike acute psychosis, aging MAO-B therapy requires **chronic daily dosing**. Sustained `H1` (`16.5 nM`) + `α1` (`19 nM`) + `5-HT2C` (`51 nM`) blockade causes sedation, orthostatic hypotension, syncope/falls, and metabolic drift. **No severe acute DILI signal** or CYP3A4 induction (`6-hydroxycortisol/cortisol` ratio unchanged) was noted in early human studies; clearance is balanced renal/fecal via 6-/8-quinazoline hydroxylation + 5-membered lactam formation + glucuronide/sulfate conjugation (15 metabolites; **active-metabolite MAO-B/hERG activity unknown**).
- **Formulation / Delivery Workarounds:** Preclinical `%F ≈ 70%` indicates **absorption is not the bottleneck**—so lipid nanoparticles, prodrugs, or amorphous dispersions **cannot** fix a `fu = 0.014` pharmacodynamic selectivity trap. Pulse dosing fails because reversible non-covalent MAO-B inhibition tracks instantaneous `Cu,brain`, and brain-targeted delivery still co-delivers the drug directly to cortical `5-HT2A`/`D4`/`H1`/`α1` receptors. Only **medicinal-chemistry redesign** (replacing the basic tertiary amine with a neutral/amide linker to abolish `D4`/`5-HT2A`/`H1`/`α1`/`hERG` while preserving the quinazoline-2,4-dione entrance-cavity anchor) can unlock this scaffold.

---

## 6. Risk Matrix

| Dimension | Finding | Severity | Evidence |
| :--- | :--- | :---: | :--- |
| **Target Validation (MAO-B)** | Zero wet-lab `IC50`/`Ki`; cationic amine likely penalized in hydrophobic tunnel; MM/docking bias risk | **HIGH** | ChEMBL `CHEMBL2105926` (0 records); `PDB:2V5Z` (`PMID:17915852`); `CHEMBL51` (0 MAO-B) |
| **Primary Off-Target Selectivity** | `D4` `3.1 nM`, `5-HT2A` `3.3 nM`, `H1` `16.5 nM`, `α1` `19 nM`, `α2` `50 nM`, `5-HT2C` `51 nM`, `D2` `105 nM`; falls/sedation in elderly | **CRITICAL** | `PMID:16107943`; Steiner et al. 1998 (*Drugs Fut.* 23:191–204) |
| **PK / Free Fraction (`fu`)** | Human PPB `~98.6%` (`fu = 0.014`) → 71× penalty; human `Cmax`, `AUC`, `t1/2`, `Kp,uu` unpublished; 0 CT.gov studies | **HIGH** | Steiner et al. 1998; ClinicalTrials.gov (0 hits) |
| **Cardiac Safety (QT / hERG / EAD)** | Canine QT `+5–8%`, PF APD `+26%` (`1 μM`), **50% M-cell EADs (`3 μM`, CL `2000 ms`)**; ketanserin analog `hERG IC50=0.11 μM`, TdP | **CRITICAL** | `PMID:10381770`; `PMID:18574455`; `PMID:2432486`; `PMID:3050936` |
| **DILI / Metabolism / DDI** | No acute DILI/CYP3A4 induction signal, but 15 metabolites (6-/8-OH quinazoline + lactam) lack toxicity/hERG profiling | **MODERATE** | Steiner et al. 1998; no clinical liver-halt reports |
| **Clinical Precedent / Attrition** | Discontinued in Phase II; full `D4`/`5-HT2A` schizophrenia class failure; noisy PubMed hit `PMID:38676653` unrelated | **HIGH** | `PMID:16107943`; `PMID:9193198`; `PMID:15023570`; `PMID:10080558` |
| **Chemical Novelty / FTO** | Unreported for MAO-B (`Tanimoto 0.2059`); `WO1994000458`, `US6458821`, `WO0144232` expired (>20 yr) | **LOW (Favorable)** | ChEMBL/PubMed/EPMC patent search |

---

## 7. Recommendation & Minimal Rescue Gate

**Decision: `DOWNGRADE_RISK` — Remove belaperidone from direct aging/MAO-B repurposing priority.** Only execute a **low-cost, terminal counter-screen** if repurposing the rigidified quinazoline-2,4-dione as a *starting scaffold* for analoging (e.g., PD psychosis/motor dual `5-HT2A`/`MAO-B` program):
1. **Biochemical hMAO-B / hMAO-A `IC50`** (single-point `10 μM` & `1 μM`, then 8-pt curve if >50% inhibition; Go-gate: **`IC50 ≤ 10 nM` AND reversible kinetics**, otherwise terminate immediately).
2. **Automated hERG patch-clamp `IC50`** (37 °C; Go-gate: `IC50 > 1 μM`, ≥30× projected `Cmax,u`).
3. **Human/mouse microsomal `CLint` + `Kp,uu` & lactam/6-OH metabolite profiling** only if (1) and (2) pass.