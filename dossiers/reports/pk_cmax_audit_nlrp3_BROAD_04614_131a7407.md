<!-- task_key=pk_cmax_audit:nlrp3_BROAD_04614 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-pro) -->

# Tier 10 PK & Cmax Audit — Verubecestat (MK-8931) vs NLRP3

**Candidate:** `nlrp3_BROAD_04614` (`BROAD_04614`) | **Target:** NLRP3 (`UniProt:Q96P20`, `CHEMBL1741208`)
**Drug:** Verubecestat (`MK-8931`, `SCH 900931`) | **ChEMBL:** `CHEMBL3301601` | **CAS:** `1286770-55-5`
**IDs:** DrugBank `DB12285` | PubChem CID `51352361` | UNII `J1I0P6WT7T` | **Phase:** 3 (Terminated)
**Formula/MW:** C17H17F2N5O3S / `409.42 g/mol` | **Docking:** `-9.297 kcal/mol` (`STABLE_BINDER`)
**SMILES:** `CN1C(N)=N[C@](C)(c2cc(NC(=O)c3ccc(F)cn3)ccc2F)CS1(=O)=O`
**Verdict:** **`PK_SAFETY_BLOCK`**

## 1. Executive Summary & Regulatory Status

Verubecestat is an oral 3-imino-1,2,4-thiadiazinane 1,1-dioxide **BACE1 inhibitor** (`UniProt:P56817`, `CHEMBL4822`; `Ki = 0.4–2.0 nM`) developed by Merck & Co. for Alzheimer's disease (AD). It is **NOT FDA- or EMA-approved** (OpenFDA HTTP 404; DailyMed SPL registry empty; ChEMBL `first_approval = None`). Both Phase 3 trials — **EPOCH** (`NCT01739348`, mild-to-moderate AD, 78 wk) and **APECS** (`NCT01953601`, prodromal AD, 104 wk) — were terminated early for futility, with APECS showing **cognitive/functional worsening at 40 mg QD** (`PMID:30970186`).

There is **zero experimental NLRP3 bioactivity** for verubecestat (`0` records on `CHEMBL1741208` and `CHEMBL6195683`). For chronic NLRP3 geroprotection, it fails on **both exposure and safety**:

1. **Sub-therapeutic unbound exposure for µM potency:** At the Phase 3 ceiling (`40 mg PO QD` SS), **`Cmax,u = 75.8–77.2 nM` (`0.076–0.077 µM`)** (`fu = 0.24`), giving **`0.77×`** (`100 nM`), **`0.077×`** (`1 µM`), and **`0.0077×`** (`10 µM`) before **hMDR1 efflux (`10.0`)**.
2. **Insurmountable safety block:** At **`12–40 mg QD`**, chronic dosing reaches **`39×`** BACE1 `Ki` (`2.0 nM`) and **`203×`** off-target **BACE2 `IC50` (`0.38 nM`)**, driving cognitive worsening (`P=0.01`, `HR=1.38`), Week-13 hippocampal atrophy, progressive falls/injuries, suicidal ideation, ≥7% weight loss, rash/angioedema, hair depigmentation, and toxic encephalopathy in healthy elderly. Escalating to `1 µM` `Cmax,u` encroaches on **hERG `IC50 = 2.2 µM`**.

## 2. Physicochemical, ADME & Pharmacokinetic Parameters

