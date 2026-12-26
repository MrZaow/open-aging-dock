<!-- task_key=red_team_audit:rock2_BROAD_03762 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Tier 4 Red-Team Audit: Risdiplam (`BROAD_03762`) vs. ROCK2 (`CHEMBL2973`)

**Candidate ID:** `rock2_BROAD_03762` | **Verdict:** **`DOWNGRADE_RISK`**  
**Compound:** Risdiplam (Evrysdi; RG7916; RO7034067) | **Target:** Rho-associated protein kinase 2 (ROCK2; UniProt `O75116`, `CHEMBL2973`)  
**Verified Identifiers:** `CHEMBL4297528` | `CAS 1825352-65-5` | `PubChem CID 118513932` | `InChIKey ASKZRYGFUPSJPN-UHFFFAOYSA-N` | `NDA 213535` (2020) / `NDA 219285` (2025) | `EMEA/H/C/005145`

---

## 1. Executive Summary & Direct Audit of `prior_verdict`

The prior classification (`UNCERTAIN_NEEDS_DATA`) is **overturned to `DOWNGRADE_RISK`** for chronic aging/geroscience repurposing. While an unverified ATP-pocket docking/MD signal warrants documenting, the prior rationale contains **three factual errors** and underweights decisive translational disqualifiers:

1. **Missed MD data:** `prior_reason` states *"while MD and experimental ROCK2 IC50/Ki data are missing."* This contradicts the task dossier, which already supplies **`STABLE_BINDER` MD metrics** (`md_rmsd_mean_A = 1.303 Å`, `md_interaction_kcal = -34.03 kcal/mol`; consensus docking `-10.469 kcal/mol`). MD stability alone does not prove binding affinity, especially for rigid planar heteroaromatics in kinase ATP sites.
2. **Misattributed `67 nM` potency:** `prior_reason` cites *"SMN2 EC50 (67 nM)"*. In ChEMBL (`CHEMBL4297528`, source `CHEMBL4382198`, `PMID:30044619`), **`EC50 = 67.0 nM` (`pChEMBL = 7.17`) is the off-target human `FOXM1a` mRNA splicing EC50** in SMA-derived fibroblasts (`FOXM1b/c IC50 = 113 nM` in hiPSCs; `155 nM` in cynomolgus iPSCs). True `SMN2` activity is **`EC1.5 = 4.0 nM`** (HEK293H qRT-PCR, NSC34 ELISA) and **`29.0 nM`** (SMA fibroblasts HTRF). Thus, human free exposure (`Cmax,u = 33–53 nM`) already sits near `FOXM1a EC50`.
3. **Outdated regulatory phase:** Task metadata lists `Phase 2/Phase 3`, but risdiplam has been **FDA-approved since August 7, 2020** (`max_phase = 4.0`, `NDA 213535`, 0.75 mg/mL oral solution) with a **5 mg oral tablet** approved **February 11, 2025** (`NDA 219285`).
4. **Refinement of `%F (~81%)`:** Human radiolabeled mass balance (`NCT03036501`; FDA label `2026-11-02`) reports `53%` fecal (`14%` unchanged) + `28%` urinary (`8%` unchanged) = **`81%` total recovery**, supporting high absolute oral bioavailability (`>80%`; low gut `<1%` and hepatic `~5%` extraction, `PMID:37148485`; rat `F = 100%`, monkey `F = 43%` in `CHEMBL4382198`).

**Core Conclusion:** Zero experimental ROCK2/kinase potency data exist. Even if biochemical binding existed, **risdiplam lacks any dose-escalation window above its 5 mg QD MRHD** because **1× MRHD AUC** equals the NOAEL for rat **carcinogenicity**, **irreversible monkey retinal degeneration**, **epithelial single-cell necrosis**, and **testicular atrophy**, alongside **in vivo clastogenicity (bone marrow micronuclei)**, **MATE1/2-K inhibition (avoid metformin)**, **zero geriatric clinical data (age ≥65)**, and **~$340,000/yr list pricing with patents through Oct 2038**.

---

## 2. Literature, ChEMBL Selectivity & Clinical Novelty

