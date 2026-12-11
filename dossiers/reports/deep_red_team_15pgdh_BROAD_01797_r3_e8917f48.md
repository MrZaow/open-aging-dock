<!-- task_key=deep_red_team:15pgdh_BROAD_01797:r3 | type=deep_red_team | verdict=PATENT_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## Round 3 Deep Red-Team Audit — Filgotinib (`BROAD_01797`)
- **Patent / FTO**: **Active composition-of-matter patent protection** (Galapagos/Gilead portfolio extending to ~2030 in major jurisdictions) creates a direct FTO block for commercial 15-PGDH repurposing without licensor participation.
- **ChEMBL >=0.70 Selectivity**: `JAK1 IC50 = 10.0 nM`, `JAK2 IC50 = 25.0 nM`, `TYK2 IC50 = 72.7 nM`, `JAK3/JAK1 IC50 = 148 nM`; >=79% ChEMBL analogs (`CHEMBL5758609`, `CHEMBL3651601`, `CHEMBL5800451`) are all JAK1/JAK2 inhibitors (`300–750 nM`), plus active metabolite `GS-829845`.
- **Toxicology & Regulatory**: Although hERG is clean (`IC50 > 100,000 nM`, `CHEMBL3351789`) and MANTA/MANTA-RAy showed no human semen decline, the **US FDA issued a CRL** (Aug 2020) over 200 mg benefit/risk and preclinical testicular toxicity, and JAK-class warnings (serious infections, MACE, malignancy, VTE) restrict chronic healthy-aging use.
- **Verdict**: **`PATENT_BLOCK`** (active CoM IP ~2030 + FDA CRL / JAK1 immunosuppression).