<!-- task_key=pk_cmax_audit:ephx2_CHEMBL3304244 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-pro) -->

# Tier 10 Clinical PK & Cmax,u Audit: LY-2940094 (`CHEMBL3304244`) vs. EPHX2 (sEH)

## 1. Executive Summary & Verdict

| Field | Value |
| :--- | :--- |
| **Candidate / Target** | `ephx2_CHEMBL3304244` — Soluble epoxide hydrolase (`sEH` / `EPHX2`, UniProt `P34913`, `CHEMBL2409`) |
| **Compound & Aliases** | LY-2940094 (`BTRX-246040`, cmpd 36; CAS `1307245-86-8`, UNII `4I67US2V8Q`, DrugBank `DB16048`, CID `52914971`) |
| **ChEMBL Structure Note** | `CHEMBL3304244` (`max_phase = 2.0`, 0 linked assays); duplicate `CHEMBL3236487` (`parent_chembl_id = CHEMBL3304244`) holds 14 bioactivities (`CHEMBL3232979`, `PMID:24678969`) |
| **In Silico / Target Data** | Docking `-11.143 kcal/mol` · MD `STABLE_BINDER` · Experimental `EPHX2` (`CHEMBL2409`) records: **0** |
| **Primary Known Target** | Pure NOP (`OPRL1`, `CHEMBL2014`) antagonist (`Ki = 0.105 nM`, `Kb = 0.166 nM`, `>3,570–4,000×` vs. MOR/KOR/DOR) |
| **Human Oral Regimen** | `40 mg QD PO` (Ph2 MDD/AUD); `80 mg QD` (`NCT03193398`); `40/80/120 mg` (`NCT03608371`); Ph1 SAD `2–800 mg`, MAD `2–200 mg QD × 14 d` (`NCT01263236`) |
| **Verdict** | **`PK_LOW_EXPOSURE`** |

**Verdict Rationale:** LY-2940094 is orally active, brain-penetrant, and well tolerated across Phase 1 and four Phase 2 studies (up to `80 mg QD × 7 wk` and `120 mg` acute in older PD patients). At standard `40 mg QD PO`, **measured total human `Cmax` is `102 ng/mL` (`212.1 nM`)** and **`C24h,tot` is `14.1 ng/mL` (`29.3 nM`)** (`PMID:27353045`). Human `fu,p` is not publicly reported; bounding it via human PET translation (`EC50 = 2.94–3.46 ng/mL` [`6.11–7.19 nM`] vs. `Ki = 0.105 nM`, implied `fu,p ≈ 0.015–0.017`; `Kb = 0.166 nM` → `0.023–0.027`) places **`Cmax,u ≈ 3.4 nM` (`2.1–21.2 nM` for `fu = 0.01–0.10`)** — **~29× below `100 nM`**, **~295× below `1 µM`**, and **~2,950× below `10 µM`**, warranting **`PK_LOW_EXPOSURE`**.

## 2. Chemical Identity, Descriptors & Regulatory Status

- **SMILES (verified vs. `CHEMBL3304244`):** `Cc1nn(-c2ncccc2CO)cc1CN1CCC2(CC1)OCC(F)(F)c1cc(Cl)sc12`
- **Formula / MW / InChIKey:** `C22H23ClF2N4O2S` · `480.97 g/mol` (ChEMBL; PubChem `481.0`) · `NKQHBJNRBKHUQR-UHFFFAOYSA-N`
- **Descriptors:** ChEMBL `ALogP = 4.40`, `TPSA = 63.41 Å²`, `HBD = 1`, `HBA = 7`, `RTB = 4`, `QED = 0.60`, `Ro5 = 0`; PubChem `XLogP = 3.1`, `TPSA = 91.7 Å²`, `HBD = 1`, `HBA = 8`.
- **Regulatory Status:** Investigational Phase 2 (Eli Lilly / BlackThorn Therapeutics). **No FDA/EMA label** (OpenFDA label HTTP 404; DailyMed `0` SPLs as of Dec 2026; ChEMBL `drug_warning = []`).
- **EPHX2 & Inflammation Context:** `0` ChEMBL `CHEMBL2409` records for either `CHEMBL3304244` or `CHEMBL3236487`. Clinical Ph2 sEH inhibitors achieve sub- to low-nM potency: `GSK2256294` (`CHEMBL3818875`, `IC50 = 0.027–110 nM`) and `AR9281` (`CHEMBL436774`, `IC50 = 7–57 nM`). PubChem `AID 2061109` reports LY-2940094 **inactive** in mouse BMDM NLRP3 inflammasome HTS; `AID 1346299` confirms NOP activity (`PMID:24678969`).

