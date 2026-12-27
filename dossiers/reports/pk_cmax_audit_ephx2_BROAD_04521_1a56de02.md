<!-- task_key=pk_cmax_audit:ephx2_BROAD_04521 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-pro) -->

# Clinical PK & Target-Engagement Audit: Tulrampator (`ephx2_BROAD_04521`)

- **Candidate:** Tulrampator (INN) | `BROAD_04521` | Aliases: `S-47445`, `S47445`, `CX-1632`, `CX1632` *(not `CX1739`; `NCT02735629` excluded)*
- **IDs:** PubChem `CID:24857397` | `CHEMBL1276826` | CAS `1038984-31-4` | UNII `7633T9D4LN` | InChIKey `JHCFQXNWYDLBOG-UHFFFAOYSA-N` | DrugBank xref `DB16344` (HTTP 403) | `DTXSID701110122`
- **Physicochem:** `C20H17FN4O3` | MW `380.38 g/mol` (PubChem `380.4`) | `XLogP 3.5`, `ALogP 2.13` | `TPSA 74.6 Å²` (ChEMBL `77.32 Å²`) | `HBD 0`, `HBA 6`, `RotB 4`, `QED 0.69` | SMILES: `O=C1c2cc3nnn(CCc4cccc(F)c4)c(=O)c3cc2OCN1C1CC1`
- **Assigned Target:** Soluble epoxide hydrolase (`EPHX2`/sEH; UniProt `P34913`, `CHEMBL2409`) | Docking: `-11.467 kcal/mol` (`STABLE_BINDER`)
- **Known Pharmacology & Status:** Selective high-impact AMPA receptor PAM (Cortex/RespireRx & Servier; global rights acquired by Servier in 2011 post-Phase 1, SEC CIK `0000849636` 8-K 2011-10-06 & 10-K 2012-03-30). Phase 2 completed/discontinued in AD & MDD; **never approved**.
- **Verdict:** **`PK_LOW_EXPOSURE`**

## 1. Key Findings & Data Gaps

Multi-source verification (OpenFDA, DailyMed, RxNorm, PubMed [14 hits], EuropePMC [46 hits], PMC full texts, ChEMBL, PubChem, ClinicalTrials.gov v2, EMA EUCTR results, SEC EDGAR) establishes:

1. **No FDA/EMA label & undisclosed human PK:** OpenFDA (404), DailyMed (0 SPLs), and RxNorm (empty) contain no label. Despite Phase 1 completion (2011) and an elderly fMRI/CSF abstract (`Ciuciu et al., J Prev Alzheimers Dis 2016;3:S274–S275`), **no human `%F`, `Cmax`, `AUC`, `t1/2`, `Tmax`, `CL/F`, `fu`, food-effect ratio, CYP/UGT phenotyping, or quantitative CSF concentration is publicly disclosed**.
2. **Low preclinical exposure & short `t1/2`:** Repeat-dose mouse blood PK at the active dose (`0.3 mg/kg p.o.`, d10; `PMID:29167913` / `PMC5847048`) gives `Cmax = 10.2 ng/mL` (`26.82 nM`), `AUClast = 32.1 ng·h/mL` (`84.39 nM·h`), `Tmax = 1.5 h`, `t1/2z = 2.09 h`, implying high apparent blood clearance (`CL/F ≤ 9.35 L/h/kg` ≈ `156 mL/min/kg`, above mouse hepatic blood flow ~`90 mL/min/kg`).
3. **Indirect clinical DDI flags:** Both Phase 2 protocols added late-2016 substantial amendments restricting **BCRP (ABCG2) substrates** (AD `10 Nov 2016`; MDD `07 Dec 2016`), and the MDD protocol contraindicated **fluvoxamine** (strong CYP1A2/CYP2C19 inhibitor).
4. **Zero `EPHX2` potency data:** `CHEMBL2409`, PubChem BioAssay, and EuropePMC show **0** sEH assays for tulrampator. Verified potency is AMPAR-PAM (`EC50 = 0.7–7.1 µM`, `EC2X = 1.53–4.77 µM`, `PMID:28886144`; `AID:536780` `EC2 = 0.1 µM`, `PMID:20839777`).

