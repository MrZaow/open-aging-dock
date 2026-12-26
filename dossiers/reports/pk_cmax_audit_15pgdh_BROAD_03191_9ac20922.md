<!-- task_key=pk_cmax_audit:15pgdh_BROAD_03191 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-pro) -->

# Tier 10 Clinical PK & Cmax Audit — Ostarine (Enobosarm) vs. 15-PGDH (`HPGD`)

**Candidate ID:** `15pgdh_BROAD_03191` | **Target:** 15-Hydroxyprostaglandin dehydrogenase `[NAD(+)]` (`15-PGDH` / `HPGD`, UniProt `P15428`, `CHEMBL1293255`) | **Consensus Docking:** `-9.755 kcal/mol` (`md_verdict`: `null`) | **Development Phase:** Phase 3 (unapproved globally; zero FDA/EMA labels) | **Audit Verdict:** **`PK_LOW_EXPOSURE`** *(with secondary hard safety/dose-escalation block)*

---

## 1. Chemical Identity & Target Context

| Attribute | Verified Value | Source |
| :--- | :--- | :--- |
| Generic / Codes | Ostarine; Enobosarm (USAN/INN); GTx-024; MK-2866; S-22; VERU-024 | PubChem `CID 11326715`, `CHEMBL1738889` |
| CAS / UNII | `841205-47-8` / `O3571H3R8N` | PubChem `CID 11326715` |
| Formula / MW | `C19H14F3N3O3` / `389.33 g/mol` (`389.3` PubChem) | `CHEMBL1738889`, `CID 11326715` |
| InChIKey | `JNGVJMBLXIUVRD-SFHVURJKSA-N` | `CHEMBL1738889`, `CID 11326715` |
| SMILES (verified match) | `C[C@](O)(COc1ccc(C#N)cc1)C(=O)Nc1ccc(C#N)c(C(F)(F)F)c1` | `CHEMBL1738889` |
| Physicochemical | `XLogP 2.7` (ALogP `3.22`), `TPSA 106.14 Å²`, `HBD 2`, `HBA 5` (ChEMBL) / `8` (PubChem), Ro5 violations `0`, `QED 0.82` | `CHEMBL1738889`, `CID 11326715` |
| Canonical Target (`AR`) | `CHEMBL1871`: `Ki = 0.55 nM` (`CHEMBL5137058`/`PMID:35786895`), `Ki = 3.8 nM` / `IC50 = 3.8 nM` (`CHEMBL4411271`/`PMID:30525603`), `IC50 = 3.0 nM` / `Ki = 38.0 nM` (`CHEMBL5338730`/`PMID:36825758`), `Ki = 20.2 nM` (GST-hAR-LBD); HeLa transactivation `1.5 nM` (`AID:706411`) | ChEMBL & PubChem BioAssay |
| Direct `15-PGDH` Evidence | **0 assays** for enobosarm vs. `CHEMBL1293255` (ChEMBL) and **0** across 234 PubChem BioAssay rows (`CID 11326715`). Benchmark inhibitor **SW033291** (`CHEMBL4061483`): `Ki = 0.1 nM`, `IC50 = 1.23–2.53 nM`. | ChEMBL, PubChem BioAssay |
| Aging Rationale | `15-PGDH` inhibition restores aged `PGE2` signaling and regenerates aged skeletal muscle (`PMID:33303683`, `PMID:40513560`), cartilage (`PMID:41308124`), and healthspan (`PMID:42706321`). Note: `15-PGDH` is primarily peripheral (muscle, cartilage, liver, colon, lung), so CNS exposure is secondary for sarcopenia. | EuropePMC |

*Docking Caution:* `PMID:42450037` reports promiscuous AutoDock 4.2 binding for ostarine (`-10.42` to `-12.05 kcal/mol`) across AR, ER, PR, GR, and MR without energetic selectivity for AR — underscoring that `-9.755 kcal/mol` on `15-PGDH` does **not** substantiate sub-micromolar enzymatic inhibition.