## 3. Clinical & Preclinical PK Parameter Table

| Parameter | Value | Matrix / Species / Dose | Source & Tier |
| :--- | :--- | :--- | :--- |
| **Oral Bioavailability (`%F`)** | Rat **`57.0%`**; Human review **`>60%`** *(no primary IV-vs-PO human study found)* | Rat `10 mg/kg PO` vs `1 mg/kg IV`; human review | `CHEMBL3236487` (`PMID:24678969`); secondary review `PMID:42941457` (`PMC13705647`) citing `PMID:27353045` |
| **Lag / `tmax`** | Lag `1–2 h`; **`tmax = 2–6 h`** (approx. dose-proportional `4–40 mg`) | Human single PO | `PMID:27353045` (`NCT01404091`); protocol `NCT05232032` (`2–4 h`) |
| **Food Effect** | **Not publicly reported** | Human | Data gap (no FDA/EMA label) |
| **Total `Cmax` (`4–40 mg`)** | **`7.93–102 ng/mL` (`16.5–212.1 nM`)** | Human single PO | `PMID:27353045` |
| **Total `C24h` (`4–40 mg`)** | **`1.17–14.1 ng/mL` (`2.43–29.3 nM`)** | Human single PO | `PMID:27353045` |
| **Protein Binding (`fu,p`)** | **Unpublished**; PET-implied **`0.015–0.027`** (central **`0.016`**; ~`98.4%` bound) | Human (`Ki/EC50,tot`, `Kp,uu≈1`) | Derived from `PMID:24678969` & `PMID:27353045`; fits `ALogP = 4.40` |
| **Unbound `Cmax,u` (`40 mg`)** | **`3.39 nM`** (`fu=0.016`); range **`2.12–21.21 nM`** (`fu=0.01–0.10`) | Human `40 mg PO` | `Cmax,tot × fu` (Section 4) |
| **Half-Life (`t1/2`)** | Rat IV **`3.8 h`**; Human calc **`6.3–7.7 h`** (center **`7.0 h`**); Review **`6–12 h`** | Rat `1 mg/kg IV`; Human `4 & 40 mg` | `CHEMBL3236487`; calc from `PMID:27353045`; `PMID:42941457` |
| **QD Accumulation (`Rac`)** | **`1.08–1.13`** (`t1/2=6.3–7.7 h`); `1.33` (`t1/2=12 h`) | Human, `τ = 24 h` | `1 / (1 - exp(-k·24))` |
| **AUC / Clearance / `Vd`** | Rat `10 mg/kg PO`: `AUC0–∞ = 4,103 ng·h/mL`, IV `CL = 23.9 mL/min/kg`, `Vd = 5.3 L/kg`; Human `40 mg` est.: `AUC0–∞ ≈ 1,158 ng·h/mL`, `CL/F ≈ 34.5 L/h` (`8.2 mL/min/kg`), `Cav,ss ≈ 48.3 ng/mL` (`100.4 nM` tot) | Rat primary; Human trapezoidal-log est. | `CHEMBL3236487`; est. from `PMID:27353045` (`lag=1.5 h`, `tmax=4 h`) |
| **CYP / UGT Metabolism** | **No human CYP/UGT phenotyping published**; 2-chlorothiophene alert (analog `CHEMBL3236488` tested for GSH adducts) | Rat microsomes (analog) / Human gap | `CHEMBL3232979` (`PMID:24678969`) |
| **BBB / Brain RO** | Mouse `Kp,brain = 0.88` (`123 ng/g` vs `140 ng/mL`; `0.87` + fluoxetine; `97–99.9%` NOP RO; fluoxetine control `Kp=16.3`); Rat `24 h` RO `62%` (`10 mg/kg PO`), `EC50=5.8 ng/mL`; Human `[11C]NOP-1A` PET: **`73–97%` (`2.5 h`) / `28–82%` (`24–26.5 h`)**, `EC50=2.94–3.46 ng/mL` | Mouse `3 mg/kg PO` (`60 min`); Rat; Human `4–40 mg` | `PMID:28097008` (`PMC5226289` Table 1); `CHEMBL3236487`; `PMID:27353045` |
| **P-gp / BCRP / `Kp,uu`** | **Not directly reported**; balanced `Kp,brain ≈ 0.88` and `≤2×` rat-to-human `EC50` shift suggest low efflux liability | Mouse/Rat/Human | Inferred (`PMC5226289`, `PMID:27353045`) |