## 2. Pharmacokinetic & ADME Parameter Table

| Parameter | Human (Verified) | Preclinical (Measured / Reported) | Source / Note |
| :--- | :--- | :--- | :--- |
| **Oral dose & regimen** | **5, 15, 50 mg QD** (AD); **15, 50 mg QD** (MDD); tablet **during breakfast w/ water** | `0.03–10 mg/kg p.o.` (rodent AD/mood); `3 mg/kg/d i.p.` (PD rat) | EUCTR `2014-001519-38`, `2015-003867-13`; `PMID:29167913`, `PMID:40730592` |
| **Bioavailability (`%F`)** | **Not disclosed** | **Not disclosed for tulrampator** *(see analog warning below)* | `CHEMBL1921784` analogs non-transferable |
| **Food effect** | **Not disclosed** *(dosed fed in Phase 2)* | Not disclosed | EUCTR protocols |
| **Total `Cmax`** | **Not disclosed** *(50 mg HED: ~`787 nM`; linear: ~`64 nM`)* | Mouse blood `0.3 mg/kg p.o.` d10: **`10.2 ng/mL` (`26.82 nM`, CV 13.7%)**; +donepezil `1 mg/kg`: `8.46 ng/mL` (`22.24 nM`, CV 20.8%) | `PMID:29167913` (Table 4; LOQ `1 ng/mL` = `2.63 nM`) |
| **Protein binding (`fu`)** | **Not disclosed** | Not disclosed *(neutral, `XLogP 3.5`; illustrative `fu = 0.01–0.10`)* | Sensitivity range only |
| **Unbound `Cmax,u`** | **Not disclosed** *(50 mg HED: `7.9–78.7 nM` at `fu 0.01–0.10`)* | Mouse blood (`fu = 0.05`, *illustr.*): `26.82 × 0.05 = 1.34 nM` | `Cmax,u = Cmax,total × fu` |
| **`AUC`** | **Not disclosed** | Mouse blood `AUClast`: **`32.1 ng·h/mL` (`84.39 nM·h`, CV 7.8%)**; +donepezil: `32.6 ng·h/mL` (`85.70 nM·h`) | `PMID:29167913` (Table 4) |
| **`Tmax` / `t1/2`** | **Not disclosed** | `Tmax = 1.5 h` (`1–4 h`); `t1/2z = 2.09 h` (CV 32%; +donepezil `3.58 h`, CV 67%) | `PMID:29167913` |
| **Apparent `CL/F`** | **Not disclosed** | Derived upper bound: **`≤ 9.35 L/h/kg` (`155.8 mL/min/kg`)** | `300,000 ng/kg ÷ 32.1 ng·h/mL` (`AUClast`, blood) |
| **CYP / UGT / Transporters** | **Not disclosed**; *flags:* **BCRP substrates** restricted/forbidden; **fluvoxamine** contraindicated | No mouse PK DDI with donepezil `1 mg/kg` | EUCTR amendments (`Nov–Dec 2016`); `PMID:29167913` |
| **BBB / CSF / Brain** | **Qualitative human BBB confirmed** (CSF detected + fMRI/Glu MRS); **quantitative `C_CSF`/`Kp,uu` undisclosed** | Rodent cerebral total `Cmax` at `0.3 mg/kg p.o.`: **`0.1–0.2 µM` (`100–200 nM`)** (~`3.7–7.5×` total brain:blood) | `PMID:31297437` (CTAD 2016); `PMID:28886144` (`PMC5590943`) |

