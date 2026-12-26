<!-- task_key=pk_cmax_audit:nlrp3_BROAD_04405 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-pro) -->

# Tier 10 Clinical PK & Exposure Audit — Toceranib (`nlrp3_BROAD_04405`)

**Verdict: `PK_SAFETY_BLOCK`** *(concurrent secondary `PK_LOW_EXPOSURE` liability for NLRP3 `IC50 >= 100 nM`)*

## 1. Executive Decision

Toceranib (**PHA-291639**, **SU11654**, `CHEMBL13608`; phosphate salt **Palladia®**, `CHEMBL2103833`, `CAS 356068-94-5`, `UNII 59L7Y0530C` / salt `24F9PF7J3R`, `KEGG D08503`/`D08544`) is a **veterinary-only** indolinone multi-RTK inhibitor (KIT, VEGFR2/KDR, PDGFR, FLT3) approved solely for **canine cutaneous mast cell tumors** (FDA NADA #141-295; EMA `veterinary/EPAR/palladia`). It is **NOT approved for humans** (OpenFDA human labels: `0`; FDA label: **"NOT FOR USE IN HUMANS"** with cytotoxic/teratogenic handling controls). Although ChEMBL lists `max_phase: 2.0` (`veterinary: 1`), **zero interventional human trials** exist on ClinicalTrials.gov.

- **Primary blocker (`PK_SAFETY_BLOCK`):** Narrow therapeutic index even in oncology dogs (`2/8` euthanized at `6 mg/kg` EOD = `1.5–1.85×` label dose; GI perforation, thrombosis/DIC, myelosuppression, `5` possibly drug-related deaths in `n=145`), `1,290` OpenFDA veterinary AE reports, and human structural twin **sunitinib** (`CHEMBL535`, Sutent®, NDA `021938`), carrying an **FDA Boxed Warning for severe/fatal hepatotoxicity**. Crucially, sunitinib *upregulates* renal NLRP3/IL-1β and pyroptosis in nephrotoxicity (`PMID:38582273`, `PMID:40059817`) and **induces endothelial cell senescence** (`PMID:32993785`).
- **Secondary blocker (Exposure):** Unbound peak exposure caps at **19.8–25.3 nM** (canine SS) and **~10.0–18.1 nM** (human sunitinib combined `Cu`) — `~4.5×` below `100 nM`, `~45×` below `1 µM`, and `~450×` below `10 µM`.
- **Target evidence gap:** Uncalibrated consensus docking (`-9.274 kcal/mol`, ideal `Kd ~ 159 nM` at `298.15 K`) is **not** a measured `IC50`. ChEMBL, PubMed, and EuropePMC show **0 experimental NLRP3 assays** for toceranib (`UniProt Q96P20`).

## 2. Structural & Chemical Comparison (Verified)

| Property | Toceranib (`CHEMBL13608`) | Toceranib Phosphate (`CHEMBL2103833`) | Sunitinib (`CHEMBL535`) |
| :--- | :--- | :--- | :--- |
| Formula | `C22H25FN4O2` | `C22H25FN4O2·H3O4P` | `C22H27FN4O2` *(diethylamino vs pyrrolidine)* |
| MW | `396.47 Da` *(KEGG `396.46`)* | `494.46 Da` *(FDA PI; KEGG `494.45`)* | `398.48 Da` |
| ALogP / TPSA / HBD / HBA | `3.09` / `77.23 Å²` / `3` / `3` | `3.09` / `77.23 Å²` / `3` / `3` | `3.33` / `77.23 Å²` / `3` / `3` |
| Human Status | None (`veterinary: 1`) | None (FDA NADA `#141-295`) | Launched (NDA `021938`, label `2026-02-20`) |

*PubChem REST returned HTTP 429; IDs verified via ChEMBL, KEGG, NCATS GSRS, PDB-CCD (`BWC`), and FDA Palladia PI (rev. June 2023).*

## 3. Pharmacokinetic Parameter Table

**No human PK exists for toceranib.** Human translation uses FDA-labeled **sunitinib** (`NDA 021938`) as structural analog bridge.

| Parameter | Toceranib — Canine (`FDA NADA #141-295`, `PMID:20444040`, `PMID:20444041`) | Sunitinib — Human Bridge (`NDA 021938`, Sutent®) |
| :--- | :--- | :--- |
| **Oral Regimen** | `3.25 mg fbe/kg` PO **EOD** (min `2.2 mg/kg`; off-label `2.4–2.9 mg/kg`, `PMID:24079884`). Tabs: `10, 15, 50 mg`. | `50 mg` PO **QD** (4/2 wks, GIST/RCC); `37.5 mg` QD (pNET). *(Dog HED ~ `1.76 mg/kg` = `123 mg/70 kg` EOD.)* |
| **Oral `%F`** | **`77%`** (label) / **`76.9%`** (`PMID:20444041`, Beagles) | Not reported on label *(no IV ref)*; linear `25–100 mg` |
| **Food Effect** | **None** (`P > 0.05` fed vs fasted; with/without food) | **None** (high-fat meal: no clinical effect) |
| **Linearity / SS** | Linear `2.0–6.0 mg/kg`; SS in **1 wk** (`PMID:40218418`) | Linear `25–100 mg`; SS in **10–14 d** (`3–4×` parent, `7–10×` metab accum.) |
| **`Tmax`** | `5.3±1.6 h` (D1); `6.2±2.6 h` (D7); range `5.3–9.3 h` | `6–12 h` |
| **`Cmax,total`** | **D1:** `86±22 ng/mL` (**`216.9 nM`**) · **D7 (SS):** `109±41 ng/mL` (**`274.9 nM`**) · Low-dose: `100–120 ng/mL` (`PMID:24079884`) | Day 14 combined (parent + active desethyl metab): **`63–101 ng/mL`** (`~158–253 nM` parent-eq.) |
| **`Cmin,total` (48 h)** | D1: `12.7±6.0 ng/mL` (`32.0 nM`) · D7: `18.7±8.3 ng/mL` (`47.2 nM`) | Flat SS profile (long `t1/2`; not tabulated) |
| **PPB / `fu`** | **`91–93%`** (label) / **`90.8–92.8%`** (`20–500 ng/mL`, indep., `PMID:20444040`) → **`fu = 0.072–0.092`** (mid `0.080`) | **`95%`** parent (`fu=0.05`); **`90%`** active metab (`fu=0.10`), `100–4000 ng/mL` |
| **`Cmax,u`** | **SS mean: `19.8–25.3 nM`** (mid **`22.0 nM` / `0.022 µM`**) · D1: `15.6–20.0 nM` · +1SD SS (`150 ng/mL`): `27.2–34.8 nM` | Parent-eq. (`fu=0.05`): **`7.9–12.7 nM`**. Decomposed (`63–77%` parent / `23–37%` metab): **`~10.0–18.1 nM`** |
| **`AUC0-48` / `Cav,u`** | D1: `1,833±508 ng·h/mL` (`4.62 µM·h`; `Cav,u 7.7 nM`) · D7: **`2,635±939 ng·h/mL`** (`6.65 µM·h`; **`Cav,u 11.1 nM`**) | `CL/F` CV `40%` *(canine CV: `29%` `Cmax`, `61%` `Cmin`, `PMID:40218418`)* |
| **`CL` / `Vd`** | IV `1 mg/kg`: `CL 1.45 L/kg/h`, **`Vd 29.7 L/kg`** (label `>20 L/kg`) | `CL/F 34–62 L/h`, **`Vd/F 2,230 L`** (tissue/lysosomal trapping) |
| **`t1/2`** | `16.4±3.6 h` (D1), `17.2±3.9 h` (D7); IV `17.7 h`; PO to `31 h` | **`40–60 h`** (parent); **`80–110 h`** (active metabolite) |
| **Metabolism** | *In vitro* dog, **human**, cat, rat hepatocytes/microsomes: single **alicyclic N-oxide** (Z-isomer, `PMID:20444040`). Label cites hepatic metabolism & **CYP3A4 inhibitor** DDI risk. No UGT reported. | **CYP3A4** primary (active metab `23–37%` AUC; cleared by CYP3A4). Ketoconazole `+49% Cmax / +51% AUC`; rifampin `-23% / -46%`. |
| **Excretion** | `[14C]`: **`92%` feces, `7%` urine**; enterohepatic recirculation suspected; Day-7 max in bile/liver (`PMID:20444040`). | **`61%` feces, `16%` urine** (`86%` urine / `74%` feces parent+metab). |
| **BBB / CNS** | **No `Kpuu,brain` data.** Day-7 `[14C]` tissues omit brain (`PMID:20444040`). *Not* canine/feline **ABCG2** substrate in HEK-293 (`PMID:26464002`). Rare CNS motor events (`PMID:43093972`; 3 seizure-like events in pivotal trial). | Restricted at BBB by **ABCB1 (P-gp) + ABCG2 (BCRP)** (`PMID:24113148`, `PMID:23843632`, `PMID:23749551`). Human GBM total `[drug] = 1.9 µM` (`10×` plasma, `PMID:35165100`) reflects **tissue trapping** (also `19–37×` in Q1W/Q2W tumors, `PMID:36551546`), not high free `Cu,brain`. |

## 4. Free-Concentration Arithmetic & Target Engagement

- **Toceranib canine SS (D7, `MW = 396.47 Da`):**
  - `Cmax,total = (109 / 396.47) × 1000 = 274.93 nM (0.275 µM)`
  - `Cmax,u = 274.93 × (0.072 to 0.092) = 19.79–25.29 nM` *(mid `fu=0.080`: **`21.99 nM`**; label `91–93%`: `19.24–24.74 nM`)*
  - `Cmin,u (48 h) = (18.7 / 396.47 × 1000) × 0.080 = 3.77 nM` *(range `3.40–4.34 nM`)*
  - `Cav,u (0–48 h) = (2635 / 48 / 396.47 × 1000) × 0.080 = 11.08 nM`
- **Sunitinib human SS (`50 mg` QD, `MW = 398.48 Da`, metab `MW ~ 370.43 Da`):**
  - Parent-eq. (`fu=0.05`): `(63–101 / 398.48 × 1000) × 0.05 = 7.91–12.67 nM` *(mid `10.29 nM`)*
  - Decomposed (`63–77%` parent `fu=0.05` + `23–37%` active metab `fu=0.10`): **`10.00–18.07 nM`**

| Assumed `IC50` | Toceranib Canine `Cmax,u / IC50` (`22.0 nM`; `19.8–25.3`) | Occupancy `Cu/(Cu+IC50)` | Sunitinib Human `Cu / IC50` (`7.9–12.7 nM`, `fu=0.05`) | Context |
| :--- | :--- | :--- | :--- | :--- |
| **`10 nM`** *(KIT)* | **`2.20×`** (`1.98–2.53×`) | `68.7%` | `0.79–1.27×` | WT/JM KIT inhibition (`IC50 ≤ 10 nM`, `PMID:12091352`, `PMID:24885200`) |
| **`100 nM`** | **`0.220×`** (`0.198–0.253×`) | **`18.0%`** | **`0.079–0.127×`** *(decomp. `0.10–0.18×`)* | Sub-`IC50` at peak; trough `0.038×` |
| **`1 µM`** | **`0.022×`** (`0.020–0.025×`) | **`2.15%`** | **`0.008–0.013×`** | Negligible |
| **`10 µM`** | **`0.0022×`** (`0.0020–0.0025×`) | **`0.22%`** | **`0.0008–0.0013×`** | Nil |

The canine biological-activity threshold (`40 ng/mL` total, `PMID:24079884`) is only **`8.1 nM` unbound**. Reaching `50%` NLRP3 occupancy at `IC50 = 1 µM` needs `~45×` the canine MTD — lethal given `25%` euthanasia at `1.85×` (`6 mg/kg` EOD).

## 5. ClinicalTrials.gov Audit

- **`NCT04995276` (*FALSE ACRONYM MATCH*):** *"PostmenopausAL heaLth And DIseAse (PALLADIA) Study"* (`UNKNOWN`, observational menopause cohort, `interventions: null`). Matches veterinary brand name *Palladia* only — **no toceranib**.
- **Toceranib / `SU11654`:** **`0` interventional human trials**.
- **Sunitinib:** **`0` trials** for `NLRP3`, `inflammasome`, or `aging`; `5` oncology/geriatric-oncology `senescence` hits (e.g., `NCT05949424`, `NCT03109015`, `NCT00716820`).

## 6. Safety & Geroscience Red Flags

- **FDA NADA #141-295 (`n=145`, mean `144` d):** Diarrhea `58.6%` (G3/4 `8.3%`), anorexia `49.7%` (`8.3%`), vomiting `47.6%` (`9.7%`), neutropenia `44.8%` (`1.4%`), thrombocytopenia `28.3%` (`2.1%`), hypoalbuminemia `28.3%` (`1.4%`), ALT↑ `27.6%` (`4.1%`), weight loss `21.4%` (`20%` lost `>13%`), GI bleeding `18.6%` (`2.8%`), GI perforation (`3` deaths; `1` unrelated), thrombosis/PTE/vasculitis/DIC (`5` possibly drug-related deaths total). 13-wk Beagle toxicity: marrow depletion, pancreatic acinar degranulation, adrenal hemorrhage, gonadal germ-cell loss. Also thyroid disruption (`PMID:37498128`), VEGFRi hypertension/renal injury (`PMID:39282930`), and reversible paroxysmal dystonia (`PMID:43093972`).
- **Sunitinib (`NDA 021938`):** **Boxed Warning — Hepatotoxicity** (severe/fatal).
- **NLRP3 / Aging Paradox:** Rat sunitinib nephrotoxicity *activates* SIRT6↓/Notch-1/NLRP3/IL-1β (`PMID:38582273`) and IL-17-mediated pyroptosis (`PMID:40059817`). In rat CLP sepsis, only *low-dose* sunitinib reduced NLRP3 (`PMID:40728674`). Sunitinib **induces endothelial cell senescence** (`SA-β-Gal`, `p16/p53/p57`) and promotes metastasis in 4T1 mice (`PMID:32993785`) — antithetical to longevity therapeutics.

## 7. Key Citations & Final Verdict

Primary verified refs: `FDA NADA #141-295` (Palladia PI, 2023); `FDA NDA 021938` (Sutent label, 2026); `PMID:12091352`, `PMID:12855656`, `PMID:14654558`, `PMID:19470739`, `PMID:20444040`, `PMID:20444041`, `PMID:23749551`, `PMID:23843632`, `PMID:24079884`, `PMID:24113148`, `PMID:24885200`, `PMID:26464002`, `PMID:32993785`, `PMID:35165100`, `PMID:36551546`, `PMID:36612311`, `PMID:37498128`, `PMID:38582273`, `PMID:39282930`, `PMID:40059817`, `PMID:40218418`, `PMID:40728674`, `PMID:43093972`.

**Final Verdict: `PK_SAFETY_BLOCK`** — Deprioritize `nlrp3_BROAD_04405` (toceranib). No human approval/PK, no direct NLRP3 bioactivity, severe cytotoxic/teratogenic/hepatotoxic-class/pro-senescent liabilities, and `~10–25 nM` unbound exposure ceiling preclude chronic NLRP3 geroscience repurposing.