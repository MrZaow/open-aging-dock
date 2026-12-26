<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL1697771 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-pro) -->

# PK / `Cmax,u` Audit: Rebamipide (`CHEMBL1697771`) → 15-PGDH (`P15428`)

> **VERDICT: `PK_LOW_EXPOSURE`** *(systemic conventional oral; GI-local exception & SA001 prodrug caveat)*

Rebamipide (`OPC-12759`; *Mucosta®*) is a BCS Class IV gastroprotective agent approved in JP/KR/CN (**not US FDA-approved**; OpenFDA 404). Despite favorable docking to 15-hydroxyprostaglandin dehydrogenase [NAD(+)] (**15-PGDH**, `CHEMBL1293255`, UniProt `P15428`; `-9.781 kcal/mol`), **no direct experimental 15-PGDH `IC50`/`Ki` exists** in ChEMBL. Standard oral dosing (**100 mg TID**, 300 mg/day) gives `%F < 10%`, high PPB (**98.4%–98.6%**, `fu = 0.014–0.016`), and short `t1/2 ≈ 1.9–2.0 h`, yielding **unbound `Cmax,u = 8.92 nM` (`8.33–9.52 nM`)** and **`Cavg,u = 4.67 nM`**. Absorption plateaus near **`Cmax,u = 10.23 nM`** at 600 mg PO—**11.2- to 1,121-fold below** `100 nM`–`10 µM` `IC50` benchmarks—ruling out systemic aging target engagement with conventional tablets. Safety is benign (no `PK_SAFETY_BLOCK`).

## 1. Identity, Regulatory Status & Dosing