---

## 2. Human Clinical & Translational Pharmacokinetics

**Regulatory Label Gap:** OpenFDA drug-label search returns HTTP 404 (no approved FDA/EMA label). Consequently, **human absolute bioavailability (`%F`), human food effect, human radiolabeled mass balance, and experimental human plasma protein binding (`fu`) are not publicly disclosed** in regulatory labels or open-access PubMed/PMC abstracts. Preclinical rat ADME, Phase I DDI, SEC sponsor disclosures, and clearly flagged secondary-cited PK metrics are triangulated below.

| PK Parameter | Value / Status | Evidence Tier & Citation |
| :--- | :--- | :--- |
| Standard Clinical Oral Dose | **Muscle/Sarcopenia/SUI/GLP-1 adjunct:** `1–3 mg` PO QD (`6 mg` tested in QUALITY). **Oncology (ER+/AR+ BC, mTNBC):** `9–18 mg` PO QD. *(Phase I SD studied up to `100 mg`.)* | ClinicalTrials.gov (`NCT00467844`, `NCT01355497`, `NCT02463032`, `NCT06282458`, `NCT07446998`); `PMID:22031847`, `PMID:38342115` |
| Oral Bioavailability (`%F`) | **Human:** Not publicly disclosed. **Rat:** "rapid and complete, with high oral bioavailability." **In vitro Caco-2:** `Papp A→B = 31.5 × 10⁻⁶ cm/s`, `B→A = 26.7 × 10⁻⁶ cm/s`, efflux ratio `0.848` (high permeability, minimal efflux). | `PMID:24074268` (rat); `CHEMBL4477199` (Caco-2) |
| Food Effect | **Human:** Not publicly disclosed for enobosarm. *(Structural arylpropionamide analog **bicalutamide** FDA label: no clinically significant food effect; analog reference only.)* | OpenFDA bicalutamide label (analog only) |
| Plasma Protein Binding (`fu`) | **Human:** Not publicly disclosed for enobosarm. **Sensitivity Bounds:** `fu = 0.01` (`99%` bound, conservative lipophilic arylpropionamide ceiling), **`fu = 0.04` (`96%` bound, FDA-labeled bicalutamide analog anchor)**, `fu = 0.10` (`90%` bound, permissive upper bound). Does not bind SHBG. | OpenFDA bicalutamide label (analog only); `PMID:22031847` |
| `Tmax` | **IR capsule:** `~1.0 h` (range `1.0–2.0 h`) *(secondary-cited from paywalled Coss 2016/Thevis 2017; primary full text not directly retrieved)*. **New MR tablet (Jul 2025):** delayed `Tmax`, secondary peak, **`25–33%` lower `Cmax`**, similar `AUC` vs. historical IR. | Secondary-cited (`PMID:27105861`, `PMID:27885819`); Veru Inc. SEC Form 10-K (2025-12-17) & 10-Q (2026-08-10) |
| Total `Cmax` (`3 mg` IR SD) | `~56.0 ng/mL` (range `53.1–123.0 ng/mL`) = **`143.8 nM`** (`0.144 µM`; range `136.4–315.9 nM`) *(secondary-cited; unverified in open primary XML)*. Linear SD PK reported `1–100 mg`. Est. MR `3 mg` SD: `37.5–42.0 ng/mL` (`96.4–107.9 nM`). | Secondary-cited (`PMID:27105861`, `PMID:27885819`, `PMID:24490605`); Veru 10-K (2025-12-17) |
| Terminal Half-Life (`t1/2`) | **Human:** `22.0 ± 5.8 h` (range `13.7–31.3 h`; broader review range `14–24 h`) *(secondary-cited)*. **Rat:** `0.6 h` (male), `16.4 h` (female); `CL = 117.7` (male) / `74.5` (female) mL/h/kg. | Secondary-cited (`PMID:27105861`, `PMID:24490605`); `PMID:24074268` (verified abstract) |
| `AUC` / Accumulation | Exact human `AUC₀–∞` in ng·h/mL not open-access. At `t1/2 = 22.0 h`, `τ = 24 h`, theoretical QD accumulation factor `Rac = 1/(1 − e^(−ln2/22 × 24)) = 1.88×` (range `1.44×` at `14 h` to `2.00×` at `24 h`). | Computed from `t1/2` |
| Metabolism & DDI Profile | Primary **`O`-glucuronidation** (`UGT1A1`/`UGT2B7` → `M6` ostarine-glucuronide, major circulating metabolite) + benzonitrile hydroxylation, ether cleavage, dealkylation, and **sulfation** (10 human metabolites incl. `hydroxybenzonitrile-ostarine-glucuronide` and proposed hepatotoxic **`cyanophenol-sulfate`**); minor `CYP3A4` oxidation. **Phase I DDI (`3 mg` SD, N=132):** itraconazole (200 mg) no effect; **rifampin (600 mg) `Cmax −23%`, `AUC∞ −43%`**; **probenecid (500 mg) GTx-024 `AUC∞ +50%`, glucuronide `AUC∞ +112%`**; celecoxib (200 mg) & rosuvastatin (10 mg) no clinically meaningful change (rosuvastatin AUC ratio `1.18`; `BCRP IC50 = 1.1 µM`, `OATP1B1` NI). | `PMID:27105861` (verified abstract), `PMID:39063049` (`PMC11277069`), `PMID:34164937` (`PMC8452302`), `PMID:37218811` |
| Excretion | **Human:** not quantitatively disclosed (renal excretion of parent + glucuronide/sulfate conjugates used in WADA doping control). **Rat (48 h, `[14C]`):** `~70%` feces (`49.3–64.6%` unchanged parent), `21–25%` urine (M8 `17.6%`, M3 `8–12%`, M4 `1.3–1.5%`, M6 `3.5–3.7%`). | `PMID:24074268`, `PMID:39063049` |
| BBB / Tissue Distribution | **In silico:** predicted unlikely to cross BBB on physicochemical properties (`TPSA = 106.14 Å²`; `PMID:23881885`). **Preclinical:** wide rat tissue distribution (`PMID:24074268`). **Human PD:** LH/FSH suppression in postmenopausal women at `3 mg QD` (`PMID:22031847`) implies hypothalamic-pituitary access (note median eminence/pituitary lack tight BBB). Human `Kp,uu,brain`/CSF **unreported**. | `PMID:23881885`, `PMID:24074268`, `PMID:22031847` |