| Parameter | Verified Value | Source |
| :--- | :--- | :--- |
| Physicochemistry | MW `409.42`; ALogP `1.42`; TPSA `117.75 Å²`; HBD `2`; HBA `6`; RTB `3`; Ro5 `0`; QED `0.79`; `pKa = 7.5` | `CHEMBL3301601`; `CHEMBL5131410` |
| Label / oral doses | No FDA/EMA label; IR oral tablet/capsule: `12, 40 mg` QD (Phase 3); `2.5–550 mg` SD, `10–250 mg` QD (Phase 1) | OpenFDA 404; DailyMed; `PMID:31215755` |
| Bioavailability (`%F`) | **Exact human `%F` not publicly disclosed**; API is **BCS Class 1** (high solubility, high permeability; LLC-PK1 `Papp = 23 × 10⁻⁶ cm/s`) | `PMID:31863289`; `CHEMBL5131410` |
| Food effect | Formal fed/fasted GMR **not disclosed**; serial PK fasted (≥10 h pre/4 h post), non-PK days dosed without regard to food | `PMID:31215755` (`PMC6742941`) |
| `Tmax` / `Vz/F` | `Tmax = 2.00 h` (0.50–4.00) at 40 mg SD; `2.00–4.50 h` elderly MD. `Vz/F = 1,030 L` (%CV `26.1`) healthy vs `940 L` mod. HI | `NCT02910739`; `PMID:31215755` |
| Protein binding (`fu`) | Human **`fu = 0.24`** (`76%` bound); cynomolgus `0.18`; rat `0.21` | `CHEMBL5131410` (`PMID:34838652`) |
| Metabolism / CYP | **Cleared primarily by CYP3A4**; exact fm,CYP3A4, UGT, and 14C mass-balance urinary/fecal % not openly disclosed; hydrolytic instability in un-desiccated DBS | `PMID:31215755`; `PMID:35384529` |
| Clearance (`CL/F`) | 40 mg SD healthy: **`29.0 L/h`** (`97.7 µmol / 3.34 µM·h = 29.3 L/h`); 100 mg SD young M: `25.9 L/h`; **SS elderly/AD (30–120 mg): `18.9–19.5 L/h`** (EPOCH 40 mg: `19.5 L/h`) | `NCT02910739`; `PMID:31215755` |
| `t1/2` / Accumulation | Terminal **`t1/2 = 20.3 h`** (young M), **`22.0–26.4 h`** (elderly), **`24.7 h`** (`NCT02910739`); eff. `t1/2 = 18.8–27.4 h`; `R` (D28/D1 `AUC0–24`) **`1.72–2.20`**; SS ~7 d | `PMID:31215755`; `NCT02910739` |
| Age / sex / race / HI | Elderly/young M (100 mg SD): `AUC GMR 1.31` (`1.07–1.61`), `Cmax 0.95` (`0.74–1.22`). Elderly F/M: `AUC 1.31` (`1.03–1.67`), `Cmax 1.30` (`0.97–1.73`). Japanese PK similar. Mod. HI/healthy (40 mg SD): `AUC 3.48 vs 3.34 µM·h` (+4.2%), `Cmax 154 vs 144 nM` (+6.9%) | `PMID:31215755`; `PMID:30347431`; `NCT02910739` |
| BBB / CNS exposure | **Human `Kp,uu,brain` / CSF:plasma ratio not disclosed**. Rat `BPR = 0.23`; PAMPA-BBB `16.4 × 10⁻⁶ cm/s`; **hMDR1 efflux ratio = `10.0`** (LLC-PK1, 1 µM). CSF Aβ40/Aβ42 lowered **57% (12 mg), 63–81% (EPOCH), 60–75% (APECS), 84% (60 mg)** | `CHEMBL5131410`; `CHEMBL4340508`; `CHEMBL4342403`; `PMID:29719179`; `30970186` |

*Note:* Renal impairment (`NCT01537757`, N=12) is completed without posted results. PopPK confirmed similar exposure in EPOCH and APECS (`PMID:35384522`).

## 3. Free-Concentration Math (`Cmax,u = Cmax,total × fu`)

Using MW `409.42 g/mol` (`ng/mL = nM × 0.40942`) and human plasma **`fu = 0.24`** (`CHEMBL5131410`, `PMID:34838652`):