| Source / Query | Hits | Verified Interpretation |
| :--- | :--- | :--- |
| EuropePMC `TI/AB`: `risdiplam AND ROCK2` | **0** | No experimental or mechanistic ROCK2 link |
| EuropePMC `TI/AB`: `risdiplam AND ROCK1` | **0** | No experimental or mechanistic ROCK1 link |
| EuropePMC full-text: `risdiplam AND ROCK2` | 4 | Incidental review co-mentions only (e.g., pyridazine review `PMID:37362319`) |
| EuropePMC `TI/AB`: `risdiplam AND aging/senescence/longevity` | 1 | `PMID:33130193` (2021) mentions "longevity" strictly re: DMD/SMA survival |
| ChEMBL `CHEMBL4297528` bioactivities | 60 rows / 2 docs | **0 kinase assays** (`CHEMBL2973`, `CHEMBL3231`, or any kinase). Only `CHEMBL4382198` (`PMID:30044619`) & `CHEMBL5236575` (`PMID:36206538`) |
| ClinicalTrials.gov v2 (`intr=risdiplam`) | 34 total / 2 non-SMA | Both non-SMA trials are Phase 1 healthy-volunteer PK (`NCT03036501`, `NCT03040635`); **0** non-SMA efficacy trials |

**Primary & Off-Target Splicing Profile (`CHEMBL4382198`, `PMID:30044619`):** `SMN2` inclusion (`EC1.5 = 4.0 nM` HEK293H/NSC34; `29.0 nM` SMA fibroblasts); secondary splicing off-targets **`FOXM1a EC50 = 67.0 nM`**, `FOXM1b/c IC50 = 113.0 nM` (hiPSC) / `155.0 nM` (cyno iPSC), plus **`MADD`, `APLP2`, `STRN3`, and `SLC25A17`** modulation at `121–605 nM`. Note: `PMID:41122778` (2025) specifically highlights risdiplam's *lack of locus specificity*, showing a CRISPR/dCas13-tethered conjugate is needed to spare off-target transcripts (500-fold dose sparing).

---

## 3. Structural & SAR Red-Team Analysis (`O75116` ROCK2 Pocket)

- **Exact SMILES & Physicochemical Match:** Verified identical to ChEMBL (`C22H23N7O`, MW `401.47`, `ALogP = 1.96`, `LogD7.4 = 2.5`, `pKa = 6.8`, `TPSA = 79.83 Å²`, `HBA = 8`, `HBD = 1`, `rtb = 2`, 4 aromatic rings, 0 Ro5 violations, `QED = 0.5532`).
- **UniProt `O75116` Residue Audit (1,388 aa; kinase domain 92–354):** All 10 contacted residues are authentic ATP-pocket residues:
  - **P-loop (ATP-binding motif 98–106):** `I98`, `R100`, `G101`, `A102`
  - **Catalytic Lys / β3 region:** `K121` (ATP binding), `A119`
  - **Hinge region (`E170-Y171-M172`):** `E170` **only** — **`M172` (gatekeeper/hinge NH) and `Y171` are absent from the contact list**
  - **Hydrophobic floor / DFG motif (`D232-F233-G234`):** `L221`, `A231`, `D232`
- **Docking/MD Plausibility Critique:** `max_tanimoto = 0.1852` indicates scaffold novelty relative to approved/tool ROCK2 inhibitors (belumosudil, fasudil, ripasudil, netarsudil, Y-27632). Medicinally, `imidazo[1,2-b]pyridazine` is a recognized hinge-binding heterocycle (dual H-bond acceptors, strong dipole, planar π-stacker; `PMID:37362319`), and the basic `4,7-diazaspiro[2.5]octane` amine (`pKa = 6.8`) can form polar contacts near `D232`/P-loop. However, **failure to report canonical `M172` backbone NH engagement** (characteristic of ROCK2 co-crystals such as `PDB 9HJQ`, `9Q9T`, `7P6O`) raises a **spurious/non-productive docking pose warning** — a flat 4-ring rigid molecule (`rtb = 2`) frequently shows low RMSD (`1.303 Å`) and favorable MM/interaction energy (`-34.03 kcal/mol`) in short unbiased MD due to steric jamming inside the ATP cleft rather than high-affinity enthalpic binding.

---

## 4. Quantitative PK, Free-Concentration Math & ROCK2 Benchmarks