| Field | Verified Value | Source |
| :--- | :--- | :--- |
| **IDs / Codes** | `CHEMBL1697771` · CID `5042` · KEGG `D01121` · ATC `A02BX14` · UNII `LR583V32ZR` · `OPC-12759` | ChEMBL, PubChem, KEGG |
| **CAS** | `90098-04-7` / `111911-87-6` (JP19/KEGG); both map to CID `5042` | PubChem, KEGG |
| **SMILES / InChIKey** | `O=C(NC(Cc1cc(=O)[nH]c2ccccc12)C(=O)O)c1ccc(Cl)cc1` / `ALLWOAVDORUJLA-UHFFFAOYSA-N` | ChEMBL (racemic) |
| **Formula / MW** | `C19H15ClN2O4` · **370.79 g/mol** (exact `370.0720347 Da`) | ChEMBL, PubChem |
| **PhysChem** | Acid **`pKa 3.38`**; ALogP `2.61` (XLogP `2.4`); TPSA `99.26` (`95.5`) Å²; HBD `3`, HBA `3–4`, RTB `5`; Ro5 `0`; QED `0.64`; **BCS IV** | ChEMBL, PubChem, `PMID:40094150`, `PMID:22060284` |
| **Approval / Phase** | Marketed JP (JP19), KR (MFDS), CN (NMPA); ChEMBL `max_phase: 3` (`withdrawn: False`); **not FDA-approved** | KEGG `D01121`, OpenFDA 404 |
| **Clinical Regimens** | **100 mg IR TID (300 mg/d)**; **150 mg SR BID** (`AD-203`/*Mucotra® SR*); high-dose GI **300 mg TID (900 mg/d)**; topical **2% eye drops QID**; **2%–4% oral liquid**; **60–300 mg enema** | `PMID:20110013`, `PMID:33827990`, `PMID:25874951`, `PMID:24246575`, `PMID:28476132`, `NCT00463151` |

## 2. Human PK Parameters & Dose-Ceiling Table

| Parameter | 100 mg Oral IR Reference (Mean ± SD / Range) | Arithmetic / Notes | Source |
| :--- | :--- | :--- | :--- |
| **Oral `%F`** | **<10%** (human); rat IV/PO `4.8%` | BCS IV: low pH solubility, permeability, mucus binding, efflux | `PMID:22060284`, `30604333`, `32615260`, `15521332` |
| **`Cmax,total`** | **220.57±107.48 ng/mL** (**594.9 nM** / **0.595 µM**) | `220.57/370.79×1000=594.87 nM` (CV 48.7%); JP BE: `216.19` tab, `241.82` gran | `PMID:20110013` (`NCT00997789`), `17536891` |
| **PPB / `fu`** | **98.4%–98.6%** → **`fu = 0.014–0.016`** (mid `0.015`) | Anionic carboxylate (`pKa 3.38`) albumin binding | `PMID:40094150` (citing `20528113`) |
| **`Cmax,u`** | **8.92 nM** (`8.33–9.52 nM` / **0.0089 µM**) | `594.87×0.015=8.92` (`×0.014=8.33`; `×0.016=9.52`) | Calculated |
| **`AUC`** | **`AUC0-∞ 923.58±423.21 ng·h/mL`** | Test `851.68`; JP `AUC0-24h`: `873.55` tab / `912.82 µg·h/L` gran | `PMID:20110013`, `17536891` |
| **`Tmax` / Profile** | **2.10±0.76 h** (tab); `2.4–2.5 h` (JP) | Double peaks, 2.6–3.3× IIV; jejunum>ileum>duodenum>colon | `PMID:20110013`, `17536891`, `28316019`, `32615260` |
| **`t1/2`** | **1.93±0.49 h** (`1.94–1.97 h` JP) | Terminal tail 1.85–21.72 h (48 h LC-MS/MS); MRT `2.35–3.77 h` | `PMID:20110013`, `17536891`, `36678630` |
| **`CL/F`, `Vz/F`** | **`108.3 L/h`** (`1,805 mL/min`); **`301.5 L`** | `Dose/AUC`; at `F=0.07`: `CL≈7.6 L/h`, `Vz≈21.1 L` (rat `Vss 0.3 L/kg`) | Calculated, `PMID:15521332` |
| **`Cavg,u` / `Cmin,u`** | **`4.67 nM`** / **≈1.07 nM** (100 mg TID, `τ=8 h`) | `923.58/8=115.4 ng/mL` (`311.4 nM`); 5.9 h decay→`26.5 ng/mL` | Calculated |
| **Food Effect** | Delayed `Tmax`, ↓`Cmax` (~33%), **≈no `AUC` shift** | SA001: `Tmax 0.5–1→2–2.5 h`, fasted `Cmax` ~50% > fed | `PMID:40094150`, `32615260`, `36678630` |
| **Metabolism/DDI** | **Minimal first-pass; slight `CYP3A4`** | 8-OH (major)/6-OH (`Km 1.35 mM`, `Vmax 0.32 nmol/min/mg`). No CYP1A2/2C9/2C19/2D6/2E1/3A4 inhibition (≤0.5 mM) | `PMID:12162853`, KEGG `D01121`, `40094150` |
| **Excretion** | **~10% oral dose unchanged in urine**; rest fecal | At `%F≤10%`, renal excretion dominates absorbed clearance | `PMID:40094150` |
| **BBB / CNS** | **Human CSF/`Kp,uu,brain`: ND (likely very low)** | Acid `pKa 3.38`, TPSA `95.5–99.3 Å²`, HBD `3`, P-gp/MRP4 efflux | `PMID:27557477`, `17939016` |

### Dose-Ceiling & SA001 Prodrug Comparison (`PMID:20110013`, `PMID:17536891`, `PMID:36678630`)

| Regimen (N) | Eq. Dose | `Cmax,tot` (ng/mL) | `Cmax,tot` (nM) | `Cmax,u` nM [`fu 0.014–0.016`] | `AUC` (ng·h/mL) | `CL/F` (L/h) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Mucosta® 100 mg SD (30) | 100 mg | 220.57 ± 107.48 | 594.9 | **8.92** [`8.33–9.52`] | 923.58 (`∞`) | 108.3 |
| Granules 100 mg SD (27) | 100 mg | 241.82 | 652.2 | **9.78** [`9.13–10.43`] | 912.82 (`0-24`) | 109.6 |
| Bamedin® 200 mg SD (6) | 200 mg | 158.73 ± 87.37 | 428.1 | **6.42** [`5.99–6.85`] | 733.85 (`last`) | 272.5 |
| Bamedin® 600 mg SD (5) | 600 mg | 252.82 ± 46.06 | 681.8 | **10.23** [`9.55–10.91`] | 1,220.53 (`last`) | 491.6 |
| SA001 540 mg BID SS (6)* | 829.2 mg/d | 2,001.88 ± 616.93 | 5,399.0 | **80.98** [`75.59–86.38`] | 7,616.60 (`24h,ss`) | 108.9 |
| SA001 720 mg SD (5)* | 552.8 mg | 2,772.00 ± 452.31 | 7,475.9 | **112.14** [`104.66–119.61`] | 5,331.31 (`last`) | 103.7 |
| SA001 1080 mg SD (6)* | 829.2 mg | 3,458.74 ± 715.20 | 9,328.0 | **139.92** [`130.59–149.25`] | 6,705.68 (`last`) | 123.6 |

*\*SA001 is an investigational mofetil-ester prodrug (not marketed); rebamipide eq. factor `0.7678`.* Going **200 → 600 mg** conventional PO raised `Cmax` only **1.59×** and `AUClast` **1.66×** (`CL/F` `272.5 → 491.6 L/h`), proving a hard absorption ceiling at ~10 nM unbound. SA001 boosted dose-adjusted `Cmax` **5.45× (240 mg)** to **11.94× (600 mg)** and `AUClast` **2.20×–4.73×** (`R_AUC24h = 1.14–1.26`; 540 mg BID `Cmax,ss` is **9.1×** Mucosta 100 mg SD). Inter-study CV is high (49%–55%; 300 mg Chinese BE: `PMID:23210239`).

## 3. Target-Engagement Math (`Cmax,u / IC50`) & 15-PGDH Evidence

Using `Cmax,u = Cmax,total × fu` (`MW 370.79 g/mol`, midpoint `fu = 0.015`):

| Regimen | `Cmax,u` (nM) | `/100 nM` (`f_occ`)* | `/1 µM` (`f_occ`)* | `/10 µM` (`f_occ`)* |
| :--- | :--- | :--- | :--- | :--- |
| **Mucosta® 100 mg TID** | **8.92** (`8.33–9.52`) | **0.089×** (`8.2%`) | **0.0089×** (`0.88%`) | **0.00089×** (`0.09%`) |
| **Bamedin® 600 mg SD** | **10.23** (`9.55–10.91`) | **0.102×** (`9.3%`) | **0.0102×** (`1.01%`) | **0.00102×** (`0.10%`) |
| **SA001 540 mg BID SS** | **80.98** (`75.59–86.38`) | **0.810×** (`44.7%`) | **0.0810×** (`7.49%`) | **0.00810×** (`0.80%`) |
| **SA001 1080 mg SD** | **139.92** (`130.59–149.25`) | **1.399×** (`58.3%`) | **0.1399×** (`12.27%`) | **0.01399×** (`1.38%`) |

*\*Peak equilibrium occupancy `f_occ = Cmax,u/(Cmax,u+IC50)`. At 100 mg TID, `Cavg,u = 4.67 nM` yields `4.5%` / `0.46%` / `0.05%` occupancy.*

To reach `Cmax,u/IC50 ≥ 1` at 100 mg TID requires **`IC50 ≤ 8.9 nM`** (`≤ 4.7 nM` for `Cavg,u/IC50 ≥ 1`). Canonical geroscience 15-PGDH inhibitors active in aged muscle/sarcopenia (`PMID:33303683`) and denervation (`PMID:37820010`)—e.g. **SW033291** (`Ki = 0.1 nM`, `PMID:26068857`, `PMID:28398755`) and `CHEMBL6151495` (`IC50 = 0.05 nM`)—are sub-nanomolar. By contrast, **ChEMBL shows 0 records for `CHEMBL1697771` on 15-PGDH (`CHEMBL1293255`)**; known hits across 218 entries are weak/inactive (`CHEMBL221` PTGS1, `CHEMBL2056` D1A, `CHEMBL238` DAT, `CHEMBL206` ER, `CHEMBL220` AChE: `AC50 > 30 µM`; `CHEMBL4303835`: `IC50 > 20 µM`; `CHEMBL5725045` STS-1: `IC50 = 3.0–3.7 µM`, `Ki = 2.0 µM`, **224×** above `Cmax,u`). Mechanistically, oral rebamipide (30/100 mg/kg) **downregulated mouse gastric `Hpgd` mRNA by 26%/89%** (`PMID:21373268`, 1.4× PGE2 in COX-2 KO)—a **local mM-luminal effect**—whereas topical rebamipide in **skin** acted via EP4 **without altering `Hpgd`/`Ptges`** (`PMID:41155424`).

## 4. Transporters, Tissue Distribution & BBB Caveats

- **Transporters:** Confirmed **human MRP4 (`ABCC4`)** substrate (`PMID:17939016`); Caco-2 efflux is **P-gp + MRP-mediated**, not BCRP/Ko143 (`PMID:27557477`). `ABCB1` 2677/3435 showed no AUC/Cmax effect (`PMID:20110013`, n=30), though popPK linked `MDR1 3435C>T` to absorption rate `ka1` (`PMID:28316019`, n=26).
- **Distribution:** `14C`-rebamipide in rats concentrates in **stomach, intestine, kidney, liver** (`PMID:40094150`). At **900 mg/day × 3 mo** in men, **semen > plasma**; enters **breast milk** (contraindicated in lactation; `PMID:40094150`).
- **BBB / CNS:** `PMID:28587858` (SH-SY5Y, 10–1,000 nM Aβ42/43) asserts BBB crossing, and MPTP Parkinson's mice (`PMID:40382635`, 5–20 mg/kg/d PO) showed NLRP3-NEK7 microglial suppression—**yet neither reported human CSF or unbound `Kp,uu,brain`**, and MPTP disrupts BBB integrity. Physicochemical/efflux liabilities predict **very low intact-BBB exposure**.

## 5. ClinicalTrials.gov Aging, Inflammaging & PK Trials

| NCT ID | Phase / Status (N) | Indication / Regimen | Key Note |
| :--- | :--- | :--- | :--- |
| `NCT04150146` / `NCT04150172` | Ph 1 · Comp (24 / 40) | Healthy: **SR 150 mg** food & vs IR 100 mg TID | SR PK (no posted results) |
| `NCT04189705` / `NCT06668506` | Ph 3 / Obs · Comp (392 / 2,814) | Gastritis: `MCT-SR`/*Mucotra® SR* 150 mg BID | Non-inferior to TID (`PMID:33827990`) |
| `NCT05303961` / `NCT02470286` | Ph 1 · Comp (56 / 40) | Healthy: **SA001** vs Bamedin 200/600 mg | Prodrug PK (`PMID:36678630`) |
| `NCT03723798` / `NCT05269810` | Ph 2 · Comp (172 / 28) | DED / primary Sjögren's: oral **SA001** | `PMID:41599786`: no pSS efficacy |
| `NCT05166304` / `NCT07745426` | Ph 1/2 Comp (60) / Ph 2 Recr (66) | Active **RA** (`100 mg/d` or TID + MTX) | Systemic inflammatory tests |
| `NCT00576706` | Ph 3 · Comp (396) | **RA/OA/AS** NSAID mucosal toxicity | vs. misoprostol |
| `NCT00463151` | Ph 2 · Comp (124, res) | **UC** enema 60–300 mg QD | SAEs: 0/35, 2/29, 0/29 vs 1/31 PBO |
| `NCT00233363` / `NCT00201981` | Ph 2 (104) / Ph 3 (755) · Comp | Sjögren's dry mouth / 1-yr DED drops | Ocular safety (`PMID:24246575`) |
| `NCT01549743` / `NCT02106130` | Ph 1 · Comp (30 / 40) | DDI: celecoxib / mosapride | Low CYP DDI risk |

Zero registered trials target sarcopenia, frailty, lifespan, or neurodegeneration (preclinical OA: `PMID:27123995`, `PMID:35118894`).

## 6. Safety & Verdict

- **Benign safety:** In KIDS-KAERS (`101,735` PUD/GERD reports; `PMID:35552457`), elderly AEs (dyspepsia, somnolence, dry mouth, edema) were non-serious (2–9 days). **900 mg/day × 8 wk** caused no drug-related AEs (`PMID:25874951`), and **SA001** (`~9.1×` higher steady-state `Cmax`, ≤1,080 mg/day) showed no SAEs, ΔΔQTcF shift, or lab toxicity (`PMID:36678630`, `PMID:41599786`). Caveats: breastfeeding contraindication (`PMID:40094150`), higher serious GI risk vs PPI in high-risk elderly tNSAID users (`aHR 2.63`, `PMID:35300126`), and absent renal/hepatic-impairment PK studies.
**Verdict — `PK_LOW_EXPOSURE`:** Conventional oral dosing caps at **`Cmax,u = 8.9–10.2 nM`**, insufficient for unverified 15-PGDH inhibition. **Next steps:** (1) Assay biochemical `IC50` on human 15-PGDH (`P15428`) vs `SW033291` (go-gate: `≤8.9 nM` oral IR, `≤80 nM` prodrug); (2) restrict conventional oral use to **GI-local** indications; (3) require **SA001-class prodrug** (peak `81–140 nM` unbound; `PK_PULSE_ONLY` *if* `IC50≤100 nM`) and measured **`Kp,uu,brain`** before systemic/CNS repurposing.