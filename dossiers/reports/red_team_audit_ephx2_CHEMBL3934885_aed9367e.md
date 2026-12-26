<!-- task_key=red_team_audit:ephx2_CHEMBL3934885 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Red-Team Audit: Friluglanstat (`NS-580`, `CHEMBL3934885`) → sEH (`EPHX2`, `CHEMBL2409`)

- **Task / Queue:** `red_team_audit:ephx2_CHEMBL3934885` (`tier_d_uncertain_resolution`)
- **Verdict:** **`DOWNGRADE_RISK`** (replaces `UNCERTAIN_NEEDS_DATA`)
- **Identity:** Friluglanstat (INN), `NS-580`/`NS580`, CAS `1422203-86-8`, InChIKey `ZPONWJXTHMDOSV-UHFFFAOYSA-N`, `C25H20ClF3N4O3` (Nippon Shinyaku; `US-9216968-B2`, `US-9732066-B2`, `WO2021132472`).
- **SMILES:** `COCc1nc2c(C(=O)Nc3cccc(Cl)c3C)cc(NC(=O)c3ccccc3C(F)(F)F)cc2[nH]1`

## 1. Challenge to `prior_verdict`

Pre-fetch queried only `FRILUGLANSTAT`, returning `clinical_trials_count: 0` and empty PubMed sets. Querying **`NS-580`** exposes decisive clinical and developability liabilities beyond missing `EPHX2` potency and human PK:

1. **Suspended Phase 2 program:** Five trials exist (`NCT06670898` + 4 jRCT studies). Both Phase 2 trials—`jRCT2031210685` (endometriosis, `N=372`, 50/100/150 mg BID) and `jRCT2031230134` (CP/CPPS, `N=150`)—were **temporarily suspended** pending review of **long-term non-clinical animal data** and risk-benefit reassessment (preparations to resume later noted; underlying finding undisclosed).
2. **DILI Rule-of-Two hit:** Actual Phase 2 doses (**100–300 mg/day**) plus **`ALogP = 6.19`** trigger Chen's Rule of Two (`≥100 mg/day` + `logP ≥ 3`; `PMID:27302180`).
3. **Inferior drug-likeness vs clinical sEH leads:** Two Lipinski Ro5 violations (`MW 516.91`, `ALogP 6.19`), `Fsp3 0.16`, `4` aromatic rings, `QED 0.28`, and GSK `4/400` failure—starkly worse than `GSK2256294` (`CHEMBL3818875`) and `EC5026` (`CHEMBL4752759`).
4. **Unvalidated pose:** Zero of `251` ChEMBL analogs (`sim ≥ 40%`) have `CHEMBL2409` data. Although docking (`-11.921 kcal/mol`), MD (`0.92 Å` RMSD, `-46.68 kcal/mol`), and novelty (`max_tanimoto 0.1932`) are strong, the contact list omits canonical oxyanion-hole H-bond donors **`Tyr383`/`Tyr466`** (UniProt `P34913`).

## 2. Literature, Biology & FTO