---

## 3. Free Plasma Concentration (`Cmax,u`) & Target-Engagement Math

Using `MW = 389.33 g/mol` (`1 ng/mL = 1000 / 389.33 = 2.5685 nM`), `Cmax,u = Cmax,total × fu`, linear dose scaling from `3 mg` IR SD `Cmax = 56.0 ng/mL` (`143.8 nM`, secondary-cited), and steady-state `Rac = 1.8849×` (`t1/2 = 22.0 h`, `τ = 24 h`):

| Regimen (IR, Linear Scale) | `Cmax,total` (`ng/mL` / `nM` / `µM`) | Assumed `fu` | `Cmax,u` (`nM` / `µM`) | `Cmax,u / 100 nM` | `Cmax,u / 1 µM` | `Cmax,u / 10 µM` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `3 mg` SD (low–high range `53.1–123.0 ng/mL`) | `56.0` / `143.8` / `0.144` | `0.01` | `1.44` / `0.0014` | `0.014×` | `0.0014×` | `0.00014×` |
| `3 mg` SD *(analog anchor)* | `56.0` / `143.8` / `0.144` | `0.04` | `5.75` / `0.0058` | `0.058×` | `0.0058×` | `0.00058×` |
| `3 mg` SD (upper `123.0 ng/mL` outlier) | `123.0` / `315.9` / `0.316` | `0.04` | `12.64` / `0.0126` | `0.126×` | `0.0126×` | `0.00126×` |
| **`3 mg` QD SS** *(Sarcopenia / GLP-1)* | `105.6` / `271.2` / `0.271` | `0.01` | **`2.71`** / `0.0027` | **`0.027×`** | **`0.0027×`** | **`0.00027×`** |
| **`3 mg` QD SS** *(analog anchor)* | `105.6` / `271.2` / `0.271` | `0.04` | **`10.85`** / `0.0108` | **`0.108×`** | **`0.0108×`** | **`0.00108×`** |
| `6 mg` QD SS *(QUALITY high arm)* | `211.1` / `542.2` / `0.542` | `0.01` / `0.04` | `5.42` / `21.69` nM | `0.054×` / `0.217×` | `0.0054×` / `0.022×` | `0.00054×` / `0.0022×` |
| `9 mg` QD SS *(Oncology)* | `316.7` / `813.4` / `0.813` | `0.01` / `0.04` | `8.13` / `32.54` nM | `0.081×` / `0.325×` | `0.0081×` / `0.033×` | `0.00081×` / `0.0033×` |
| `18 mg` QD SS *(Oncology max)* | `633.3` / `1,626.6` / `1.627` | `0.01` / `0.04` | `16.27` / `65.08` nM | `0.163×` / `0.651×` | `0.0163×` / `0.065×` | `0.00163×` / `0.0065×` |
| `100 mg` SD *(Phase I ceiling, linear)* | `1,866.7` / `4,794.6` / `4.795` | `0.04` | `191.8` / `0.192` | `1.92×` | `0.192×` | `0.019×` |

