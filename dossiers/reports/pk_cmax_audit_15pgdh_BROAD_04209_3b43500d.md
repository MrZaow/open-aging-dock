<!-- task_key=pk_cmax_audit:15pgdh_BROAD_04209 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Clinical Exposure Audit — TAK-632 (`15pgdh_BROAD_04209`)

### 1. Verdict & Rationale
**Verdict: `PK_SAFETY_BLOCK`**
TAK-632 (`CHEMBL3125890`) is an unapproved preclinical pan-RAF/RIPK1/RIPK3 kinase inhibitor (`CT=0`, `OpenFDA=0`, `Ro5=2`: `MW 554.53`, `ALogP 6.65`) with **no human PK data**, `md_verdict=null` on 15-PGDH (`-10.856 kcal/mol`), and **low-nanomolar cytotoxicity** including normal rat intestinal epithelial toxicity.

### 2. Live API Evidence
- **ChEMBL (`CHEMBL3125890`)**: `MW 554.53`, `ALogP 6.65`, `PSA 104.11 Å²`, `Ro5=2`. Potency: `CRAF IC50 = 1.4–1.5 nM`, `BRAF V600E IC50 = 2.0–2.4 nM` (`PMID:23906342` / `CHEMBL3124815`, `CHEMBL4325925`). Preclinical PK (`CHEMBL3124815`): rat `F = 51.7%` (25 mg/kg PO, `AUC0-24 = 32,470 ng·h/mL`, `CL = 6.67 mL/min/kg`); dog `F = 108%` (10 mg/kg PO, `AUC0-24 = 15,480 ng·h/mL`, `CL = 11.73 mL/min/kg`); slow BRAF off-rate (`T1/2 = 10.03 h`). Cytotoxicity: `CHL-1 IC50 = 2.07 nM` (`CHEMBL5230104`), `COLO205 IC50 = 25 nM`, `HT-29 IC50 = 33 nM` (`PMID:27155899`), `A375 GI50 = 66 nM`, `HCT116 WT-BRAF IC50 = 362 nM`, plus rat normal `IEC-6` viability loss at `0.1–0.6 µM` (`PMID:30763817`). **0 15-PGDH assays**.
- **ClinicalTrials.gov v2**: `0` trials.
- **EuropePMC**: Confirmed as pan-RAF antitumor (`PMID:24121489`) and RIPK1/RIPK3 necroptosis inhibitor (`PMID:30825190`, `PMID:31095385`) without human clinical PK.
- **OpenFDA**: 0 drug labels, 0 events.

### 3. Target Engagement & Safety Window
Poor physicochemical properties (`Ro5=2`, `ALogP 6.65`), absent human PK, `1.4–2.4 nM` pan-RAF/RIPK1/3 polypharmacology, and `2–600 nM` cellular cytotoxicity create a clear safety block.