*Apparent `t1/2` check (`PMID:27353045`):* `t1/2 = ln(2)·(24 − tmax)/ln(Cpeak/C24h)` for `tmax = 2–6 h` yields **`6.31–7.71 h`** (`40 mg`: `102 → 14.1 ng/mL`, **`7.01 h`** at `tmax=4 h`) and **`6.52–7.97 h`** (`4 mg`: `7.93 → 1.17 ng/mL`, **`7.24 h`** at `tmax=4 h`), corroborating the `6–12 h` review cite (`PMID:42941457`).

## 4. Free-Concentration Math (`Cmax,u = Cmax,total × fu`) & Target Engagement

At `MW = 480.97 g/mol`, `C[nM] = C[ng/mL] × 1000 / 480.97`. Measured `40 mg` peak `102 ng/mL = 212.07 nM` (`0.212 µM`); `C24h = 14.1 ng/mL = 29.32 nM`. Assuming `Kp,uu,brain ≈ 1.0`, `fu,p ≈ Ki / EC50,tot = 0.105 / (6.11–7.19) = 0.0146–0.0172` (central **`0.016`**; using `Kb = 0.166 nM` gives `0.0231–0.0272`). At `40 mg QD` (`fu=0.016`): `Cmax,u = 212.07 × 0.016 = 3.39 nM`; `C24h,u = 29.32 × 0.016 = 0.47 nM`; steady-state `Cmax,ss,u ≈ 3.74 nM` (`Rac = 1.10`). Linear scaling from `40 mg` is assumed for `80–200 mg`:

| Dose (PO QD) | `Cmax,tot` (ng/mL / nM) | Assumed `fu` | `Cmax,u` (nM) | `/ 100 nM` | `/ 1 µM` | `/ 10 µM` |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **`40 mg`** *(meas.)* | `102.0` / `212.1` | `0.010` | `2.12` | `0.0212` | `0.00212` | `0.000212` |
| **`40 mg`** *(meas.)* | `102.0` / `212.1` | **`0.016`** *(PET)* | **`3.39`** | **`0.0339`** | **`0.00339`** | **`0.000339`** |
| **`40 mg`** *(meas.)* | `102.0` / `212.1` | `0.050` | `10.60` | `0.1060` | `0.01060` | `0.001060` |
| **`40 mg`** *(meas.)* | `102.0` / `212.1` | `0.100` | `21.21` | `0.2121` | `0.02121` | `0.002121` |
| **`80 mg`** *(scaled)* | `204.0` / `424.1` | **`0.016`** *(PET)* | **`6.79`** | **`0.0679`** | **`0.00679`** | **`0.000679`** |
| **`120 mg`** *(scaled)* | `306.0` / `636.2` | **`0.016`** *(PET)* | **`10.18`** | **`0.1018`** | **`0.01018`** | **`0.001018`** |
| **`200 mg`** *(scaled)* | `510.0` / `1,060.4` | **`0.016`** *(PET)* | **`16.97`** | **`0.1697`** | **`0.01697`** | **`0.001697`** |
| *`40 mg` tot. bound* | `102.0` / `212.1` | *`1.000`* *(unphys.)* | *`212.1`* | *`2.121`* | *`0.212`* | *`0.0212`* |

Even at `fu = 0.10` (`40 mg`), `Cmax,u` reaches only `0.21×` of `100 nM` and `0.021×` of `1 µM`; even `Cmax,tot` (`fu = 1.0`) falls below `1 µM` (`0.21×`) and `10 µM` (`0.021×`). Escalating to `200 mg QD` still leaves `Cmax,u` (`17.0 nM` at `fu=0.016`) `5.9×` below `100 nM`.

## 5. ClinicalTrials.gov Portfolio, Aging Relevance & Safety Audit

