<!-- task_key=red_team_audit:cd38_BROAD_02802 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Tier 4 Red-Team Audit: `cd38_BROAD_02802` (MK-0557) → CD38 (`CHEMBL4660`)

**Verdict:** `DOWNGRADE_RISK` (revises `prior_verdict`: `UNCERTAIN_NEEDS_DATA`)
**Target:** Human CD38 (`CHEMBL4660`, `UniProt:P28907`) | **Task SMILES:** `O=C1O[C@]2(CC[C@@H](C(=O)Nc3ccn(-c4ccccc4F)n3)CC2)c2cnccc21`
**Prior Metrics:** Consensus docking `-10.693 kcal/mol` | MD `STABLE_BINDER` (RMSD `2.167 Å`, `-22.36 kcal/mol`) | `max_tanimoto=0.2021` | `QED=0.6719`

## 1. Executive Challenge to `prior_verdict`

`prior_reason` framed MK-0557 as a Phase 3-safe (1 mg/d, 2 yr) novel CD38 binder lacking human `%F`/`Cmax,u`, CD38 `IC50`, and NPY5R selectivity resolution. Multi-source auditing reveals **four critical liabilities justifying downgrade to `DOWNGRADE_RISK`**:

1. **Diastereomer mismatch:** `BROAD_02802` maps to **`CHEMBL4591460`** (`RMYZIRFUCOMQRH-XLOAEROZSA-N`, InChI `/t14-,22+`, `max_phase=None`), the **opposite spiro-epimer** of clinical Phase 3 MK-0557 (**`CHEMBL595573`**, `RMYZIRFUCOMQRH-CAJLXGCNSA-N`, InChI `/t14-,22-`, `max_phase=3.0`, *trans*). Neither clinical safety nor docking poses transfer cleanly between epimers.
2. **Docking artifact & VS promiscuity:** Contact residues include **`NA7402_A`** (RCSB **`NA7`**, nucleotide analog `C15H24N5O16P3`) while omitting catalytic **`GLU226_A`**. MK-0557 (`DB12168`) also hit **two unrelated 2026 virtual screens** (`SLC15A1`, `PMID:42946394`; `IRAK4`, `PMID:42793211`), signaling a rigid docking-magnet scaffold.
3. **Steep free-exposure potency bar:** Contrary to `prior_reason`, **quantitative rat PK/CNS data exist** (`CHEMBL1152582`, `PMID:19720539`) and human trials reached **`10 mg QD × 15 wk`** (`NCT00482430`). HED-scaled human `C_u` (`~1.4–13.5 nM` at `1–10 mg/d`) requires **`CD38 IC50 ≤ 1.4–13.5 nM`** for 50% target engagement—matching optimized lead **`78c`** (`PMID:29719225`, `CHEMBL3426034 IC50=7.3 nM`). A `1 µM` hit yields `≤1.3%` occupancy.
4. **NPY5R saturation:** With `hNPY5R IC50=1.26–1.3 nM` / `Ki=1.6 nM` (`CHEMBL4561`), any CD38-active exposure ensures **`90–99%+` CNS NPY5R blockade** (`Kp≈1.35`, hMDR1 efflux `1.05`). While benign at `1 mg/d`, it prevents clean target attribution without picomolar CD38 potency.

No acute lethality, FDA withdrawal, or DILI/hERG disqualifier exists, so Section 8 preserves a low-cost rescue gate; however, priority should drop sharply.

## 2. Compound Identity & Stereochemical Audit

| Field | `BROAD_02802` (Task Input) | Clinical MK-0557 (`21j`, `PMID:19720539`) |
| :--- | :--- | :--- |
| ChEMBL / IDs | **`CHEMBL4591460`** | **`CHEMBL595573`** (`DB12168`, `CAS:328232-95-7`) |
| InChIKey / Stereo | `RMYZIRFUCOMQRH-XLOAEROZSA-N` (**`/t14-,22+`**) | `RMYZIRFUCOMQRH-CAJLXGCNSA-N` (**`/t14-,22-`**, *trans*) |
| Max Phase / Bioact. | `None` (3 inactive SARS-CoV-2 rows: `7.09%` 3CL-Pro @ `20 µM`, `0.16%` Vero @ `10 µM`; `CHEMBL4495564`/`565`) | `Phase 3` (`withdrawn=False`, 153 ChEMBL rows) |
| Physchem | MW `406.42`, ALogP `3.60`, TPSA `86.11 Å²`, HBD `1`, HBA `6`, RTB `3`, 3 Ar rings, Ro5 `0`, QED `0.67` | Identical 2D props; **`LogD7.4=3.2`** (`CHEMBL1152582`) |