**Key Pharmacologic Contrast:** At `3 mg QD SS`, `Cmax,u,ss` (`2.71–10.85 nM`) readily engages canonical **AR** (`Ki = 0.55–3.8 nM`, ratio **`0.71–2.85×`**), explaining robust muscle/SHBG/lipid pharmacodynamics at just `3 mg/day`. By contrast, `Cmax,u,ss` is **9×–37× below `100 nM`**, **92×–369× below `1 µM`**, and **920×–3,690× below `10 µM`** — and Veru's planned MR tablet reduces `Cmax` a further `25–33%`. Even at `18 mg QD SS` (`6×` sarcopenia dose), `Cmax,u,ss / 100 nM ≤ 0.65×`. Only if enobosarm inhibits `15-PGDH` with single-digit nanomolar potency (`IC50 ≤ 10 nM`, unmeasured and improbable for an unoptimized scaffold) would `3 mg QD` achieve meaningful target occupancy.

---

## 4. ClinicalTrials.gov Landscape (17 Registered Studies)

| NCT ID | Phase / Status / N | Indication & Enobosarm Dose | Key Outcome / Safety Notes |
| :--- | :--- | :--- | :--- |
| `NCT07446998` | Ph 2 / `ACTIVE_NOT_RECRUITING` / 239 | Obesity, mobility disability, HOMA-IR (`3 mg` QD + semaglutide × `476 d`) | PLATEAU study (started 2026-03-26; IDMC continue Dec 2026; interim Q1 2027, primary comp 2027-10) |
| `NCT06282458` | Ph 2b / `COMPLETED` / 168 | Obesity / GLP-1 muscle loss (`3` or `6 mg` QD + semaglutide × `16 wk`) | QUALITY (`PMID:40320499`, `PMID:42415595`): weight loss `−4.7` vs `−4.4 kg`; lean mass `%` of loss **`31.9%` vs `9.4%`**; ≥10% SCP loss `42.6%` vs `19.4%`; no Hy's law DILI/PSA↑ (Veru 10-K 2025) |
| `NCT01355484` / `NCT01355497` | Ph 3 / `COMPLETED` / 321 & 330 | NSCLC cachexia (`POWER1` taxane / `POWER2` non-taxane, `3 mg` QD × `147 d`) | Failed regulatory approval; LBM improved but stair climb power equivocal (`PMID:27138015`, `PMID:32476495`, `PMID:33759397`) |
| `NCT00467844` | Ph 2 / `COMPLETED` / 159 | Cancer cachexia (`1` or `3 mg` QD × `113 d`) | `PMID:23499390` (`PMC4898053`): LBM `+1.5 kg` (`1 mg`, `p=0.0012`), `+1.0 kg` (`3 mg`, `p=0.046`) vs `+0.02 kg` placebo |
| *(No NCT shown)* | Ph 2 / `COMPLETED` / 120 | Healthy elderly >60 y & postmenopausal (`0.1–3 mg` QD × `86 d`) | `PMID:22031847` (`PMC3177038`): LBM `+1,246 g` (`p<0.001`), HOMA-IR `−27.5%` (`p=0.013`), **HDL `−27%`**, **SHBG `−61%` (M) / `−80%` (F)**, **ALT >ULN 8/96 (1 d/c `4.2× ULN`)** |
| `NCT03241342` / `NCT02658448` | Ph 2 / `COMPLETED` / 491 & 19 | Postmenopausal stress urinary incontinence (`1` or `3 mg` QD) | Primary endpoint not met in `NCT03241342`; ALT↑ `2/326` (`NCT03241342`), `1/19` (`NCT02658448`); 5 vs 4 SAEs incl. MI/CVA (`PMID:37218811`) |
| `NCT02463032` | Ph 2 / `COMPLETED` / 136 | ER+/AR+/HER2− breast cancer (`9` or `18 mg` QD) | `PMID:38342115`: CBR24 `32%` / `29%`; **Gr 3–4 drug-related AEs `8%` (`9 mg`) / `16%` (`18 mg`)**, transaminase↑ `4%` / `3%`, hypercalcemia `3%` / `3%` |
| `NCT04869943` / `NCT05065411` | Ph 3 / `TERMINATED` / 52 & 5 | ER+/AR+/HER2− mBC (`9 mg` mono; combo w/ abemaciclib) | Terminated (not active) |
| `NCT02368691`, `NCT01616758`, `NCT02971761`, `NCT03264651` | Ph 1–2 / 9–32 | AR+ TNBC (`18 mg`), mBC (`9 mg`), breast density (`9 mg` + anastrozole) | `NCT02971761` (`PMID:33141975`): CBR16 `25%` + pembrolizumab |