- **Direct publications:** **0 PubMed/EuropePMC hits** for `friluglanstat`, `NS-580`, `ZPONWJXTHMDOSV`, or `1422203-86-8`. ChEMBL records come solely from patents `CHEMBL3886430` (`US-9216968-B2`, 2015) and `CHEMBL5726328` (`US-9732066-B2`, 2017).
- **Primary `mPGES-1` (`CHEMBL5658`):** `IC50 = 6.6 nM` (`pIC50 8.18`, `LE 0.311 kcal/mol/HA`, poor `LipE 1.99`; CHO-K1 microsomes, `1 µM PGH2`, `4°C`, Cisbio `#62P2APEC`; assays `CHEMBL3887736`, `CHEMBL5732492`; `kon`/`k_off` `null`).
- **Dual `mPGES-1/sEH` upside:** `mPGES-1` blockade lowers age-elevated `PGE2` (linked to myeloid EP2 metabolic suppression and cognitive aging; `PMID:33473210`) while **shunting `PGH2` to vasoprotective `PGI2`** (`PMID:26351780`, `PMID:38291895`, `PMID:41444375`). `sEH` blockade stabilizes EpFAs/EETs, reducing colon senescence/ER stress (`PMID:36901999`) and AD neuroinflammation (`PMID:33298560`). Dual `mPGES-1/sEH` scaffolds are validated at low-µM potency in 2025 (`PMID:39692230`, `PMID:40010271`).
- **Species trap:** Human mPGES-1 gatekeepers (`Thr131`/`Leu135`/`Ala138`) vs rodent (`Val131`/`Phe135`/`Phe138`) abolish rodent potency for many inhibitors (`PMID:20605783`); mouse testing requires confirming ortholog IC50 or humanized `Ptges` mice (`PMID:41444375`).
- **FTO:** `US-9216968-B2` (priority `JP 2011-179134`, `PCT/JP2012/070902`, filed Aug 17, 2012) and continuation `US-9732066-B2` carry base expiry **~Aug 17, 2032** (ex-PTA/PTE); `WO2021132472` covers CP/CPPS. Nippon Shinyaku retains control (Aquelys licensed `NS-025`, *not* `NS-580`).

## 3. Clinical Trial Audit

| Trial ID | Phase / Pop. | Design / Dose | Status |
| :--- | :--- | :--- | :--- |
| `NCT06670898` (`NS580-P1-06`) | Ph 1, UK (`N=8` males) | `[14C]-NS-580` **oral suspension** AME; PK **28 d**, total `14C` **56 d** | Completed `2024-01-18`; `hasResults: false` |
| `jRCT2071220011` (`NS580-P1-05`) | Ph 1, JP healthy | Clinical pharmacology | Completed; unpublished |
| `jRCT2071220031` (`NS580-P1-04`) | Ph 1, JP males | Drug-drug interaction (DDI) | Completed; drug/ratios unpublished |
| `jRCT2031210685` | Late Ph 2 (`N=372` F) | Endometriosis; **50/100/150 mg BID** (`100–300 mg/d`), 24 wk | **Temporarily suspended** (non-clinical hold) |
| `jRCT2031230134` (`NS580C-P2-01`) | Early Ph 2 (`N=150` M) | CP/CPPS exploratory RCT (from `2023-06-01`) | **Temporarily suspended** (same hold) |

*PK inference:* Oral suspension + 28–56 d AME sampling reflects dissolution-limited absorption and likely **prolonged `t1/2` / high `Vd`** expected at `ALogP 6.19`.

## 4. Benchmark, SAR & Pocket Audit

| Metric | **Friluglanstat** (`CHEMBL3934885`) | `GSK2256294` (`CHEMBL3818875`) | `EC5026` (`CHEMBL4752759`) | `AR9281` (`CHEMBL436774`) |
| :--- | :--- | :--- | :--- | :--- |
| Potency (`CHEMBL2409` / `5658`) | mPGES-1 `6.6 nM`; sEH **unknown** | sEH `0.027 nM` (range to `110 nM`) | sEH `Ki <0.05 nM`, `IC50 0.4 nM` | sEH `7.0–57.0 nM` |
| MW / `ALogP` / TPSA (Å²) | **516.91 / 6.19** / 96.11 | 447.47 / 3.40 / 115.62 | 405.39 / 3.88 / 70.67 | 319.45 / 2.27 / 61.44 |
| HBD/HBA / `Fsp3` / Ro5 Viol. | 3/4 / **0.16** / **2** | 3/7 / — / **0** | 2/3 / — / **0** | 2/2 / — / **0** |
| QED / Dose / Human `t1/2` | **0.28** / `50–150 mg BID` / **N/A** | 0.62 / `2–20 mg QD` / `25–43 h` | 0.73 / `2–24 mg QD` / `41.8–59.1 h` | 0.82 / Ph 2 / — |
| Human `Cmax,tot` (approx.) | **unpublished** | `538–556 ng/mL` (`1.20–1.24 µM`, 10 mg)* | `82.7/220/301 ng/mL` (`204/543/743 nM`, 8–24 mg)* | — |