All 8 unique NCT trials (**0 trials for aging, longevity, frailty, Alzheimer's, inflammaging, or sEH indications**):

| NCT ID | Phase / Status | `N` (Age) | Indication & Oral Dose | Key Efficacy / Safety Outcome |
| :--- | :--- | :--- | :--- | :--- |
| `NCT01263236` | Ph1 / COMPLETED | `66` (18–45) | MDD/healthy; SAD `2–800 mg`, MAD `2–200 mg QD × 14 d` | Tolerability/PK base (no results posted) |
| `NCT01404091` | Ph1 / COMPLETED | `12` (18–45) | Healthy PET RO; `4, 10, 20, 40 mg` PO | `73–97%` peak, `28–82%` 24 h RO (`PMID:27353045`) |
| `NCT01724112` | Ph2 / COMPLETED | `136` (18–65) | MDD; `40 mg QD × 8 wk` | Missed POC (82.9% vs ≥88%); safe (`PMID:26585287`, `PMID:34608842`) |
| `NCT01798303` | Ph2 / COMPLETED | `88` (21–65) | AUD; `40 mg QD × 8 wk` | Primary NDD neg.; ↓heavy-drinking days, ↓GGT, **0 SAEs**; TEAEs ≥5%: insomnia, vomiting, anxiety (`PMID:27435979`) |
| `NCT03193398` | Ph2 / COMPLETED *(results)* | `104` (18–65) | MDD ± anhedonia; `40 mg × 1 wk → 80 mg QD × 7 wk` | MADRS Δ `-1.3` vs pbo (`p=0.5939`); **SAEs `0/53` vs `1/51`** (pbo rhabdomyolysis); headache `8/53` vs `13/51` (`PMID:42763342`) |
| `NCT03608371` | Ph2 / COMPLETED *(results)* | `24` (**30–76**) | **Parkinson's disease** *(age-related)*; `40/80/120 mg` PO | Day 1 UPDRS-III Δ: comb. `-15.2` vs pbo `-17.0`; **SAEs `0/18` vs `0/6`**; mild nausea/dry mouth/dizziness/chest pain (`1/6` at `120 mg`) |
| `NCT05232032` | Ph2 / RECRUITING | `112` est (18–45) | MDD/anxiety fMRI; `40 mg` single PO (`2025–2027`) | Ongoing neuro-imaging probe |
| `NCT06786637` | Ph2 / WITHDRAWN | `0` (18+) | Stress/anxiety; `40 mg` | Withdrawn before enrollment |

*(Note: `PMID:27435979` lists AUD age `21–66 y` vs. CT.gov `21–65 y`.)*

**Safety & Polypharmacology Risks (non-blocking; `≠ PK_SAFETY_BLOCK`):**
- **Clean human safety:** Zero deaths and zero active-arm SAEs in `NCT01798303`, `NCT03193398`, and `NCT03608371`; no FDA or ChEMBL warnings.
- **NOP saturation burden:** `40 mg QD` produces `>82–97%` CNS NOP occupancy (`Ki = 0.105 nM`), modulating mood, feeding, and pain (`PMID:26659925`, `PMID:31648371`, `PMID:27084498`, `PMID:31937563`). Dose escalation to reach `≥100 nM` free exposure would sustain full CNS NOP blockade.
- **NOPR-independent off-target activity:** Duan et al. (`PMID:39004556`, `PMC11581876`, 2024) showed LY-2940094 drives OPC differentiation and remyelination via `ID4`/`Myrf` independently of NOPR — relevant to myelin aging yet confirming non-NOP polypharmacology.
- **Structural & ADME gaps:** 2-chlorothiophene moiety warrants reactive-metabolite/GSH-trapping profiling (analog `CHEMBL3236488` assayed in `CHEMBL3232979`), alongside absent human `fu,p`, CYP phenotyping, food-effect, and IV `%F` data.

## 6. Recommendation & Next Gate

Do not prioritize LY-2940094 for `EPHX2` on docking/MD alone. **Gating assay:** measure recombinant human sEH (`P34913`) `IC50`/`Ki` alongside `GSK2256294` (`CHEMBL3818875`) plus equilibrium-dialysis human `fu,p`. Re-evaluate only if **`IC50 < 3 nM`** (matching achievable `Cmax,u = 3.4–10.2 nM` at `40–120 mg`), while de-risking NOP CNS effects and thiophene metabolism; otherwise retire under **`PK_LOW_EXPOSURE`**.