In a related spirocyclic series (`PMID:22445286`, `CHEMBL2016500`), *cis*/*trans* analogs `7a`/`8a` were equipotent at NPY5R (`Ki≤1 nM`), so `CHEMBL4591460` **cannot be assumed** NPY5R-sparing without assay data.

## 3. Novelty, Active-Site Reality & Promiscuity

- **Zero CD38 evidence:** `0` ChEMBL records on `CHEMBL4660` (`UniProt:P28907`) for either epimer; `0` PubMed/EuropePMC hits linking MK-0557 to CD38, NAD⁺, or sirtuins.
- **Dissimilarity:** `max_tanimoto=0.2021` vs. CD38 inhibitors (thiazoloquin(az)olin(on)es in `CHEMBL3425493`, `PMID:25828863`; apigenin `IC50=10.3–14.8 µM`, `PMID:23172919`). Novelty lowers prior hit probability for a neutral scaffold lacking nicotinamide/ribose-phosphate mimetics.
- **`NA7402_A` grid warning:** Contacts (`TRP125_A, LYS129_A, GLU146_A, ASP155_A, SER186_A, TRP189_A, LYS190_A, THR221_A, VAL225_A`) map to the CD38 cleft but **miss catalytic `GLU226_A`** and include **`NA7402_A`**. RCSB `NA7` is a triphosphorylated adenosine-ribose analog (`C15H24N5O16P3`). Retaining `NA7` during docking/MD risks artificial ternary stacking rather than competitive NAD⁺ displacement.
- **2026 VS hits:** MK-0557 appeared as a virtual-screen hit against **SLC15A1** (with reported preclinical tumor/anti-PD-1 activity, `PMID:42946394`) and **IRAK4** (docking/MD only, `PMID:42793211`), underscoring rigid 3-ring scoring bias.

## 4. Quantitative PK & Free-Concentration Math

Human `%F`, `fu,p`, `Cmax`, `AUC`, and `t1/2` remain **unpublished** (`hasResults=False` across all 5 CT.gov studies). Key preclinical values from **`CHEMBL1152582` (`PMID:19720539`)**:

| Parameter | Value | Context |
| :--- | :--- | :--- |
| Rat hepatocyte `CL` / `LogD7.4` | **`9.0 mL·min⁻¹·kg⁻¹`** / **`3.2`** | Low–moderate clearance |
| P-gp efflux (`B→A/A→B`, 3 h) | **`1.05` (hMDR1) / `1.74` (mMDR1a)** | LLC-PK1; negligible efflux |
| Rat `10 mg/kg PO` (2 h) | `C_plasma` **`1.59 µM`** (`646 ng/mL`); `C_brain` **`2.15 nmol/g`** (`Kp≈1.35`); `C_CSF` **`0.152 µM`** (`61.8 ng/mL`) | Passive proxies: **`fu,p≈0.096`**, `fu,brain≈0.071` |
| Mouse ex vivo Y5R occ. | Plasma `10–20 ng/mL` (`24.6–49.2 nM`) | Est. free `2.4–4.7 nM` (`1.8–3.6×` hY5 `IC50`) |
| Rat `[D-Trp34]NPY` food intake | `27%` (`0.3`), `43%` (`1`), `61%` (`3`), `83%` (`10 mg/kg PO`) | `MED=1 mg/kg` (abstract) / `3.0` (ChEMBL) |
| Human `[¹¹C]MK-0233` PET | Near-complete brain NPY5R occ. @ **`1 mg/d`** | `PMID:17011500`; tracer `PMID:21437342` |

### Free Plasma Exposure (`C_u`) vs. Target Engagement (`TE = C_u / (C_u + IC50)`)
Scaling from rat `10 mg/kg PO` (`HED=10/6.2=1.61 mg/kg≈113 mg/70 kg`; `fu,p≈0.096` illustrative pending human PK):
- **`1 mg/d`:** BW-scaled `C_u≈0.22 nM`; HED-scaled `C_total=14.1 nM`, **`C_u≈1.35 nM`** (aligned with `PMID:17011500` PET occupancy).
- **`10 mg/d` (`NCT00482430`):** BW-scaled `C_u≈2.17 nM`; HED-scaled `C_total=141 nM`, **`C_u≈13.5 nM`** (low-CL ceiling `~30 nM`).

| Regimen (Est. `C_u`) | NPY5R Occ. (`Ki 1.3–1.6 nM`) | CD38 `IC50` for 50% / 90% TE | TE @ `100 nM` | TE @ `1 µM` | `DRD3` Occ. (`Ki 3566 nM`) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `1 mg/d` HED (`1.35 nM`) | `46–51%` | **`≤1.35` / `≤0.15 nM`** | `1.3%` | `0.13%` | `0.04%` |
| `10 mg/d` HED (`13.5 nM`) | **`89–91%`** | **`≤13.5` / `≤1.50 nM`** | `11.9%` | `1.33%` | `0.38%` |
| `10 mg/d` Low-CL (`30 nM`) | **`95–96%`** | **`≤30.0` / `≤3.33 nM`** | `23.1%` | `2.91%` | `0.83%` |

Benchmarks: synthetic CD38 lead `CHEMBL3426034` (`IC50=7.3 nM`, `Ki=0.3 nM`, `CHEMBL3425493`/`PMID:25828863`); `78c` improves mouse healthspan/lifespan (`PMID:29719225`, `PMID:35263032`); apigenin `IC50=10.3–14.8 µM` (`PMID:23172919`). Repurposing MK-0557 at `≤10 mg/d` requires **single-digit nM potency**.

## 5. Selectivity, Off-Target Panel & Safety

- **Primary NPY5R (`CHEMBL4561`/`2548`):** Human `IC50=1.3 nM` (`CHEMBL1152582`), HEK293 cAMP `IC50=1.259 nM` (`CHEMBL1287671`/`PMID:20951033`), Sf9 `Ki=1.6 nM` (`CHEMBL2016500`); rat `IC50=2.1 nM`. Clean vs. Y1/Y2/Y4 up to `10 µM`.
- **EUbOPEN PDSP / GPCRs (`CHEMBL5442175`/`2219`, `CHEMBL5209801`):** Only confirmed hit across ~40 targets @ `10 µM` is **`DRD3` (`CHEMBL234`)** (`73.22%` inhib; **`Ki=3,566 nM`**, `<1%` occ.). `C5AR1` (`CHEMBL2373`): `49.53%` inhib @ `10 µM` (unconfirmed). 10 DNA glycosylases (`CHEMBL5665443`): no inhib `>4%`.
- **ER-phagy anomaly (`CHEMBL5724696`, `PMID:37558952`):** 3 U2OS replicates hit **`114.2–114.5%`** (vs. `250 nM` Torin1=100%), while other points/general autophagy stayed `-12.6%` to `+13.3%` — flag for ER-stress/cytotoxicity artifact check.
- **Unpublished safety panels:** No public quantitative `hERG IC50`, CYP inhibition/TDI, Ames, or BSEP/DILI data in ChEMBL.

| Trial / Study | Phase (`n`) | Regimen / Duration | Safety / Efficacy Note |
| :--- | :--- | :--- | :--- |
| `NCT00092859` | P3 (`1,500`) | Obesity, 2 yr | Completed 2005; **no posted 2-yr AE table** |
| `NCT00092872` | P3 (`359`) | VLCD, `1 mg/d × 52 wk` | `PMID:17426325`: +1.5 vs +3.1 kg (`p=0.014`); labs NS |
| `NCT00533598` | P2 (NR) | Obesity dose-ranging | Completed 2003 (PoC/PET context) |
| `NCT00533481` | P2 (`497`) | `1 mg/d` ± sibutramine/orlistat, 24 wk | `PMID:17712121`: **no serious drug-related AEs** |
| `NCT00482430` | P2 (`50`) | Schizophrenia, **`10 mg QD × 15 wk`** | Completed 2008; **results unpublished** |
| Erondu 2006 | P3 (`1,661`) | `1 mg/d × 52 wk` | `PMID:17011500`: `1.1 kg` diff; benign, futile |

**Chronic vs. Pulse:** No rimonabant-like psychiatric/mood/seizure signal appeared at `1 mg/d`. However, potent brain CD38 blockade (`Kp≈1.35`) risks **oxytocin/social-cognition** perturbation (KO phenotype) and chronic **immune-defense** dampening (`PMID:33199925` highlights aging-relevant **ecto-CD38** on immune cells). Pulsing would only help if NAD⁺ rescue outlasts clearance.

## 6. Formulation Workarounds & FTO

- **Workaround:** Oral absorption is **not** limiting (`LogD 3.2`, hMDR1 efflux `1.05`). If validated, design **peripherally restricted analogs** (polar/P-gp motifs) targeting immune ecto-CD38 to eliminate central NPY5R and brain CD38 exposure.
- **Patent / FTO:** Early-2000s Banyu/Merck filings (`WO2003077847`, `EP1912642`) are past standard 20-year term; secondary cancer claims exist (`WO2009111868`, `US2011112102`). No CD38/aging patent found (formal legal FTO still required). Widely supplied (`CAS:328232-95-7`).

## 7. Risk Matrix

| Dimension | Finding | Severity | Evidence |
| :--- | :--- | :--- | :--- |
| Stereoisomer Identity | Task SMILES = non-clinical `CHEMBL4591460` (`/t14-,22+`), not Phase 3 `CHEMBL595573` (`/t14-,22-`) | **HIGH** | InChIKeys `XLOAEROZSA-N` vs `CAJLXGCNSA-N` |
| Docking / VS Integrity | `NA7402_A` co-ligand retained, `GLU226_A` absent; hit on 2 unrelated 2026 VS targets | **HIGH** | RCSB `NA7`; `PMID:42946394`, `42793211` |
| CD38 Experimental Data | Zero biochemical, cellular, or literature CD38 activity | **HIGH** | `CHEMBL4660`: 0 rows; PubMed: 0 |
| PK / Free-Exposure Bar | Human `%F`/`fu`/`Cmax`/`t1/2` missing; HED `C_u≈1.4–13.5 nM` demands `IC50≤13.5 nM` | **HIGH** | `CHEMBL1152582`; `NCT00482430` |
| Primary Target Confounding | `1.26–1.6 nM` NPY5R saturates CNS (`90–99%+`) at any CD38-active dose | **MEDIUM-HIGH** | `CHEMBL4561`; `PMID:17011500`, `22445286` |
| Secondary / Safety Panels | `DRD3 Ki=3,566 nM` benign; `C5AR1` `49.5%` unconfirmed; ER-phagy `114%`; hERG/CYP/DILI missing | **MEDIUM** | `CHEMBL5442175`, `5209801`, `5724696` |
| Clinical Transparency | `1 mg/d` benign in 24–52 wk pubs; all 5 CT.gov trials lack posted results (`2-yr`, `10 mg/d`) | **MEDIUM** | `PMID:17011500`, `17426325`, `17712121` |
| On-Target CNS/Immune CD38 | `Kp≈1.35` risks brain oxytocin & immune modulation if active | **LOW-MEDIUM** | `CHEMBL1152582`; `PMID:33199925` |
| FTO / Supply | Core filings expired; no CD38 patent; secondary cancer filings exist | **LOW** | `WO2003077847`, `EP1912642`, `US2011112102` |

## 8. Go/No-Go Rescue Protocol

1. **In silico fix:** Remove `NA7402_A`, re-dock/MD **both** `CHEMBL595573` and `CHEMBL4591460`, confirm `GLU226_A`/`TRP189_A` contacts vs. `CHEMBL3426034`.
2. **Wet-lab kill gate:** Assay **both pure diastereomers** on human CD38 NADase + cyclase (ε-NAD⁺/NGD⁺, 10-pt `0.3 nM–30 µM` + detergent, `78c` control) with NPY5R counter-screen (`CHEMBL4561`).
   - **STOP:** `IC50 > 1 µM` on both epimers (most likely).
   - **Tool only:** `15 nM < IC50 ≤ 1 µM` — requires NPY5R-sparing, peripherally restricted SAR.
   - **Clinical rescue:** `IC50 ≤ 15 nM` + orthogonal SPR/DSF & cellular NAD⁺ elevation, then human `fu,p`, hERG/CYP, ER-phagy check, and bridging PK.