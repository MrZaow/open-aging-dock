<!-- task_key=red_team_audit:maob_CHEMBL4297383 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Tier 4 Red-Team Audit: GSK-1521498 (`CHEMBL4297383`) vs MAO-B (`CHEMBL2039`)

**Verdict: `DOWNGRADE_RISK`** *(from `UNCERTAIN_NEEDS_DATA`)*

## 1. Critique of `prior_verdict`

**GSK-1521498** (`CHEMBL4297383`; `CID:24737629`; `DB12886`; CAS `1007573-18-3` base / `1426543-84-1` phosphate; `WIEDUMBCZQRGSY-UHFFFAOYSA-N`) is a discontinued GSK Phase 2, CNS-penetrant, sub-nM **μ-opioid receptor (MOPr) antagonist/inverse agonist** (`CHEMBL233`, `P35372`).

Re-examining `UNCERTAIN_NEEDS_DATA` exposes **four gaps**:
1. **Stale MD note:** `prior_reason` omits `md_verdict: STABLE_BINDER` (`RMSD 0.661 Å`, `-40.87 kcal/mol`). An overly rigid `0.661 Å` RMSD for a 30-HA biaryl ligand suggests short/restrained sampling or steric jamming.
2. **Selectivity collapse:** Pairing human PET `EC50` (`7.10 ng/mL` = `17.64 nM` total) with MOPr *in vitro* potency (`fpKi 9.64`, `Ki 0.229 nM`; `pKi 9.38`, `Ki 0.417 nM`) implies **`fu,p × Kp,uu,brain ≈ 0.013–0.024`**. At `5–10 mg QD`, `Cu,b ≈ 1.5–2.7 nM` yields **81–87% MOPr RO** vs **1.8–2.7% MAO-B RO** at safinamide-like `Ki = 100 nM`.
3. **Missed tolerability ceiling:** **150 mg SD** (`Cmax 1,439 ng/mL`, `ORA111314`) was **poorly tolerated** (nausea, vomiting, anorexia, fatigue ≤3 d, ↑HR 2–4 h), and **10 mg QD × 10 d** (`PMID:22162534`) impaired attention and reduced pressure pain threshold/tolerance.
4. **FTO nuance:** `US8822518B2` (`WO2008021849`) is **Expired – Fee Related** (term 2027-08-08), aiding MOR-stripping analog design (`US8633175` needs counsel check).

Even at `50–500 nM` reversible MAO-B potency, oral GSK-1521498 fails without intolerable opioid blockade. **Verdict: `DOWNGRADE_RISK`.**

## 2. Novelty, Registry & Patent Cross-Verification

| Source | Query / ID | Result | Assessment |
| :--- | :--- | :--- | :--- |
| ChEMBL | `CHEMBL4297383` / `WIEDUMBCZQRGSY` | **0** bioactivities (sim ≥70% = self) | 0 MAO-B (`CHEMBL2039`), MAO-A (`CHEMBL1951`), hERG (`CHEMBL240`), or CYP data. |
| ChEMBL MoA | `CHEMBL4297383` | `MOPr antagonist` (`CHEMBL233`); `drug_warning: []` | Obesity (Ph2), Alcoholism (Ph1) (`PMID:23147384`, `26141191`). |
| PubMed | `GSK1521498` / CAS / InChIKey | **25** total; **0** MAO/MAO-B | Confirms MAO-B literature novelty. |
| EuropePMC | `GSK1521498` + MAO | **83** total; **7** co-mentions | Reviews/posters (`PMC9305164`, `10795951`, `10327007`, `10909448`); *XML 503*. |
| CT.gov v2 | 6 trials (2008–2014) | All `COMPLETED`, `hasResults=false` | Inactive since 2014. **Erratum:** `NCT01366573` `n=1` vs `n=28` (`PMID:23934621`). |
| Regulatory | FDA / EMA / Orphan | **Unapproved**; no orphan status | Max chronic dosing: **28 d** (`≤5 mg QD`, `NCT01195792`). |
| Patents | `WO2008021849` (`PCT/US2007/075422`) | `US8822518B2` **Expired (fee)**; `US8633175` (2014) | Priority `US 60/821,845` (2006-08-09). `WO2008017594` = unrelated Roche patent. |