*Analog Caution (`PMID:22056742` / `CHEMBL1921784`):* Benzobistriazinones `CHEMBL1922315` (`ALogP -0.52`, `PSA 139.2 Å²`, rat `F = 100%`, `t1/2` rat `1.7 h` / dog `3.0 h` / cyno `9.5 h`) and `CHEMBL1922316` (`ALogP 0.08`, `PSA 126.3 Å²`, rat `F = 100%`, `t1/2` rat `1.6 h` / dog `4.8 h`) are far more polar than tulrampator (`ALogP 2.13`, `PSA 77.3 Å²`; nearest ChEMBL neighbor `CHEMBL1835471`, Tanimoto `71.6%`). Given mouse `CL/F ≤ 9.35 L/h/kg`, do **not** assume `F = 100%` for tulrampator.

## 3. Free-Concentration Math & Target Engagement

- **Mouse PK (`MW 380.38 g/mol`):** `10.2 / 380.38 × 1000 = 26.82 nM`; `AUClast = 32.1 / 380.38 × 1000 = 84.39 nM·h`.
- **Illustrative human `50 mg QD` scaling (70 kg = `0.714 mg/kg`, unverified):**
  - *Scenario A (linear mg/kg, `2.38×`):* `Cmax,total = 63.85 nM` → `Cmax,u = 63.85 × 0.05 = 3.19 nM` (`0.64–6.39 nM` for `fu = 0.01–0.10`).
  - *Scenario B (BSA/HED, `Km 3/37`, mouse HED `0.02432 mg/kg` = `1.70 mg/70 kg`, `29.37×`):* `Cmax,total = 787.4 nM` (`5 mg`: `78.7 nM`; `15 mg`: `236.2 nM`) → `Cmax,u = 787.4 × 0.05 = 39.37 nM` (`7.87–78.74 nM` for `fu = 0.01–0.10`).

| Scenario | `C` (nM) | `/ 100 nM` | `/ 1 µM` | `/ 10 µM` |
| :--- | :---: | :---: | :---: | :---: |
| Mouse blood total (`0.3 mg/kg p.o.`, **measured**) | 26.82 | 0.27× | 0.027× | 0.0027× |
| Mouse blood `Cmax,u` (`fu = 0.05`, *illustr.*) | 1.34 | 0.013× | 0.0013× | 0.00013× |
| Rodent brain total (`0.3 mg/kg p.o.`, *reported*) | 100–200 | 1.0–2.0× | 0.10–0.20× | 0.01–0.02× |
| Human `50 mg` Scen. A total (*linear, unverified*) | 63.85 | 0.64× | 0.064× | 0.0064× |
| Human `50 mg` Scen. A `Cmax,u` (`fu = 0.05`) | 3.19 | 0.032× | 0.0032× | 0.00032× |
| Human `50 mg` Scen. B total (*HED, unverified*) | 787.4 | 7.87× | 0.79× | 0.079× |
| Human `50 mg` Scen. B `Cmax,u` (`fu = 0.01`) | 7.87 | 0.079× | 0.0079× | 0.00079× |
| Human `50 mg` Scen. B `Cmax,u` (`fu = 0.05`) | **39.37** | **0.39×** | **0.039×** | **0.0039×** |
| Human `50 mg` Scen. B `Cmax,u` (`fu = 0.10`) | 78.74 | 0.79× | 0.079× | 0.0079× |

**`EPHX2` Benchmark Context (`CHEMBL2409`):** Validated human sEH inhibitors achieve sub-nM to low-nM potency: `GSK2256294` (`CHEMBL3818875`, Phase 2, `IC50 0.027–110.0 nM`), `EC5026` (`CHEMBL4752759`, `Ki <0.05 nM`, `IC50 0.4 nM`), and `AR9281` (`CHEMBL436774`, Phase 2, `IC50 7.0–57.0 nM`). Tulrampator shows `Ki >10 µM` across >100 CEREP targets (`PMID:28886144`) and zero experimental `EPHX2` data.

## 4. Clinical Trials (Aging / CNS) & Safety