*Conversions: Risdiplam MW = `401.47 g/mol` (`fu = 0.11`, albumin-bound, no α1-AGP binding). Belumosudil MW = `452.52 g/mol` (`99.9%` HSA, `98.6%` α1-AGP; plasma `fu ≈ 0.0048`).*

| Drug (ChEMBL / Status) | Human Oral Regimen | `Cmax,total` (nM) | `fu` | **`Cmax,u` (nM)** | **`Cav,u` (nM)** | ROCK2 / ROCK1 Potency | `Cmax,u / IC50` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Risdiplam** (`CHEMBL4297528`, FDA 2020/2025) | 5 mg QD (≥20 kg) | `298.9` (120 ng/mL, SUNFISH); up to `483.2` (194 ng/mL) | `0.11` | **`32.9`** (up to `53.2`) | **`22.9–23.6`** (`AUC 2,010–2,070 ng·h/mL`) | **Unknown** (0 data) | Requires `IC50 ≤ 33 nM` for ratio ≥1 |
| **Belumosudil** (`CHEMBL2005186`, FDA 2021) | 200 mg QD fed | `5,281.5` (2,390 ng/mL) | `0.0048` (`0.001` HSA) | **`25.4`** (`5.3` HSA) | **`10.0`** (`AUC 22,700 ng·h/mL`) | ROCK2 `IC50 = 100 nM` (`Ki = 100–105 nM`); ROCK1 `IC50 = 3,000 nM` (FDA label)* | `0.25` (`0.05` HSA) |
| **Netarsudil** (`CHEMBL4594250`, FDA 2017) | Topical ophthalmic | N/A (local) | N/A | N/A | N/A | ROCK2 `Ki = 1–4.2 nM`, `IC50 = 11.2 nM`; ROCK1 `Ki = 1 nM`, `IC50 = 32.6 nM` | N/A (topical) |
| **Ripasudil** (`CHEMBL3426621`, JP approved) | Topical ophthalmic | N/A (local) | N/A | N/A | N/A | ROCK2 `IC50 = 19–197 nM`, `Kd = 83 nM`; ROCK1 `IC50 = 51 nM`, `Kd = 33 nM` | N/A (topical) |
| **Fasudil** (`CHEMBL38380`, Ph3/JP IV) | IV / systemic | — | — | — | — | ROCK2 `IC50 = 400–1,900 nM`; ROCK1 `Ki = 530 nM`, `IC50 = 660–4,300 nM` | — |
| **Y-27632** (`CHEMBL559147`, tool) | Preclinical | — | — | — | — | ROCK2 `IC50 = 245–700 nM`, `Ki = 300 nM`; ROCK1 `Ki = 25–150 nM` | — |

*\*ChEMBL reports assay-dependent spread for belumosudil ROCK1 (`Ki = 40 nM` to `24 µM`, `IC50 > 10 µM`); FDA `NDA 214783` label specifies `ROCK2 IC50 ≈ 100 nM`, `ROCK1 IC50 ≈ 3 µM` (~30× selectivity).*

**Explicit Free-Concentration & Cheng-Prusoff Math:**
- `Cmax,u` (5 mg QD) = `(120 ng/mL ÷ 401.47) × 1000 × 0.11 = 32.9 nM` (upper cohort `194 ng/mL` → `53.2 nM`). `Cav,u` = `((2,010 ÷ 24) ÷ 401.47) × 1000 × 0.11 = 22.9 nM` (`23.6 nM` at `2,070 ng·h/mL`).
- **Counter-intuitive insight:** Risdiplam's `Cmax,u` (`33–53 nM`) *actually matches or exceeds* belumosudil's plasma-unbound `Cmax,u` (`25.4 nM`), with superior CNS exposure (**monkey CSF ≈ free plasma**, `Kp,uu ≈ 1`; `PMID:30519476`) and long half-life (`~50 h`; `PMID:30302786`).
- **Cheng-Prusoff ATP Penalty:** For an ATP-competitive kinase inhibitor, cellular `IC50,cell ≈ Ki × (1 + [ATP]/Km,ATP)`. At intracellular `[ATP] = 1–2 mM` and typical kinase `Km,ATP = 10–50 µM`, potency shifts **21×–201× right**. Thus, unless biochemical `ROCK2 Ki` were extraordinarily potent (`≲10–50 nM`), steady-state free exposure (`23–33 nM`) would yield minimal target engagement — while **no dose escalation is safe** due to `FOXM1a` (`67 nM`) and `1× MRHD` toxicity ceilings.