## 3. Structural Chemistry, Binding Plausibility & SAR Benchmarks

**SAR / drug-likeness:** `2-aminoindan` isomer of rasagiline lacking a **propargylamine warhead** → any MAO-B inhibition must be **reversible** (needing sustained ≥80% RO). Docked contacts match MAO-B's bipartite `~700 Å³` cavity (`~420` substrate + `~290 Å³` entrance; `P27338`, PDB `2V5Z` 1.6 Å, `1S3E` 1.6 Å, `2V60`/`2V61`/`6FW0`): cage (`CYS172`, `GLN206`, `PHE343`, `TYR398`), gate (`ILE199`, `TYR326`, `LEU171`, `PHE168`, `ILE198`), entrance (`ILE316`). Consensus `-11.948 kcal/mol` (idealized `Kd ≈ 1.75 nM` at 298 K) is likely inflated 2–4 kcal/mol by **polyaromatic lipophilicity** (`cLogP 4.67`, 4 ArRings, `Fsp3 0.167`, `PFI ≈ 7.97`). MD `-40.87 kcal/mol` omits strain/entropy. At `HA=30`, `Ki=100 nM` gives `LE 0.320`, **`LLE 2.33`** (`Ki=10 nM`: `LLE 3.33`, vs target ≥5).

| Compound (`ChEMBL ID`, Phase) | MW | cLogP | PSA | ArRings | QED | hMAO-B (`CHEMBL2039`) | hMOPr (`CHEMBL233`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| **GSK-1521498** (`CHEMBL4297383`, Ph2*) | 402.45 | **4.67** | 53.60 | **4** | 0.51 | **None** (dock `-11.95 kcal/mol`) | **`Ki 0.23–0.42 nM`** |
| Rasagiline (`CHEMBL887`, Ph4) | 171.24 | 1.90 | 12.03 | 1 | 0.67 | `IC50 14.0 nM` (irrev., `k_inact 0.053–0.058 min⁻¹`) | `AC50 > 30,000 nM` |
| Selegiline (`CHEMBL972`, Ph4) | 187.29 | 2.18 | 3.24 | 1 | 0.65 | `IC50 7.0–19.6 nM` (irrev.) | `AC50 > 30,000 nM` |
| Safinamide (`CHEMBL396778`, Ph4) | 302.35 | 2.37 | 64.35 | 2 | 0.83 | `Ki 450 nM`; `IC50 7.67–80.0 nM` (rev.) | 0 records |
| Naltrexone (`CHEMBL19019`, Ph4) | 341.41 | 1.53 | 70.00 | 1 | 0.85 | 0 records | `Ki 0.20 nM` (`pKi 9.70`) |
| Nalmefene (`CHEMBL982`, Ph4) | 339.44 | 2.51 | 52.93 | 1 | 0.81 | 0 records | `Ki 0.44–0.91 nM` |
| Samidorphan (`CHEMBL426084`, Ph4) | 370.45 | 1.25 | 103.86 | 1 | 0.74 | 0 records | `Ki 0.052 nM` |

**CNS MPO** (est. `pKa 8.0`, `cLogD7.4 3.97`): **`3.38/6.0`** (`3.34/6.0` at `pKa 8.5`)—borderline lipophilicity/PPB risk, though PET confirms robust human BBB entry (`PMID:21502953`). *\*Discontinued.*

## 4. Quantitative PK, Free-Concentration Math & Selectivity Window

**Opioid potency** (`PMID:24973897`, `[³⁵S]GTPγS fpKi`): **MOPr `9.64 ± 0.06` (`Ki 0.229 nM`)**; radioligand `pKi 9.38 ± 0.10` (`Ki 0.417 nM`); **DOPr `8.50 ± 0.03` (`Ki 3.16 nM`, 13.8×)**; **KOPr `8.48 ± 0.14` (`Ki 3.31 nM`, 14.5×)**; **NOPr `6.59 ± 0.13` (`Ki 257 nM`, 1,122×)**. Unlike naltrexone (partial agonist at high density), GSK-1521498 is a complete orthosteric MOPr antagonist/inverse agonist (`PMID:24973897`).

**Human PK** (`PMID:21502953`, `21610207`, `22162534`, `23934621`; GSK disclosures `ORA111314`/`NCT00857883`, `NCT00976105`, `115256`/`NCT01366573`): median `Tmax 2–5 h` (1–8 h); `t½ ~20–24 h` (steady state ~7 d); dose-proportional `10–150 mg SD` and slightly >dose-proportional `2–10 mg QD`; capsule AUC modestly < oral solution with slight positive food effect. **Alcohol DDI (`20 mg SD`, `n=28`):** `Cmax 118 ng/mL` alone vs `107 ng/mL` + EtOH `0.5 g/kg`. **Missing public ADME:** `%F`, `CL`, `Vd`, `fu,p`, `Kp,uu`, CYP phenotyping/TDI, P-gp, `hERG IC50`.

**Inferred free-brain factor** *(free-drug hypothesis; NOT directly measured `fu,p`)* from PET `RO50` `EC50 = 7.10 ng/mL = 17.64 nM` total (95% CI `5.96–8.25 ng/mL`; oral `ED50 = 1.50 mg`, `PMID:21502953`):
$$f_{u,p}\times K_{p,uu,\text{brain}} \approx \frac{K_{i,\text{MOPr}}}{\text{EC}_{50,\text{total}}} = \frac{0.229\text{–}0.417\text{ nM}}{17.64\text{ nM}} = 0.013\text{–}0.024\text{ (1.3–2.4\%)}$$

| Regimen (Source) | `Cmax` (ng/mL) | Tot. (nM) | MOPr RO | `Cu,b` (`fk=0.024`) | DOPr RO (`fk=0.02`) | MAO-B RO (`Ki=100 nM`) | MAO-B RO (`Ki=10 nM`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `2 mg QD` Ph2 (`111849`/`111850`) | ~15.4 | 38.3 | 68.4% | 0.92 nM | 19.5% | 0.9% | 8.4% |
| `5 mg QD` Ph2 (`111849`/`111850`) | ~31.0 | 77.0 | **81.4%** | **1.85 nM** | 32.8% | **1.8%** | 15.6% |
| `10 mg QD` Ph1 (`NCT00976105`)* | ~46.0 | 114.3 | **86.6%** | **2.74 nM** | 42.0% | **2.7%** | 21.5% |
| `10 mg SD` Ph1 (`ORA111314`) | 84.1 | 209.0 | 92.2% | 5.02 nM | 56.9% | 4.8% | 33.4% |
| `20 mg SD` DDI (`NCT01366573`) | 118.0 | 293.2 | 94.3% | 7.04 nM | 65.0% | 6.6% | 41.3% |
| `50 mg SD` Ph1 (`ORA111314`) | 385.8 | 958.6 | 98.2% | 23.0 nM | 85.8% | 18.7% | 69.7% |
| `100 mg SD` max tol. (`ORA111314`) | 722.4 | 1,795.0 | **99.0%** | 43.1 nM | **91.9%** | 30.1% | 81.2% |
| **`150 mg SD` POORLY TOL.** | **1,439.0** | **3,575.6** | **99.5%** | 85.8 nM | **95.8%** | 46.2% | 89.6% |

*\*Attention impairment + reduced pain threshold/tolerance observed at `10 mg QD` (`PMID:22162534`).*

**Total plasma required for MAO-B `RO50` / `RO80` (`fk = 0.024`; sensitivity `0.013–0.10`):**
- `Ki = 450 nM` (safinamide): `RO50 = 7,546 ng/mL` (**10.4×** 100 mg ceiling; `1,811–13,931 ng/mL`), `RO80 = 30,184 ng/mL` (**41.8×**).
- `Ki = 100 nM`: `RO50 = 1,677 ng/mL` (**2.3×** 100 mg ceiling; `402–3,096 ng/mL`), `RO80 = 6,708 ng/mL` (**9.3×**).
- `Ki = 10 nM`: `RO50 = 168 ng/mL` (`3.6×` 10 mg QD), `RO80 = 671 ng/mL` (**0.93×** 100 mg ceiling; ~99% MOPr + ~91% DOPr/KOPr).

Viable oral repurposing thus demands **`Ki ≤ 1–5 nM`** *and* acceptance of chronic `>80%` MOPr inverse agonism.

## 5. Chronic vs Pulse Safety & Formulation Workarounds

- **Chronic (>28 d) gap:** Zero human safety data past 28 d (`≤5 mg QD`, `n=21/arm`, `PMID:23147384`). Phase 2 showed no LFT, ECG, BP, pulse, or overt dysphoria signals vs placebo—yet missed weight, fat-mass, and binge-score endpoints. Also note `NCT01738867` (`10 mg QD × 5 d`, `n=56`, `PMID:27109624`).
- **On-target aging hazards:** Chronic `>80%` MOPr blockade risks **hyperalgesia / reduced pain tolerance** (`PMID:22162534`), **complete blockade of perioperative/emergency opioid analgesia**, **suppressed food intake/anorexia** in frail elderly (emesis/anorexia/fatigue/↑HR at `150 mg SD`), **mild CNS/alertness interaction with alcohol** (`PMID:23934621`), and `14×`-adjacent DOPr/KOPr blockade at elevated doses.
- **DILI / hERG / CYP:** No clinical DILI or QTc signal in `n≈275` short-term subjects, **but `hERG IC50`, TQT, and CYP phenotyping/TDI are unpublished** for a flat polyaromatic amine (`4 ArRings`, `cLogP 4.67`, `PFI 7.97`). HR rose 2–4 h post-`150 mg SD` (`ORA111314`).
- **Formulation:** **Not a viable workaround.** Oral absorption and `t½` (`20–24 h`) are already adequate; the barrier is **intrinsic PD selectivity (MOPr >> putative MAO-B)**, solvable only by medicinal-chemistry redesign.

## 6. Risk Matrix

| Dimension | Finding | Severity | Evidence |
| :--- | :--- | :---: | :--- |
| **Target Validation** | **0** MAO-B IC50/Ki records; reversible-only 2-aminoindan (no propargyl warhead); rigid `0.661 Å` MD & lipophile-biased docking (`-11.95 kcal/mol`). | **HIGH** | `CHEMBL4297383` (0 acts); PubMed 0 hits; `PDB:2V5Z`/`1S3E` |
| **PK / Selectivity Window** | `fk≈0.013–0.024`. At `5–10 mg QD` (`81–87%` MOPr RO), `Ki=100 nM` MAO-B RO = **`1.8–2.7%`**; `RO50` needs **`2.3–10.4×` 100 mg ceiling**. | **CRITICAL** | `PMID:21502953`; `PMID:24973897`; `ORA111314` |
| **On-Target MOR Liability** | Reduced pain tolerance + attention deficit at `10 mg QD`; emergency analgesia blockade; emesis/anorexia/fatigue/↑HR at `150 mg SD`. | **HIGH** | `PMID:22162534`; `PMID:23934621`; `ORA111314` |
| **ADME / hERG / DILI Gaps** | No public `%F`, `fu,p`, `Kp,uu`, CYP, P-gp, `hERG IC50`, or TQT; high-risk chemotype (`cLogP 4.67`, 4 ArRings, `PFI 7.97`). Clean ≤28 d labs. | **MEDIUM-HIGH** | `CHEMBL4297383`; `PMID:23147384`; `PMID:21610207` |
| **Clinical Maturity** | Unapproved, discontinued Phase 2 (`hasResults=false`; last trial 2014); max chronic data = **28 days** (`≤5 mg QD`). | **HIGH** | `NCT00857883`–`NCT01738867` (6 trials) |
| **IP / FTO** | `US8822518B2` **Expired – Fee Related** (`WO2008021849`, term 2027-08-08); verify `US8633175` via counsel. | **LOW-MEDIUM** | Google Patents (`US8822518B2`, `US8633175`) |

## 7. Actionable Decision Gate

1. **Do NOT advance oral GSK-1521498** ahead of approved Phase 4 MAO-B inhibitors (`CHEMBL887` rasagiline, `CHEMBL972` selegiline, `CHEMBL396778` safinamide).
2. **Optional cheap kill-switch:** Test recombinant **hMAO-B / hMAO-A** (Amplex Red) at `100 nM` and `1 µM` ± pre-incubation (safinamide/rasagiline controls). **Kill if `<50%` inhibition at `100 nM` (or reversible `Ki > 5 nM`).**
3. **Scaffold-only pivot:** Only if `Ki ≤ 50 nM`, leverage expired `US8822518B2` solely to strip MOPr affinity (`>100×` inversion) and reduce `cLogP`/ArRings toward `LLE ≥ 5`.