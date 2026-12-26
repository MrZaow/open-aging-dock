<!-- task_key=pk_cmax_audit:15pgdh_BROAD_03542 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-pro) -->

# Tier 10 Clinical Pharmacokinetics Audit (`pk_cmax_audit`) — Pranlukast vs. 15-PGDH (`HPGD`)

**Candidate:** `15pgdh_BROAD_03542` (`pranlukast`, `ONO-1078`) | **Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH` / `HPGD` / `PGDH1` / `SDR36C1`; UniProt `P15428`, `HGNC:5154`, `CHEMBL1293255`) | **Consensus Docking:** `-9.954 kcal/mol` | **Verdict:** **`PK_LOW_EXPOSURE`**

---

## 1. Executive Summary & Regulatory Status

Pranlukast is a launched, first-in-class oral cysteinyl leukotriene receptor 1 (`CysLT1`, `HSA:10800`) antagonist developed by Ono Pharmaceutical and **first approved in Japan in 1995** (Onon, PMDA/JAPIC; ATC `R03DC02`, KEGG `D02732` hydrate / `D08408` INN), with subsequent marketing in Korea and other Asian markets for bronchial asthma and allergic rhinitis. It is **not FDA-approved and not EMA-approved** (no DailyMed or EMA SmPC exists; primary prescribing data derive from the Japanese PMDA/JAPIC *Onon* package insert and Interview Form).

Despite strong *in silico* docking (`-9.954 kcal/mol`) and >30 years of chronic clinical safety data, **zero experimental bioactivity records exist for pranlukast against human 15-PGDH (`CHEMBL1293255`)** in ChEMBL or PubMed. At the standard adult regimen (**225 mg PO BID after meals**), extreme plasma protein binding (**99.7–99.8%**, primarily HSA; `fu = 0.002–0.003`) clamps peak unbound plasma concentration to **`Cmax,u = 2.67–4.00 nM`** (`0.0027–0.0040 uM`). This covers on-target `CysLT1` (`IC50 = 0.8–4.3 nM`, `Cmax,u/IC50 = 0.62–5.00x`), validating the free-drug calculation, **but falls 25–37-fold short of 100 nM, 250–375-fold short of 1 uM, and 2,499–3,748-fold short of 10 uM**. Saturable oral absorption above 450 mg (`PMID:9010703`) and BCS Class II solubility limits prevent dose escalation into target-engaging plasma exposures.

---

## 2. Chemical & Physicochemical Identity

| Property | Value | Source |
| :--- | :--- | :--- |
| ChEMBL ID (parent / hydrate) | `CHEMBL21333` (max phase 4, 1995) / `CHEMBL3810125` | ChEMBL |
| DrugBank / KEGG / CAS | `DB01411` (`DB12474` hydrate) / `D02732`, `D08408` / `103177-37-3` (anhydrous), `150821-03-7` (hemihydrate) | DrugBank, KEGG |
| Formula / MW / InChIKey | `C27H23N5O4` / `481.51 g/mol` (hemihydrate `490.51 g/mol`) / `NBQKINXMPLXUET-UHFFFAOYSA-N` | ChEMBL |
| Canonical SMILES | `O=C(Nc1cccc2c(=O)cc(-c3nn[nH]n3)oc12)c1ccc(OCCCCc2ccccc2)cc1` | Task / ChEMBL |
| `ALogP` / `TPSA` / `QED` | `4.63` / `123.00 Å²` / `0.29` (HBD `2`, HBA `7`, RTB `9`, 5 aromatic rings, Ro5 violations `0`) | ChEMBL |
| Acidic group / predicted `pKa` | 5-substituted tetrazole (anionic at pH 7.4); predicted `pKa ~4.96` | Literature |
| Biopharmaceutics profile | BCS Class II; solubility-epithelial membrane permeation-limited (`SL-E`) | `PMID:41087674` |

---

## 3. Clinical Dosing & Human Pharmacokinetic Parameter Table

| PK Parameter | Value / Estimate | Condition / Notes | Source |
| :--- | :--- | :--- | :--- |
| **Standard Adult Regimen** | **225 mg PO BID** (`450 mg/day`), after breakfast & dinner | Two `112.5 mg` capsules or one `225 mg` tablet (*Onon*) | PMDA/JAPIC *Onon* |
| **Absolute Oral `%F` (human)** | **Not established** (no IV formulation) | Mass-balance minimum absorbed fraction **`Fa >= 12.5%`** (fed human); rat absolute `%F ≈ 4.3%` | NIH/PMC dissolution/PK literature |
| **Food Effect** | **Positive**; fed/fasted AUC ratio **`1.3`** | `FeSSIF/FaSSIF` solubility `9.1x` (`μFlux` `CD` `20x`, flux `2.4x`), partly offset by reduced free fraction in bile micelles | `PMID:41087674`; *Onon* IF |
| **Chronopharmacology** | Evening dosing: **`AUC0-t +56%`**, `Tmax +2.5 h`, **`Cmax +14%`** | 300 mg, n=12 males, high-fat meal; steady-state evening trough up to **14x** morning trough | `PMID:9296325`; `PMID:9010703` |
| **Dose Proportionality** | Increases up to **450 mg**, flattens **>450 mg** | 112.5–675 mg single & q12h repeat (n=48); lag-time + secondary peaks | `PMID:9010703` |
| **`Cmax,total` (225 mg single, fed)** | **`642.3 ± 151.0 ng/mL`** (`1.334 uM` / `1,333.9 nM`) | Healthy adults (n=5); `-1 SD` to `+1 SD`: `491.3–793.3 ng/mL` (`1,020–1,648 nM`) | PMDA/JAPIC *Onon* label |
| **`Tmax`** | **`5.0–5.2 h`** (range `2–6 h`) | Delayed absorption with frequent secondary peaks | *Onon* label; `PMID:9010703` |
| **`AUC0-∞` (225 mg single, fed)** | **`2,348.7 ng·h/mL`** (`4.878 uM·h`) | Repeat-dose accumulation up to **`1.6x`** AUC (`~3,758 ng·h/mL`) | *Onon* label; `PMID:9010703` |
| **Plasma Protein Binding (`fu`)** | **`99.7–99.8%`** (`fu = 0.002–0.003`) | *In vitro* ultrafiltration; HSA `~99.7%`, α1-AGP `97.5–98.0%` | PMDA/JAPIC *Onon* IF |
| **`Cmax,u` (225 mg single, fed)** | **`2.67–4.00 nM`** (`0.0027–0.0040 uM`) | Mean `Cmax,total * fu`; ±1 SD envelope: `2.04–4.94 nM` | Derived (see §4) |
| **`Cmax,u` (SS 1.6x upper bound)** | **`4.27–6.40 nM`** (`0.0043–0.0064 uM`) | Conservative peak if `Cmax` scales with 1.6x AUC accumulation (`1,028 ng/mL`) | Derived (`PMID:9010703`) |
| **`Cavg,u,0-12h` (single / 1.6x SS)** | **`0.81–1.22 nM`** / **`1.30–1.95 nM`** | From `AUC0-∞ / 12 h = 406.5 nM` total (single) | Derived |
| **Half-life (`t1/2`)** | **`1.1–1.2 h`** (single dose) | Longer apparent terminal phase detectable on repeat q12h dosing | *Onon* label; `PMID:9010703` |
| **`Vd/F` and `CL/F`** | `Vd/F ~1.53 L/kg`; `CL/F ~1.14 L/h/kg` (adults) | Children 3–14 y: `1.81 L/h/kg`. Derived `225 mg / 2.349 mg·h/L = 95.8 L/h` vs. popPK `16.4 L/h` (IIV `30.1%`) in asthmatics (`PMID:19703064`) | KEGG/popPK; `PMID:19703064` |
| **Age / Sex Effect** | Elderly (70.4 y) : young (30 y) GMR `AUC = 1.00`, `Cmax = 0.93` | 300 mg post-breakfast (n=37); no significant age or sex difference | `PMID:8880285` |
| **Metabolism (CYP / UGT)** | **CYP3A4** major CYP (`HSA:1576`) + non-CYP/hydroxylation & **UGT glucuronidation** | Ketoconazole & anti-CYP3A4 Ab inhibit `<50%` *in vitro* (`PMID:19336906`); clarithromycin 200 mg BID × 7 d: `AUC GMR = 1.06`, `Cmax GMR = 1.17` (`PMID:19122337`) | `PMID:19336906`; `PMID:19122337` |
| **CYP / Transporter DDI** | Reversible CYP2C9 `Ki = 3.82–3.9 uM`, CYP3A4 `Ki = 4.1 uM`; `MRP4 IC50 = 2.7 uM` | `[I]in,max,u/Ki = 0.004` (2C8/9) & `0.003` (3A4) — ~300x margin (`PMID:19336906`). Also inhibits `SLC19A1/SLC46A1` (low-uM class range, `PMID:42716456`) and `MRP2/3 > 133 uM` (`CHEMBL21333`) | `PMID:15370959`; `PMID:19336906`; `PMID:42716456` |
| **Excretion (72 h)** | **`~98.9%` feces**, **`~0.24%` urine** | Urinary fraction predominantly glucuronide of hydroxylated metabolite | PMDA/JAPIC *Onon* IF |
| **BBB / Tissue Distribution** | **Human BBB/CSF: No data** (`該当資料なし` in IF) | Rat `14C`: GI tract, plasma, liver, kidney, mesenteric lymph nodes. LC-MS/MS in mice detects brain drug peaking ~1 h (likely low `Kpuu` given `TPSA 123 Å²`, acidic tetrazole, `fu ~0.002`) | *Onon* IF; `PMID:24229499` |

*Discrepancy note on `CL/F`:* The single-dose *Onon* label (`AUC0-∞ = 2,348.7 ng·h/mL` at `225 mg`) implies `CL/F = 95.8 L/h` (comparable to `1.14 L/h/kg` × `70 kg = 79.8 L/h`). By contrast, a 1-compartment popPK model in 50 asthmatics dosed 225 mg BID × 4 d reported `CL/F = 16.4 L/h` (`PMID:19703064`). Even adopting that extreme `CL/F = 16.4 L/h` sensitivity scenario (`AUCss,tau = 13,720 ng·h/mL`, `Cavg,total = 2,374 nM`), **`Cavg,u` at `fu = 0.003` would still be only `7.12 nM`** (`4.75 nM` at `fu = 0.002`) — confirming the low-exposure verdict holds across every PK dataset.

---

## 4. Free-Concentration Arithmetic & 15-PGDH Target-Engagement Audit

Using anhydrous molecular weight **`MW = 481.51 g/mol`**:

- `Cmax,total = 642.3 ng/mL = 642.3 ug/L / 481.51 g/mol = 1.3339 uM = 1,333.9 nM`
- `Cmax,u (fu = 0.002, 99.8% bound) = 1,333.9 nM × 0.002 = 2.668 nM (0.00267 uM)`
- `Cmax,u (fu = 0.0025, 99.75% bound) = 1,333.9 nM × 0.0025 = 3.335 nM (0.00333 uM)`
- `Cmax,u (fu = 0.003, 99.7% bound) = 1,333.9 nM × 0.003 = 4.002 nM (0.00400 uM)`
- `1.6x SS upper bound (1,027.7 ng/mL = 2,134.3 nM): Cmax,u = 4.27–6.40 nM`
- `450 mg linear-scaled sensitivity (1,284.6 ng/mL = 2,667.9 nM): Cmax,u = 5.34–8.00 nM` (saturable absorption above 450 mg makes further linear scaling unlikely)

### Target-Engagement Ratios (`Cmax,u / IC50`) & Fractional Occupancy (`Cmax,u / (Cmax,u + IC50)`)

| Target / Scenario | Potency (`IC50` / `Ki`) | `Cmax,u / IC50` (`fu=0.002–0.003`) | Peak Occupancy (%) | `Cmax,tot` Needed for 50% Occ. | Fold Over Clinical `Cmax,tot` |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Ref: Human `CysLT1` (`CHEMBL1798`)** | **`0.8 nM`** (dU937) | **`3.33–5.00x`** | **`76.9–83.3%`** | `0.13–0.19 ug/mL` | `0.2–0.3x` *(on-target valid.)* |
| **Ref: Human `CysLT1` (`CHEMBL1798`)** | **`4.3 nM`** | **`0.62–0.93x`** | **`38.3–48.2%`** | `0.69–1.04 ug/mL` | `1.1–1.6x` *(on-target valid.)* |
| **15-PGDH benchmark (potent)** | **`100 nM`** | **`0.0267–0.0400x`** | **`2.60–3.85%`** | `16.1–24.1 ug/mL` | **`25.0–37.5x`** |
| **15-PGDH benchmark (typical hit)** | **`1 uM` (`1,000 nM`)** | **`0.0027–0.0040x`** | **`0.27–0.40%`** | `160.5–240.8 ug/mL` | **`249.9–374.8x`** |
| **15-PGDH benchmark (weak hit)** | **`10 uM` (`10,000 nM`)** | **`0.00027–0.00040x`** | **`0.027–0.040%`** | `1,605–2,408 ug/mL` | **`2,499–3,748x`** |
| Known off-target: `MRP4` (`CHEMBL1743128`) | `2.7 uM` | `0.0010–0.0015x` | `0.10–0.15%` | `433–650 ug/mL` | `675–1,012x` |
| Known off-target: `CysLT2` (`CHEMBL4330`) | `3.62 uM` | `0.00074–0.0011x` | `0.07–0.11%` | `581–871 ug/mL` | `905–1,357x` |
| Known off-target: `GPR17` (`CHEMBL1075162`) | `4.06 uM` (`Ki`) | `0.00066–0.00099x` | `0.07–0.10%` | `652–977 ug/mL` | `1,015–1,522x` |

**Eicosanoid Pathway Nuance (`SLCO2A1`/PGT vs. Direct `15-PGDH`):** Pranlukast has **no measured activity on 15-PGDH (`HPGD`)**. However, screening 636 FDA-approved drugs identified pranlukast as one of five non-prostaglandin agents causing **`>90%` inhibition of PGE2 uptake by the prostaglandin transporter `OATP2A1/SLCO2A1` (PGT)** (`PMID:28479361`; exact `IC50` not stated in abstract). Because `SLCO2A1` imports extracellular PGE2 for intracellular catabolism by 15-PGDH, dual or indirect PGE2 elevation via PGT blockade is biologically plausible *in vitro* or **locally in the GI lumen** (high local drug concentration post-oral dose) — yet systemic plasma `Cmax,u` (`2.7–4.0 nM`) is likely insufficient to engage `SLCO2A1` systemically unless its potency is low-nanomolar. Furthermore, ChEMBL shows no `PTGS1/COX-1` potency (`AC50 = 26.7 / >30 uM`).

---

## 5. ClinicalTrials.gov & Aging / Longevity Translation

Querying ClinicalTrials.gov v2 for both `pranlukast` and `ONO-1078` returns **5 registered trials — zero targeting aging, longevity, sarcopenia, Alzheimer's disease, or fibrosis**:

| NCT ID | Status | Phase | N | Sponsor / Condition | Relevance |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `NCT00127647` | COMPLETED | Phase 3 | 1,375 | Organon — Seasonal allergic rhinitis | Note: title lists `MK0476` (montelukast); pranlukast indexed/comparator |
| `NCT01539304` | COMPLETED | Phase 3 | 245 | SamA Pharm — Pediatric perennial AR (24 mo–15 y) | *CITUS Dry Syrup* |
| `NCT07231861` | COMPLETED | Phase 1 | 62 | AJU Pharm — Asthma / PAR (2025–2026) | Fasting single-dose BE (`AJU-R713` vs `R713R`) |
| `NCT03826485` | UNKNOWN | Phase 1 | 48 | SamA Pharm — Healthy males (19–40 y) | PK of PRIC vs pranlukast dry syrup |
| `NCT00410735` | COMPLETED | Phase 3 | 495 | Ono Pharm — Chronic sinusitis (15–74 y) | Approved ENT inflammatory indication |

Japanese registries (`jRCT`/`UMIN`) similarly list pranlukast only for asthma/rhinitis or as an active comparator. All aging/degenerative leads remain **preclinical or small open-label studies** (e.g., oral 0.4–0.8 mg/kg × 4 wk reversing Aβ1-42 cognitive deficits in mice, `PMID:24229499`; post-thrombotic vein wall fibrosis via α6β1 integrin, `PMID:42697433`; airway TGF-β remodeling, `PMID:29031615`; chondrocyte `GPR17` OA model, `PMID:32805694`; open-label epilepsy add-on, n=50, `PMID:22571867`).

---

## 6. Clinical Safety & Pharmacovigilance

Pranlukast is **generally well tolerated chronically** — **not** blocked by toxicity (`PK_SAFETY_BLOCK` ruled out):
- **WHO VigiAccess (2002–Aug 2025, `PMID:42745939`):** 2,109 pranlukast ICSRs (5.6% of 37,621 LTRA ICSRs; 2,724 ADR entries). **GI disorders** dominate (`n=809`, `29.7%`). Neuropsychiatric PT reporting odds ratios (`0.03–1.82`) are far lower than montelukast (`1.22–19.41`; nightmares `ROR 45.89`), and hepatobiliary disproportionality concentrates in zafirlukast (`ROR 5.87`).
- **Korean Claims & KAERS (`PMID:39299666`, `PMID:35278057`):** 10-year claims analysis found a modest 6-month neuropsychiatric event association (`OR = 1.25`, 95% CI `1.15–1.35`; montelukast `1.31`), elevated in older/comorbid adults (suicide NS in multivariate analysis); KAERS ADR/prescription ratio was highest in the elderly.
- **Labeling & Class Warnings:** *Onon* lists rare serious ADRs: shock/anaphylaxis, leukopenia/thrombocytopenia, hepatic dysfunction (AST/ALT elevation), interstitial/eosinophilic pneumonia, and rhabdomyolysis. EGPA (Churg-Strauss) signals appear across LTRAs (`PMID:41801966`, median TTO `233 d`; 11/95 literature cases for pranlukast, `PMID:42969448`), likely confounded by steroid tapering. Folate/antifolate transporter inhibition (`SLC19A1/SLC46A1`, `PMID:42716456`) warrants caution with methotrexate/pemetrexed (mainly GI lumen). Pregnancy cohort data show no major signal (`PMID:35538631`).

---

## 7. Verdict & Translational Recommendation

**Verdict: `PK_LOW_EXPOSURE`**

1. **Why not `PK_REACHABLE_CHRONIC` or `PK_PULSE_ONLY`?** Even at peak post-prandial plasma concentration (`225 mg BID`), `Cmax,u` (`2.67–4.00 nM`; `4.27–6.40 nM` at 1.6× accumulation) reaches only **`2.7–4.0%`** of a `100 nM` `IC50` and **`0.27–0.40%`** of `1 uM` — far below even a pulsed-engagement threshold (`≥0.3–1.0x`), compounded by `t1/2 ≈ 1.1–1.2 h` and high `TPSA` (`123 Å²`) / anionic tetrazole limiting CNS exposure.
2. **Go/No-Go Experimental Gate:** Only advance pranlukast for `15-PGDH` if a direct biochemical assay against recombinant human `15-PGDH` (`P15428`) returns **`IC50 <= 2–5 nM`** (comparable to `CysLT1`), **and** separately deconvolute `SLCO2A1`/PGT-mediated PGE2 accumulation (`PMID:28479361`). Otherwise, deprioritize oral repurposing; consider only local/inhaled/formulation-enhanced approaches or scaffold redesign reducing HSA binding (`fu`) and `TPSA`.

### Verified References
`CHEMBL21333` | `CHEMBL3810125` | `CHEMBL1293255` | `CHEMBL1798` | `CHEMBL4330` | `CHEMBL1075162` | `CHEMBL1743128` | UniProt `P15428` | KEGG `D02732`/`D08408` | `PMID:9010703` | `PMID:8880285` | `PMID:9296325` | `PMID:19122337` | `PMID:19703064` | `PMID:19336906` | `PMID:15370959` | `PMID:41087674` | `PMID:28479361` | `PMID:42716456` | `PMID:42745939` | `PMID:39299666` | `PMID:35278057` | `PMID:41801966` | `PMID:42969448` | `PMID:42697433` | `PMID:24229499` | `PMID:22571867` | `PMID:32805694` | `PMID:29031615` | `PMID:35538631` | `NCT00127647` | `NCT01539304` | `NCT07231861` | `NCT03826485` | `NCT00410735`.