| Regimen | `Cmax,total` | `AUC` (`µM·h`) | `Cmax,u` (`× 0.24`) | vs `100 nM` | vs `1 µM` | vs `10 µM` | hERG Margin¹ |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 12 mg QD SS (scaled²) | `81.6–94.8 nM` (`33–39 ng/mL`) | `1.50–1.54` (`0–24`) | **`19.6–22.8 nM`** (`0.020–0.023 µM`) | `0.20–0.23×` | `0.020–0.023×` | `0.0020–0.0023×` | `96.7–112×` |
| 40 mg SD healthy (`NCT02910739`) | `144.0 nM` (`59.0 ng/mL`) | `3.34` (`0–∞`) | **`34.6 nM`** (`0.035 µM`) | `0.35×` | `0.035×` | `0.0035×` | `63.7×` |
| 40 mg SD mod. HI (`NCT02910739`) | `154.0 nM` (`63.1 ng/mL`) | `3.48` (`0–∞`) | **`37.0 nM`** (`0.037 µM`) | `0.37×` | `0.037×` | `0.0037×` | `59.5×` |
| **40 mg QD SS (Ph3 max²)** | **`316–322 nM`** (`129–132 ng/mL`) | **`5.01`** (EPOCH³) | **`75.8–77.2 nM`** (`0.076–0.077 µM`) | **`0.76–0.77×`** | **`0.076–0.077×`** | **`0.0076–0.0077×`** | **`28.5–29.0×`** |
| 30 mg QD D28 elderly (`PMID:31215755`) | `237.0 nM` (`97.0 ng/mL`) | `3.85` (`0–24`) | **`56.9 nM`** (`0.057 µM`) | `0.57×` | `0.057×` | `0.0057×` | `38.7×` |
| 80 mg QD D28 elderly pooled | `643.0 nM` (`263 ng/mL`) | `10.10` (`0–24`) | **`154.3 nM`** (`0.154 µM`) | `1.54×` | `0.154×` | `0.0154×` | `14.3×` |
| 100 mg SD elderly pooled | `495.2 nM` (`203 ng/mL`) | `12.38` (`0–∞`) | **`118.8 nM`** (`0.119 µM`) | `1.19×` | `0.119×` | `0.0119×` | `18.5×` |
| 120 mg QD D28 elderly pooled | `1,020 nM` (`418 ng/mL`) | `15.50` (`0–24`) | **`244.8 nM`** (`0.245 µM`) | `2.45×` | `0.245×` | `0.0245×` | **`9.0×`** |

¹`hERG IC50 (2,200 nM) / Cmax,u`. ²Linear scaling from elderly D28 `30 mg` (`237 × 40/30 = 316.0 nM`; `AUC 5.13 µM·h`) and `80 mg` (`643 × 40/80 = 321.5 nM`; `AUC 5.05 µM·h`). ³Exact EPOCH 40 mg `AUC0–24 = 5.01 µM·h` cited in `PMID:31215755` (`CL/F = 19.5 L/h`), verifying linearity across `30–120 mg`.

At `40 mg SD` (`NCT02910739`), `C24h,total = 47.1 nM` (`C24h,u = 11.3 nM`). Because **hMDR1 efflux ratio = `10.0`** (`CHEMBL5131410`), unbound brain exposure (`Cu,brain`) will be substantially lower than `Cmax,u`. Reaching `Cmax,u = 1 µM` requires `Cmax,total ≈ 4.17 µM` (`~490–520 mg QD` SS by linear scaling), collapsing the hERG margin to **`2.2×`** (vs ≥`30×` safety benchmark).

## 4. Target Selectivity & Off-Target Liability

| Target (`ChEMBL` / `UniProt`) | Potency | `Cmax,u / Potency` @ 40 mg QD (`77.2 nM`) | Safety / Translational Impact |
| :--- | :--- | :--- | :--- |
| **BACE1** (`CHEMBL4822` / `P56817`) | `Ki = 0.4–2.0 nM`; `IC50 = 2.2–4.0 nM` (`CHEMBL5131410`, `4177751`, `5030543`) | **`38.6×`** (vs `2.0 nM`) | Impairs synaptic vesicle docking/LTP & new dendritic spine formation (`PMID:34158621`, `30093858`) |
| **BACE2** (`CHEMBL2525`) | `IC50 = 0.38 nM`; `Ki = 0.37–0.47 nM` (`CHEMBL4177751`, `3638621`; `10.9 nM` in `5030543`) | **`203×`** (vs `0.38 nM`) | Blocks PMEL17 processing; drives hair depigmentation (`PMID:29613789`, `30970186`) |
| **Cathepsin D** (`CHEMBL2581`) | `IC50 > 100,000 nM` (`CHEMBL4177751`) | `< 0.0008×` | Clean (>45,000× vs BACE1) |
| **hERG** (`CHEMBL240`) | `IC50 = 2,200 nM` (`CHEMBL5131410`) | `0.035×` (`28.5×` margin) | Drops to **`9.0×`** at 120 mg QD; **`2.2×`** at `1 µM` `Cmax,u` |
| **NLRP3** (`CHEMBL1741208` / `Q96P20`) | Unvalidated (`0` ChEMBL records) | `0.77×` (`100 nM`) / `0.077×` (`1 µM`) | Docking hit only (`-9.297 kcal/mol`); no wet-lab IC50 |