*(3 additional Phase 2 studies withdrawn with n=0: `NCT02746328`, `NCT03508648`, `NCT03566290`.)*

---

## 5. Safety, Off-Target & Dose-Escalation Block Analysis

Although `3 mg QD` is being evaluated chronically (up to 476 d in `NCT07446998`), **escalating dose (`~50–100+ mg/day`) to reach hypothetical `15-PGDH` exposure (`≥100 nM` unbound) is strictly blocked by multiple clinical liabilities**:

- **Hepatotoxicity / DILI:** Controlled trials show reversible transaminitis (`7.1%` mean ALT↑ across SARM trials, `PMID:37218811`; `6/24` ALT↑ in 3 mg group of Dalton 2011; `3–4%` Gr 3–4 transaminase↑ at `9–18 mg QD`, `PMID:38342115`). Real-world/unregulated use causes severe cholestatic/hepatocellular **DILI**: `PMID:34368386` (TB `19.9 mg/dL`), `PMID:35655632` (ALT `346 IU/L`), `PMID:37871633` (TB `>30 mg/dL`, required 5 MARS albumin dialysis sessions), `PMID:37501938` (TB `43.3 mg/dL`, bile cast nephropathy, multi-SARM), `PMID:42975779` (TB `15.6 mg/dL`, multi-PED). Proposed reactive metabolite: **`cyanophenol-sulfate`** (`PMID:39063049`). In vitro HepG2 cytotoxicity `MEC = 21.8 µM`, `AC50 = 32.8 µM` (`CHEMBL1738889`).
- **Cardiometabolic & Endocrine Suppression:** At just `3 mg QD` (`PMID:22031847`), HDL fell **`−27%`** (`p < 0.001`), SHBG fell **`−61%` (men) / `−80%` (women)** (far exceeding 600 mg/wk IM testosterone enanthate `−31%`), total T in men fell `−6.86 nmol/L` (`p < 0.001`, free T unchanged), and postmenopausal LH/FSH fell significantly. Notably, the FDA previously requested a dedicated **cardiovascular safety study** to advance enobosarm into Phase 3 sarcopenia (`PMID:32476495`).
- **Confounding AR Agonism:** Any true `15-PGDH` effect in muscle would be completely confounded by `0.55–3.8 nM` AR activation (non-aromatizable; long-term bone/vascular/sexual risks noted in `PMID:41079187`).
- **Regulatory & Market Integrity:** Unapproved globally; **FDA issued public warnings** against SARMs in bodybuilding products (2017/2023) citing liver injury, MI, and stroke (`PMC10847181`); **WADA S1.2 prohibited** (`PMID:38467244`); only `23/44` (`52%`) internet "SARM" products contained labeled SARMs (`PMID:29183075`).

