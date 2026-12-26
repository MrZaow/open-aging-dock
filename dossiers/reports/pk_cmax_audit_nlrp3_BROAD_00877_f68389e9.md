<!-- task_key=pk_cmax_audit:nlrp3_BROAD_00877 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-pro) -->

# Tier 10 Clinical PK / Cmax Audit: Cabotegravir vs. NLRP3

- **Task / Candidate:** `pk_cmax_audit:nlrp3_BROAD_00877` (`BROAD_00877`) | **Docking:** `-9.719 kcal/mol` (`STABLE_BINDER`, unvalidated)
- **Target:** Human NLRP3 (`UniProt:Q96P20`, 1,036 aa, EC `3.6.4.-`; `CHEMBL1741208`) | **Verdict:** **`PK_LOW_EXPOSURE`**

> **Executive Summary:** Cabotegravir (`CHEMBL2403238`, PubChem `CID 54713659`) is an FDA/EMA-approved HIV-1 integrase strand transfer inhibitor (INSTI)—annotated Phase 3 in the input snapshot, but actually **Phase 4 / marketed (2020–2021)**. At the standard **30 mg PO QD** dose, total `Cmax` is **8.0 µg/mL (19.74 µM)**, yet **>99.8%** albumin binding (`fu ≤ 0.002`; HPTN 084 obs. `fu = 0.00157`) caps unbound peak exposure at **`Cmax,u = 30.9–39.5 nM`** (`Ctau,u = 17.8–22.7 nM`)—**2.5–3.2× below 100 nM**, **25–32× below 1 µM**, and **253–323× below 10 µM**. IM depot regimens yield even lower `Cmax,u` (**15.5–20.7 nM**). Although `Kp,uu,CSF` approaches ~1.3–2.2 after protein-binding correction, absolute human CSF levels (**8.6–32.1 nM** IM; **~34–59 nM** est. oral) stay sub-100 nM. Chronically engaging NLRP3 requires an improbable unbound `IC50 ≤ 10–20 nM`.

## 1. Identity & Regulatory Status

| Field | Verified Value | Source |
| :--- | :--- | :--- |
| Codes / IDs | `GSK1265744`, `S-265744`; `CHEMBL2403238` (free acid) / `CHEMBL3137330` (Na salt); `CHEBI:172944`; ATC `J05AJ04` | PubChem / ChEMBL |
| CAS / InChIKey | `1051375-10-0` (and `1264720-72-0` → `CID 54713659`) / `WCWSTNLSLKSJPK-LKFCYVNXSA-N` | PubChem |
| Formula / MW | `C19H17F2N3O5`, **405.36 g/mol** (exact `405.1136`); Na salt `427.34 g/mol` | ChEMBL / `NDA212887` |
| Physchem | `XLogP 2.1`, `ALogP 0.96`, `TPSA 99.2–100.9 Å²`, `HBD 2`, `HBA 6–8`, `RTB 3`, `QED 0.79`, Ro5 `0` | PubChem / ChEMBL |
| SMILES Audit | Task SMILES resolves to `CID 54713659` (identical InChIKey; `(3S,11aR)` enantiomer) | PubChem PUG REST |
| Approvals | **Vocabria** (`NDA212887`, 30 mg PO, `2021-01-21`), **Cabenuva** (`NDA212888`, IM, `2021-01-21`), **Apretude** (`NDA215499`, IM, `2021-12-20`); EMA `EMEA/H/C/005756` (Dec 2020) | OpenFDA (`eff. 2026-11-16`); `PMID:33830459` |
| Phase Lag | Task says `Phase 3`; actual status is **Approved / Phase 4** (`max_phase 4.0`) | ChEMBL |

## 2. Human Clinical PK Parameters

Molar conversion (`MW = 405.36 g/mol`): `1 µg/mL = 1,000 ng/mL = 2.467 µM = 2,467 nM`.