---

## 5. Chronic vs. Pulse Safety, DDIs, Geriatric Gap & Delivery

- **Primary/Secondary Splicing Toxicity:** `SMN2` activation (`EC1.5 = 4–29 nM`) in elderly non-SMA adults lacks chronic safety data (long-term supraphysiologic SMN overexpression raised sensorimotor toxicity flags in AAV9 models, `PMID:33795885`). `FOXM1a` (`67 nM`, `Cmax,u/EC50 = 0.49–0.79`) and `MADD`/`STRN3`/`APLP2` perturb cell-cycle and apoptosis pathways.
- **Genotoxicity & Carcinogenicity (FDA `2026-11-02` label §13.1):** Ames-negative, **in vivo rat bone marrow micronucleus-positive (clastogenic)** (comet-negative). Negative in 26-wk Tg.rasH2 mice (≤9 mg/kg/day), but **2-year rat carcinogenicity** showed preputial gland squamous cell carcinomas (males) and thyroid follicular cell adenomas/carcinomas (females) at 3 mg/kg/day; **NOAEL (1 mg/kg/day) ≈ 1× MRHD AUC**.
- **Retinal & Epithelial Toxicity (§13.2):** 39-wk cynomolgus monkey study showed **irreversible** peripheral photoreceptor loss, microcystic spaces, and depressed scotopic ERG b-waves (**NOAEL 1.5 mg/kg/day ≈ 1× MRHD AUC**). *Mitigating clinical nuance:* EMA removed the clinical retinal warning after SMA trial OCT/ERG monitoring showed no human retinal toxicity, and FAERS (`PMID:38427665`, Q3 2020–Q2 2023; 1,588 reports / 3,470 AEs) found no ophthalmologic signal. GI/pancreas single-cell necrosis and skin/tongue parakeratosis also had **~1× MRHD AUC** NOAELs. Postmarketing **cutaneous vasculitis** is newly labeled (§6.2).
- **Reproductive Toxicity (§8.1, §8.3, §13.1):** Testicular degeneration/oligo-aspermia in rats (**NOAEL ≈ 1× MRHD AUC**); rabbit hydrocephaly/mortality (**NOAEL ≈ 4×**); rat fetal weight decrease (**NOAEL ≈ 2×**). Unacceptable for broad healthy-adult use without strict contraception.
- **Cardiovascular (hERG/QT) & DILI:** **Clean on hERG/QT** — `IC20 > 5.0 µM` (`>94–152× Cmax,u`, `CHEMBL4382198`) and **no clinically significant QTc prolongation at MRHD** (§12.2). Mild/moderate hepatic impairment (Child-Pugh A/B) minimally shifts exposure (`AUC -20%/+8%`; severe Child-Pugh C unstudied). FAERS (`PMID:38427665`) flagged disproportionality signals for elevated hepatic enzymes, tachycardia, cardiac arrest, nephrolithiasis, and loss of libido (confounded by SMA; requires monitoring).
- **Metabolism & Metformin DDI (§7.1, §12.3):** Cleared via **FMO1/FMO3 (~75%)** and minor CYP3A (~20%; itraconazole `+11% AUC`, `PMID:30302786`, `PMID:37148485`). Inhibits **`MATE1` and `MATE2-K`** → FDA advises **avoiding co-administration with `metformin`** and other MATE substrates — a severe liability in aging/geroscience polypharmacy.
- **Geriatric Blind Spot (§8.5):** **Zero patients aged ≥65 years** studied in pivotal trials; geriatric PK unknown.
- **Formulation/Delivery Workaround:** Absorption/BBB are **not** the bottleneck (tablet bioequivalent to oral solution, no food/PPI effect, `Kp,uu ≈ 1`). **Formulation cannot decouple systemic `SMN2`/`FOXM1`/clastogenicity from ROCK2.** Only non-systemic localization (e.g., topical ocular) or *de novo* scaffold redesign eliminating RNA-splicing pharmacophore features would solve the therapeutic index.

---