*\*Sources: `PMID:26620151` + GSK Ph 1 summary; `PMID:39300734` (`PMC11413051`).*

- **SAR (`n=251`, sim ≥40%, `0` `CHEMBL2409` hits):** `CHEMBL3946870` (`86.8%`, `5.0 nM`), `CHEMBL3956261` (`84.3%`, `2.6 nM`), `CHEMBL3979324` (`81.2%`, `0.4 nM`, `ALogP 7.64`), `CHEMBL3944010` (`88.4%`, `71.3 nM`), and `CHEMBL3342696` (`86.8%`, `0.1–1.2 nM`, `Ki 0.1 nM`, `ALogP 6.85`; linked `PMID:25260492`). Lipophilicity dominates potency (`LipE` `1.99`).
- **sEH pocket (PDB `3I28` 1.95 Å, `5ALU` 1.87 Å, `3ANS` 1.98 Å, `4OD0` 2.92 Å):** Contacts include nucleophile `Asp335`, catalytic `Asp496`, and tunnel residues (`Phe267`, `Phe381`, `Leu408`, `Leu417`, `Leu499`, `Met339`, `Met419`, `Gln384`), but **lack reported `Tyr383`/`Tyr466` oxyanion-hole H-bonds** essential to canonical transition-state mimics—elevating false-positive risk for a rigid, lipophilic bis-amide.

## 5. Free-Drug Exposure Math (`Cmax,u` vs Potency)

Human `%F`, `fu`, and `Cmax` are **unpublished**. Anchoring against `EC5026` (`ALogP 3.88`, rat PPB `96.24–96.38%`, `fu ≈ 0.037`; `PMID:37847987` → illustrative `Cmax,u` `7.5–27.5 nM` at 8–24 mg, `19–69× IC50 0.4 nM`), friluglanstat (`ALogP 6.19`, `+2.31` log units higher) is plausibly **`fu = 0.0005–0.01`** (*illustrative scenario*):

| Assumed `Cmax,tot` | `fu=0.0005` | `fu=0.001` | `fu=0.005` | `fu=0.01` | `mPGES-1` Ratio (`fu=0.005`) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `500 ng/mL` (`967 nM`) | `0.48 nM` | `0.97 nM` | `4.84 nM` | `9.67 nM` | `0.73× IC50` |
| `1,000 ng/mL` (`1,935 nM`) | `0.97 nM` | `1.93 nM` | `9.67 nM` | `19.35 nM` | `1.47× IC50` |
| `2,500 ng/mL` (`4,836 nM`) | `2.42 nM` | `4.84 nM` | `24.18 nM` | `48.36 nM` | `3.66× IC50` |
| `5,000 ng/mL` (`9,673 nM`) | `4.84 nM` | `9.67 nM` | `48.36 nM` | `96.73 nM` | `7.33× IC50` |

**Implication:** 90% `mPGES-1` inhibition (`9× IC50`) requires `Cmax,u ≈ 59.4 nM`. Dual sEH engagement is only achievable if wet-lab `EPHX2 IC50` is **≤ `50 nM` (ideally ≤ `10 nM`)**; at `≥500 nM` (`LipE ≤ 0.11`, `≥76×` weaker), `mPGES-1` saturates and DILI/off-target risk escalates before sEH engages.

## 6. Chronic Safety, BBB, Formulation & Rescue Plan