---

## 6. Final Verdict & Translational Recommendation

**Verdict: `PK_LOW_EXPOSURE`**

At clinically studied chronic oral doses (`3 mg QD`), ostarine (enobosarm) yields **`Cmax,u ≈ 1.4–5.8 nM` (SD) / `2.7–10.8 nM` (SS)** (`fu = 0.01–0.04` analog sensitivity bounds) — **9×–37× below `100 nM`**, **92×–369× below `1 µM`**, and **920×–3,690× below `10 µM`** — while zero experimental bioactivity exists against human `15-PGDH` (`P15428`). Although ongoing `NCT07446998` demonstrates `3 mg QD` is being tested chronically for AR-mediated muscle preservation alongside semaglutide, **dose escalation to engage a non-canonical `15-PGDH` site is precluded by a hard safety/confounding block** (DILI, `−27%` HDL, `−61–80%` SHBG, AR hyper-saturation, FDA warnings, unapproved status). **Required gate before any repurposing advancement:** direct biochemical `IC50`/`Ki` profiling on recombinant human `15-PGDH` (`P15428`) plus experimental human plasma protein binding (`fu`) and `NAD+`-competition kinetics. Only if validated `IC50 ≤ 10 nM` *with* orthogonal separation from AR would re-evaluation be warranted; otherwise, **deprioritize** in favor of selective `15-PGDH` inhibitors (e.g., SW033291-class/clinical PGDHi).

*Key Citations:* `PMID:27105861`, `PMID:27885819`, `PMID:24490605`, `PMID:24074268`, `PMID:22031847` (`PMC3177038`), `PMID:23499390` (`PMC4898053`), `PMID:27138015` (`PMC4853438`), `PMID:38342115`, `PMID:33141975` (`PMC7873338`), `PMID:39063049` (`PMC11277069`), `PMID:34164937` (`PMC8452302`), `PMID:37218811` (`PMC10204391`), `PMID:38059982` (`PMC10847181`), `PMID:34368386`, `PMID:35655632`, `PMID:37871633`, `PMID:37501938`, `PMID:42975779`, `PMID:32476495`, `PMID:33759397`, `PMID:41079187`, `PMID:40320499`, `PMID:42415595`, `PMID:33303683`, `PMID:42706321`, `PMID:42450037`, `PMID:23881885`, `PMID:29183075`, `PMID:38467244`, `CHEMBL1738889`, `CHEMBL1293255`, `CHEMBL4061483`, `P15428`, Veru Inc. SEC Form 10-K (2025-12-17), 10-Q (2026-08-10), 8-K (2026-12-08).