## 5. ClinicalTrials.gov Audit & Safety Evidence

All **5** registered trials target AD/MCI (zero longevity/healthy-aging or NLRP3/inflammation trials):

- **`NCT01739348` (EPOCH, Ph2/3, N=2,211 enrolled / 1,958 randomized, TERMINATED — futility):** 12 mg, 40 mg (60→40 mg), or placebo QD × 78 wk (`PMID:29719179`, `31387606`). Primary endpoints null (`ADAS-cog`: `+7.9/+8.0 vs +7.7`; `ADCS-ADL`: `-8.4/-8.2 vs -8.9`). **AEs (12/40 mg vs placebo):** ≥1 AE `89.3%/92.2% vs 81.6%`; **injury/fall `20.2%/23.2% vs 15.8%`** (rising over time); **suicidal ideation `6.0%/5.8% vs 3.2%`** (2 completed suicides on 12 mg, 2 attempts on 40 mg); **≥7% weight loss `23.7%/29.4% vs 13.1%`** (mean `-1.4/-1.7 vs +0.1 kg`); rash/dermatitis/urticaria `12.1%/10.1% vs 5.8%` (angioedema SMQ `2.3–3.2% vs 0.5%`, 1 anaphylaxis); sleep disturbance `10.3%/8.4% vs 4.7%`; psychotic symptoms `4.6%/5.5% vs 3.1%`; hair color change `1.8%/2.5% vs 0%`; **rapid non-progressive Week-13 hippocampal/regional brain volume loss** (`PMID:33253354`). No DILI (`PMC6685277`) or retinal OCT thinning (`PMID:33252075`).
- **`NCT01953601` (APECS, Ph3, N=1,454, TERMINATED — futility):** 12/40 mg vs placebo QD × 104 wk in prodromal AD (`PMID:30970186`). **40 mg worsened `CDR-SB`** (`+2.02 vs +1.58`, `P=0.01`) and dementia progression (`25.5 vs 19.3/100 PY`, **`HR = 1.38`**, 97.51% CI `1.07–1.79`). Hair-color change `2.5%/5.0% vs 0%`; weight `-1.3/-1.3 vs +0.4 kg`; suicidal ideation `6.8%/9.3% vs 6.4%`; Part 1 deaths `3/1 vs 3`.
- **`NCT02910739`** (Ph1 hepatic PK, N=16, COMPLETED — results above); **`NCT01537757`** (Ph1 renal PK, N=12, COMPLETED — no results); **`NCT01496170`** (Ph1 AD PD/safety, N=32, COMPLETED).
- **Healthy elderly Ph1 (`PMID:31215755`, N=80):** 1 SAE **toxic encephalopathy** (100 mg SD + 80 mg QD × 13 d), 1 SAE **syncope/head injury** (30 mg QD D6), diffuse maculopapular rashes (`30–120 mg`).
- **Preclinical aging model (`PMID:35846156`):** Prophylactic 5XFAD dosing reduced plaques but caused **coat depigmentation and motor deficits without cognitive benefit**.

## 6. Final Verdict

**`PK_SAFETY_BLOCK`** — Verubecestat cannot be repurposed for chronic or pulse NLRP3 modulation: `40 mg QD` SS yields only `Cmax,u = 75.8–77.2 nM` (`0.077×` vs `1 µM`, `0.0077×` vs `10 µM`) with **hMDR1 efflux `10.0`** and `t1/2 ≈ 23–26 h`, while already triggering **cognitive worsening, hippocampal atrophy, falls/fractures, suicidality, ≥7% weight loss, angioedema/rash, BACE2 depigmentation, and toxic encephalopathy**. Dose escalation further erodes the **hERG margin (`9.0×` at 120 mg; `2.2×` at `1 µM` `Cmax,u`)**. Disqualify `nlrp3_BROAD_04614` unless redesigned free of BACE1/BACE2/hERG activity (`PMID:41465568`, `39948713`).