| Registry IDs (`Protocol`) | Phase / Population / Regimen | Efficacy Outcome | Safety Profile |
| :--- | :--- | :--- | :--- |
| **`NCT02626572`** / EudraCT `2014-001519-38` (`CL2-47445-011`) | Phase 2, mild-mod. **AD** + depressive sx (55–85 yr, mean `71.7±7.3`, ≥65 yr `n=420`); **5, 15, 50 mg QD** PO w/ breakfast (24 wk + opt. 28 wk donepezil) | `n=520` (FAS `518`). **Ended prematurely** (20 Sep 2017; AD discontinued). ADAS-Cog11 Δ vs pbo: 5 mg `-0.47`, 15 mg `-0.90` (`P=0.290`), 50 mg `-0.34` (NS). Post hoc NPI 5 mg `-2.55` (`P=0.023`). | **0 seizures**. W0–W24 SAEs (`PMID:31297437`): `5.6%` (22/391) vs `5.4%` (7/129); EUCTR W0–W24: `3.10%`, `8.46%`, `3.79%` vs `4.65%` pbo; W0–W52 deaths: 0, 1, 2 vs 3 pbo. No QT/ECG/BP/lab signal. |
| **`NCT02805439`** / EudraCT `2015-003867-13` (`CL2-47445-014`) | Phase 2, **MDD** inadequate SSRI response (18–65 yr, mean ~46–47 yr, ≥65 yr `n=7`); **15, 50 mg QD** PO w/ breakfast, SPCD 2×4 wk + SSRI (no fluvoxamine) | `n=400` (CT.gov) / `414` W0–W4 (EUCTR; RFAS `227`). **Negative** (06 Apr 2017). Weighted HAM-D17 vs pbo: 15 mg `+0.63` (`-0.27–1.53`, 1-sided Holm `p=1`); 50 mg `+0.66` (`-0.24–1.57`, `p=1`). | **0 deaths, 0 seizures**. W0–W8 SAEs: 0/70 (15 mg), 0/66 (50 mg), 2/127 (`1.57%`) pbo; W4–W8: 1/74 (`1.35%`) vs 1/116 (`0.86%`) pbo. Somnolence/dizziness ≤`3.0%`. |

- **Aging/longevity/inflammation gap:** No longevity, frailty, or systemic inflammation trials exist.
- **Safety conclusion:** Well tolerated up to `50 mg QD` for 24–52 weeks (rodent Irwin clean to `100 mg/kg p.o.`, no convulsions to `1,000 mg/kg`, `PMID:28886144`) — **not `PK_SAFETY_BLOCK`**. Note residual BCRP-substrate and fluvoxamine protocol restrictions, eGFR amendment (`05 Feb 2015`), and theoretical high-impact AMPAR-PAM pro-convulsant dose ceiling above `50 mg/day`.

## 5. Patents, Preclinical Literature & Verdict

PubChem links `74` patents for `CID:24857397` (`44` US/WO/EP, e.g., `EP-2144506-B1`, `US-20100137295-A1`, `US-20170027949-A1`, `US-11186567-B2`). Aging/neuroplasticity studies (`PMID:28442348`, `PMID:28603025`, `PMID:28769796`, `PMID:29167913`, `PMID:40730592`, preprint `DOI:10.64898/2026.08.04.742773`) show rodent AMPAR efficacy at `0.1–10 mg/kg`, yet clinical efficacy failed in both AD and MDD Phase 2 trials.

**Final Verdict — `PK_LOW_EXPOSURE`:** No clinical toxicity block (`PK_SAFETY_BLOCK`) exists, and neither chronic (`PK_REACHABLE_CHRONIC`) nor reliably suprathreshold transient (`PK_PULSE_ONLY`) free-drug coverage is supported. Human PK is undisclosed, measured mouse active-dose blood exposure is low (`26.82 nM` total, `t1/2 = 2.09 h`, high implied `CL/F`), and even generous HED-scaled human `50 mg QD` `Cmax,u` (`7.9–78.7 nM` for `fu 0.01–0.10`) falls below `100 nM` (`0.08–0.79×`) and orders of magnitude below `1–10 µM`. Combined with zero experimental `EPHX2` activity and BCRP/fluvoxamine protocol flags, **`PK_LOW_EXPOSURE`** is the strictly evidenced classification.