| Parameter | Oral 30 mg QD (Vocabria, ss) | IM 400 mg Q4W (Cabenuva, ss) | IM 600 mg Q8W (Apretude/Cabenuva, ss) | Source |
| :--- | :--- | :--- | :--- | :--- |
| Regimen | 30 mg PO QD (lead-in/bridging; LATTE tested 10–60 mg QD, `PMID:26201299`) | 600 mg load → 400 mg IM Q4W | 600 mg load M1 & M2 → 600 mg IM Q8W | `NDA212887`/`212888`/`215499` |
| Bioavailability (`%F`) | **Abs. `%F` not determined**; rel. oral/LA `F = 75.6%` (PopPK) | Flip-flop IM depot (ref 100%) | Flip-flop IM depot | `PMID:33830459`, `PMID:35695476` |
| High-Fat Food Effect | `AUC0-inf` GMR **1.14** (`1.02–1.28`), `Cmax` **+14%** (no meal req.) | N/A | N/A | `NDA212887` Tbl 2; `PMID:30230694` |
| `Tmax` (median) | **3 h** | ~7 d | **7 d** | `NDA212887` Tbl 2; `NDA215499` Tbl 9 |
| `Cmax,total` GM (5–95%) | **8.0 µg/mL** (`5.3–11.9`) / **19.74 µM** | **4.2 µg/mL** (`2.5–6.5`) / **10.36 µM** | **4.0 µg/mL** (`2.3–6.8`) / **9.87 µM** | `NDA212887` Tbl 3; `NDA212888`/`215499` Tbl 10 |
| `Ctau,total` GM (5–95%) | **4.6 µg/mL** (`2.8–7.5`) / **11.35 µM** | **2.8 µg/mL** (`1.7–4.6`) / **6.91 µM** | **1.6 µg/mL** (`0.8–3.0`) / **3.95 µM** | Same FDA tables |
| `AUC(0-tau)` GM (5–95%) | **145 µg·h/mL** (`93.5–224`) / **357.7 µM·h** (`Cavg 14.9 µM`) | **2,415 µg·h/mL** (`1,494–3,645`) | **3,764 µg·h/mL** (`2,431–5,857`) | Same FDA tables |
| PPB / `fu` | **>99.8%** (albumin); label `fu ≤ 0.002`; obs. **`fu = 0.00157`** | >99.8% | >99.8% | `NDA212887` Tbl 2; `NDA215499` Tbl 12 |
| `B:P` / `Vd/F` / `CL/F` | **0.52** / **12.3 L** / **0.207 L/h** (`ln2/41 × 12.3 = 0.208`) | 0.52 / N/A | 0.52 / N/A | `NDA212887`; `PMID:33830459` |
| Mean `t1/2` | **41 h** (31.5 h FTIH; 39–41 h mass balance) | **5.6–11.5 wk** (flip-flop) | **5.6–11.5 wk** (LLOQ tail med. 43.7 wk M / 67.3 wk F) | `PMID:24144896`, `26134155`, `32497491` |
| Metabolism / Excretion | **UGT1A1** > **UGT1A9** (CYP-minimal). `[14C]` 28.2 mg PO: **85.3%** rec.; **27% urine (0% parent, M1 glucuronide)**, **59% feces (47% parent)** | Same systemic route (M1 >90% urine) | Same systemic route | `NDA212887` Tbl 2; `PMID:26134155` |
| Transporters / DDI | Sub: **P-gp, BCRP, OAT3**. Inhib: **OAT1** (`IC50 0.81 µM`), **OAT3** (`0.41 µM`); PBPK <25% mean (≤80% upper) ↑ AUC. **UGT1A1 inducers contraindicated** (rifampin AUC **0.41×**). No CYP inh/ind; cation chelation (PO) | Bypasses gut chelation/P-gp | Same | `NDA212887` §4, §7, §12.3; `PMID:26340566`, `40284525` |

*Special populations:* Age/race are **not** significant covariates in PopPK (`n = 1,647`, `PMID:35695476`), but data in **≥65 yr** are sparse (FDA §8.5). In **Child-Pugh B hepatic impairment**, `fu` doubles (`2.14×` 2 h, `1.90×` 24 h), lowering total `AUC0-inf` (`0.73×`) and `Cmax` (`0.69×`) while raising unbound `Cu` **`1.40×`/`1.55×`** (`PMID:30811880`)—relevant for hypoalbuminemic elderly. In **severe renal impairment** (CrCl <30 mL/min), total `AUC0-inf` (`0.97×`) and `Cmax` (`1.01×`) are unchanged (`Cu` 1.31–1.51×; `PMID:30809978`). Adolescents ≥35 kg show oral `Cmax` **10.7 µg/mL (26.4 µM)** (`NDA212887` Tbl 4).

## 3. Unbound Concentration Math & Target-Engagement Ratios