- **DILI & Structural Alerts:** `100–300 mg/day` + `ALogP 6.19` triggers the Rule of Two (`PMID:27302180`). While Eli Lilly's `LY3023703` (`10× ULN ALT` at 30 mg; `PMID:26351780`) and `LY3031207` failed via **2-aminoimidazole** bioactivation (`PMID:29425457`)—absent here—friluglanstat's C7 anilide can liberate **`3-chloro-2-methylaniline` (`CAS 87-60-5`)**, a chlorinated *o*-toluidine causing **methemoglobinemia** (rat `LD50 ~754 mg/kg`; Ames-negative in standard screens, not IARC/NTP-listed), alongside a `5-amino-2-(methoxymethyl)benzimidazole` core needing reactive-metabolite/GSH-trapping tests.
- **CV/GI/Renal, hERG, CYP & BBB:** `PGI2` shunting mitigates coxib thrombotic risk (`PMID:38291895`, `PMID:41444375`), but chronic `PGE2` loss warrants renal/reproductive monitoring. `ALogP 6.19` + `4` aromatic rings elevates **hERG/QT, CYP2C9/2C19/3A4 inhibition, and phospholipidosis** risks (`jRCT2071220031` DDI unposted). `TPSA 96.11 Å²`, `HBD 3`, `MW 516.9`, and high PPB predict poor unbound CNS exposure (`Kp,uu ≪ 0.3`).
- **Formulation:** Amorphous solid dispersion (HPMCAS/PVP-VA), lipid SEDDS/SNEDDS, or nanocrystals can address solubility-limited `%F` (aligned with `NCT06670898`'s suspension), but **cannot** fix `fu`-driven dose burden, DILI risk, or low `Kp,uu`.
- **Gated Rescue Protocol:** (1) Measure recombinant `hsEH`/`mPGES-1` `IC50`/`Ki` (**kill if `EPHX2 IC50 > 100 nM`** or `>15×` weaker) + confirm `Tyr383/Tyr466` binding (SPR/X-ray); (2) Run hWB, dialysis `fu`, MDR1/BCRP efflux, hERG, CYP/TDI, and hepatocyte GSH-trapping (track `CAS 87-60-5`); (3) Wait for `NCT06670898` results and sponsor disclosure of the **non-clinical hold** before in vivo longevity work.

## 7. Risk Matrix

| Dimension | Finding | Severity | Evidence |
| :--- | :--- | :---: | :--- |
| **Clinical Hold / Chronic Tox** | Both Ph 2 trials suspended on long-term animal data; lesion undisclosed | **HIGH** | `jRCT2031210685`, `jRCT2031230134` |
| **EPHX2 Validation** | `0/251` analogs tested on `CHEMBL2409`; `Tyr383/Tyr466` omitted | **HIGH** | ChEMBL API; PDB `3I28`, `5ALU`, `P34913` |
| **DILI / Rule of Two** | `100–300 mg/d` + `ALogP 6.19`; class DILI precedent (`LY3023703`) | **HIGH** | `PMID:27302180`, `29425457`, `26351780` |
| **PK / Free-Drug Window** | No human `%F`, `Cmax`, `fu`, `t1/2`; 28–56 d AME; est. `fu ≤ 0.01` | **HIGH** | `NCT06670898`; `PMID:37847987` |
| **Developability & Alerts** | `MW 516.9`, `2` Ro5 viol., `Fsp3 0.16`, `QED 0.28`, `3-Cl-2-Me`-anilide | **HIGH** | `CHEMBL3934885`; `CAS 87-60-5` |
| **CNS / BBB Exposure** | `TPSA 96.1 Å²`, `HBD 3`, high PPB → low `Kp,uu` expected | **MEDIUM** | ChEMBL descriptors |
| **Species Translation** | Human `Thr131` vs rodent `Val131` mPGES-1 gatekeeper shift | **MEDIUM** | `PMID:20605783` |
| **IP / Repurposing FTO** | Sponsor-held patents expire ~2032 (`+ WO2021132472`) | **MEDIUM** | `US-9216968-B2`, `US-9732066-B2` |
| **Aging Target Synergy** | `PGE2↓`/`PGI2↑` + `sEH↓` attractive *if* dual nM potency confirmed | **LOW (Upside)** | `PMID:33473210`, `36901999`, `33298560`, `39692230` |