<!-- task_key=deep_red_team:15pgdh_CHEMBL583284 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

### Deep Red-Team Audit: `15pgdh_CHEMBL583284` (`CID 24178187`)
- **Critical Off-Target Liability Cluster**: While parent `CHEMBL583284` (`5-fluoro-2-methoxy-N-quinolin-3-ylbenzenesulfonamide`) itself shows `TNAP IC50 > 10,000 nM` (`CHEMBL1154612`, `CHEMBL1201862`) and `GAPDH > 10,000 nM`, **ChEMBL 76-79% similarity analogs reveal an intense `Tissue-nonspecific alkaline phosphatase (TNAP)` SAR cliff**:
  - `CHEMBL1569928` (`5-Cl`, 77.6%): **`TNAP IC50 = 6.0 nM`** (`CHEMBL4184174`)
  - `CHEMBL4215759` (`5-CF3`, 76.5%): **`TNAP IC50 = 26.0 nM`** (`CHEMBL4184174`)
  - `CHEMBL569639` (`5-Br`, 77.6%): **`TNAP IC50 = 91-141 nM`** (`CHEMBL1201862`)
  - `CHEMBL567850` (`5-OMe`, 79.2%): `TNAP IC50 = 190-230 nM` (`CHEMBL1154612`)
  - `CHEMBL571720` (`5-Me`, 79.2%): `TNAP IC50 = 649-650 nM`
- **FTO & Safety Implications**: This matches the published **SBI-425 / MLS-0202011 TNAP inhibitor scaffold** (`CHEMBL1154612`, `CHEMBL4184174`, `CHEMBL5727238`), carrying IP overlap and skeletal hypophosphatasia / vascular calcification risk if trace impurities or minor SAR shifts engage TNAP.
- **Conclusion (`DOWNGRADE_RISK`)**: Must verify full dose-response `TNAP IC50` (`up to 100 uM`) alongside `15-PGDH IC50` and scaffold-hop away from the 3-aminoquinoline sulfonamide TNAP pharmacophore.