Formula: **`Cmax,u = (Cmax,total [ng/mL] / 405.36) × fu`**.
From `APRETUDE` (`NDA215499` Tbl 12, HPTN 084 pre-pregnancy, `N = 75`), `Ctau,total = 2.61 µg/mL` (`2,610 ng/mL`) and `Ctau,unbound = 4.09 ng/mL`, giving an empirical **`fu,obs = 4.09 / 2,610 = 0.00157` (`99.84%` bound)**. Sensitivity checks span label upper bound `fu = 0.002` and `fu = 0.001`.

| Regimen & Metric | Total (µg/mL; µM) | `Cu` (`fu=0.002`) | `Cu` (`fu=0.00157`) | `Cu` (`fu=0.001`) | `Cu/100 nM` (`0.002` / `0.00157`) | `Cu/1 µM` (`0.002` / `0.00157`) | `Cu/10 µM` (`0.002` / `0.00157`) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Oral 30 mg QD `Cmax` (GM) | 8.0; 19.74 | **39.5 nM** | **30.9 nM** | 19.7 nM | **0.39× / 0.31×** | **0.039× / 0.031×** | **0.0039× / 0.0031×** |
| Oral 30 mg QD `Cmax` (5–95%) | 5.3–11.9; 13.1–29.4 | 26.2–58.7 nM | 20.5–46.0 nM | 13.1–29.4 nM | 0.26–0.59× / 0.20–0.46× | 0.026–0.059× / 0.020–0.046× | 0.0026–0.0059× / 0.0020–0.0046× |
| Oral 30 mg QD `Cavg` | 6.04; 14.90 | 29.8 nM | 23.4 nM | 14.9 nM | 0.30× / 0.23× | 0.030× / 0.023× | 0.0030× / 0.0023× |
| Oral 30 mg QD `Ctau` (GM) | 4.6; 11.35 | **22.7 nM** | **17.8 nM** | 11.3 nM | **0.23× / 0.18×** | **0.023× / 0.018×** | **0.0023× / 0.0018×** |
| IM 400 mg Q4W `Cmax` (GM) | 4.2; 10.36 | 20.7 nM | 16.2 nM | 10.4 nM | 0.21× / 0.16× | 0.021× / 0.016× | 0.0021× / 0.0016× |
| IM 600 mg Q8W `Cmax` (GM) | 4.0; 9.87 | 19.7 nM | 15.5 nM | 9.9 nM | 0.20× / 0.15× | 0.020× / 0.015× | 0.0020× / 0.0015× |
| IM 600 mg Q8W `Ctau` (GM) | 1.6; 3.95 | 7.9 nM | 6.2 nM | 3.9 nM | 0.08× / 0.06× | 0.008× / 0.006× | 0.0008× / 0.0006× |
| QT 150 mg q12h ×3 (~2.8× ss) | 22.4; 55.26 | 110.5 nM | 86.6 nM | 55.3 nM | 1.11× / 0.87× | 0.111× / 0.087× | 0.0111× / 0.0087× |

*Benchmark vs. HIV-1 integrase (`CHEMBL3471`):* Purified strand-transfer `IC50 = 3.0 nM` (`0.22–3.0 nM` ChEMBL; clinical isolate median `EC50 = 0.19 nM`), yielding **`Cmax,u/IC50,HIV-IN = 10.3–13.2×`** and `Ctau,u/EC50 ≈ 94–119×`—explaining why sub-nM antiviral potency overcomes >99.8% PPB. Against **OAT3** (`IC50 410 nM`), `Cmax,u/IC50 = 0.096` (`OAT1 = 0.049`), matching PBPK predictions (`PMID:40284525`). At `IC50 = 100 nM`, oral peak occupancy is only ~24–28%; at `1–10 µM`, **0.3–3.8%**.

## 4. BBB / CSF Penetration

