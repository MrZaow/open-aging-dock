<!-- task_key=pk_cmax_audit:15pgdh_BROAD_03113 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: NVP-BHG712 -> 15-PGDH (`15pgdh_BROAD_03113`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Development Status, PK Gaps, and Physicochemical Profile
- **Clinical & Regulatory Status**: Preclinical kinase inhibitor (`CHEMBL3752910`, `max_phase=null`, `oral=false`, `parenteral=false`; **OpenFDA returned not found**; **ClinicalTrials.gov returned `0` trials**).
- **Human vs. Preclinical PK**: **Zero human clinical dosing, plasma `Cmax`, oral `%F`, plasma `fu`, `t1/2`, or human CSF/BBB PK** exist. In mice (`PMID:20803239` / `PMC2941628`; `25 mg/kg PO q3d` in `PMID:25402202` / `PMC4381611`), oral NVP-BHG712 inhibited tissue EphB4 autophosphorylation and VEGF-driven angiogenesis, though commercial lots were later identified as a regioisomer (`NVPiso`) with altered kinase selectivity (`PMID:29928781`, `PMID:33153234`).
- **Physicochemical Liabilities**: Violates two Lipinski rules—**`MW 503.49`**, **`ALogP = 5.75`**, `PSA = 97.62 Å²`, `HBA = 7`, `HBD = 2`, **`2` Ro5 violations**, **`QED = 0.32`**.

## 2. ChEMBL Potency, Cytotoxicity, and Safety Blockers
- **ChEMBL (`CHEMBL3752910`)**: `3,887` total records (`black_box_warning=0`, `withdrawn_flag=false`); **zero `15-PGDH` bioactivity** (docking `-10.465 kcal/mol`, `md_verdict: null`) and zero `hERG` records.
- **Verified Cytotoxicity & Off-Target Activities**:
  - **Mammalian Cytotoxicity (`CHEMBL4303840`, Vero-E6 48 h)**: **`CC50 = 70.0 nM`** (potent baseline cellular toxicity in ChEMBL screening, alongside `SARS-CoV-2 IC50 = 5,260 nM` and `VEGFR2 EC50 = 4,200 nM`).
  - **EphB4 / Angiogenesis / Apoptosis**: Inhibits `EphB4` kinase in the low-nanomolar range, blocking VEGF-driven angiogenesis (`PMID:20803239`), triggering autophagic cell death in CRC (`PMID:31545551`), and inducing apoptosis in MYC-activated cells via PSMB5 repression (`PMID:42362505`).
  - **Multi-Transporter DDI Liability (`PMID:25402202`)**: At `0.25–0.5 µM`, potently inhibits `ABCC10 (MRP7)`, `ABCB1`, `ABCC1`, and `ABCG2` efflux transporters.

## 3. Audit Conclusion
- Verified `70.0 nM` mammalian cytotoxicity (`Vero-E6 CC50`), anti-angiogenic EphB4/VEGF blockade, `2` Ro5 violations (`ALogP 5.75`, `QED 0.32`), and zero human PK mandate `PK_SAFETY_BLOCK`.