## 6. Intellectual Property, Cost & Freedom-to-Operate (FTO)

- **Pricing Barrier:** U.S. Evrysdi WAC caps at **`~$340,000/year`** (≥20 kg / 5 mg QD) — orders of magnitude above viable chronic aging/geroprotective economics. **No generics exist.**
- **Orange Book Patents & Exclusivities:** NCE exclusivity expired Aug 7, 2025; Orphan Drug Exclusivity runs through **Aug 7, 2027** (≥2 mo) and **May 27, 2029** (<2 mo). Patents lock out generic entry through the late 2030s: `US 9,586,955` (Feb 8, 2033), `US 9,969,754` (May 11, 2035), `US 11,827,646` (Jan 25, 2036), `US 11,534,444` (Oct 4, 2038), and `US 12,350,273` (Oct 1, 2038).

---

## 7. Risk Matrix

| Dimension | Finding | Severity | Evidence |
| :--- | :--- | :--- | :--- |
| **Target Validation (ROCK2)** | 0 experimental ROCK2/ROCK1/kinase data; MD misses canonical `M172` hinge NH contact | **CRITICAL** | 0 EuropePMC TI/AB hits; 0 ChEMBL kinase rows; `O75116` pocket audit |
| **Chronic Carcinog. & Genotox.** | In vivo clastogenic (bone marrow micronuclei); 2-yr rat tumors (NOAEL = **1× MRHD AUC**) | **CRITICAL** | FDA label `2026-11-02` §13.1 |
| **Primary/Off-Target Splicing** | `SMN2 EC1.5 = 4–29 nM`, **`FOXM1a EC50 = 67 nM`** directly overlap `Cmax,u = 33–53 nM` | **HIGH** | `CHEMBL4382198`, `PMID:30044619`, `PMID:41122778` |
| **Retinal / Epithelial / Testis** | Monkey retinal degeneration (irreversible), GI/pancreas necrosis, testis atrophy (**NOAEL ~1× MRHD**) | **HIGH** | FDA label §8.3, §13.1, §13.2; clinical EMA warning later removed |
| **FTO & Repurposing Cost** | **`~$340k/yr`** list price; no generics; Orange Book patents to **Oct 2038** | **HIGH** | FDA `NDA 213535`/`219285`; Orange Book; ODE to 2027/2029 |
| **DDI (Geriatric Polypharmacy)** | `MATE1`/`MATE2-K` inhibition; FDA advises avoiding **`metformin`** | **MODERATE–HIGH** | FDA label §7.1, §12.3 |
| **Geriatric & Postmktg. Safety** | 0 patients ≥65 yrs; labeled **cutaneous vasculitis**; FAERS hepatic/CV/libido signals | **MODERATE–HIGH** | FDA label §6.2, §8.5; `PMID:38427665` |
| **PK / Oral `%F` / BBB** | High `%F` (>80%), `fu = 0.11`, `t1/2 ~50 h`, `Cmax,u 33–53 nM`, CSF ≈ free plasma | **LOW (Favorable)** | `NCT03036501`, `PMID:30519476`, `PMID:30302786` |
| **hERG / QTc & DILI (PK)** | hERG `IC20 > 5.0 µM` (`>94× Cmax,u`); no QTc at MRHD; mild/mod hepatic AUC `-20%/+8%` | **LOW** | `CHEMBL4382198`; FDA label §12.2, §12.3 |

---

## 8. Final Verdict & Actionable Rescue Gate

**Verdict: `DOWNGRADE_RISK`.** Deprioritize risdiplam as a chronic aging/ROCK2 repurposing candidate. If the program wishes to close the empirical docking gap as a low-cost *probe* check only, run a single **biochemical ROCK2/ROCK1 ATP-competitive assay (at `Km,ATP` and `1 mM ATP`) plus `pMYPT1` cellular readout**; advance **only** if `ROCK2 Ki/IC50 ≤ 30 nM` (`>10×` selective vs ROCK1) and cellular inhibition occurs at `≤50 nM`. Even then, do **not** repurpose Evrysdi clinically for general aging—instead use the `imidazo[1,2-b]pyridazine` hinge motif as a starting point to design splicing-null analogs free of `SMN2`/`FOXM1`/`MADD` activity and FTO encumbrance.