| Source | Regimen | Plasma (ng/mL) | CSF (ng/mL; nM) | CSF/Plasma | Est. `Kp,uu,CSF` (`fu=0.002` / `0.00157`) | CNS Biomarkers |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| FDA (`NDA215499`/`212888` Tbl 9) | IM Q4W/Q8W (+1 wk) | — | — | **0.003** (`0.002–0.004`) | **1.50 / 1.91** | Unknown clinical significance |
| `PMID:31873746` (`NCT02120352`) | IM Q4W (`n=3`) / Q8W (`n=15`) | — | **11 (27.1 nM)** / **13 (32.1 nM)** | **0.30% / 0.34%** | **1.50–1.70 / 1.91–2.17** | 15/16 CSF HIV <2 cp/mL |
| `PMID:40712893` (`n=6`, 15 pairs) | IM Q4W/Q8W | **1,375** (`963–2,422`) | **3.48 (8.6 nM)** (`1.47–7.60`) | **0.25%** | **1.27 / 1.62** | **No Δ** neopterin, β2-m, NfL |
| Projected Oral 30 mg QD | `Ctau`–`Cmax` (×0.003) | 4,600–8,000 | **13.8–24.0 (34.0–59.2 nM)** | 0.003 (est.) | ~1.5–1.9 | No oral CSF data |

Low *total* CSF/plasma (`0.25–0.34%`) mainly reflects >99.8% plasma albumin binding; apparent `Kp,uu,CSF ≈ 1.3–2.2` (likely modestly inflated by `fu,p` assay variance or trace CSF albumin, given *in vitro* P-gp/BCRP efflux and `TPSA ≈ 100 Å²`). Regardless, **absolute CSF levels (8.6–59 nM)** fall well below `100 nM–10 µM` for CNS NLRP3 modulation.

## 5. Target Validation, Aging Literature & ClinicalTrials.gov

- **ChEMBL NLRP3:** **`0` bioactivities** on human NLRP3 (`CHEMBL1741208`); all **10 IC50/EC50/IC90 records** are HIV-1/integrase (`0.2–3.0 nM` WT; `1.8–4.77 µM` mutant/other).
- **Disambiguation:** `PMID:41429380` co-delivered *MCC950* with TAF/BIC (not CAB as NLRP3 inhibitor); `PMID:41707918` (*raltegravir*) and `PMID:41943612` (*dolutegravir* via BRD9) showed indirect NLRP3 attenuation *in vitro*. `PMID:42300985` noted lower CD8+ activation/senescence on LA CAB/RPV vs. oral ART in CMV+ PWH (confounded by RPV + HIV).
- **ClinicalTrials.gov (`142` trials):** **`0` non-HIV repurposing trials** (no NLRP3, AD, frailty, or longevity studies). Aging/inflammation-adjacent HIV trials: **`NCT06646562`** (Ph4, `ACTIVE_NOT_RECRUITING`, `n=120`, PLWH ≥60 yr, 24 mo, est. `2027-06-30`); **`NCT05584397`** (`n=40`, ISGs/inflammation, TDF vs. NRTI-free). Key PK/pivotal NCTs: **`NCT00812318`**, **`NCT01848340`** (`[14C]`), **`NCT02799264`** (food), **`NCT02354937`** (renal), **`NCT02354950`** (hepatic), **`NCT02938520`** (FLAIR), **`NCT02951052`** (ATLAS), **`NCT02120352`** (LATTE-2), **`NCT02178800`** (HPTN 077), **`NCT02720094`** (HPTN 083), **`NCT03164564`** (HPTN 084).

## 6. Safety & Verdict Rationale (`PK_LOW_EXPOSURE`)

- **Safety (not `PK_SAFETY_BLOCK`, but key caveats):** 2-yr carcinogenicity (mice 7–8×, rats 26× RHD AUC), genotoxicity, fertility (>20–28×), and thorough QT (150 mg q12h ×3, ~2.8× `Cmax`) are negative. Label warnings cover **hypersensitivity/SJS/TEN** (`PMID:42997817`), **hepatotoxicity**, **depressive disorders/suicidality** (<1%), and the **`APRETUDE` boxed warning** for HIV-1 resistance in undiagnosed HIV-1 (prolonged ≥12-mo tail, `PMID:32497491`).
- **Why `PK_LOW_EXPOSURE`:** Flat oral PK (`t1/2 = 41 h`, `Cmax/Ctau = 1.74`) rules out `PK_PULSE_ONLY`; unbound exposure sits chronically below **100 nM–10 µM** (`0.003–0.39×`). Pushing oral dosing >10× to clear 100 nM unbound is clinically unsupported and raises hepatotoxicity/SJS/TEN/OAT1-3 risk. **Go/No-Go Gate:** Test CAB (± albumin/10% serum vs. MCC950) in THP-1/PBMC NLRP3 `IL-1β` release and SPR/CETSA; **deprioritize unless `IC50,u ≤ 10 nM`.**