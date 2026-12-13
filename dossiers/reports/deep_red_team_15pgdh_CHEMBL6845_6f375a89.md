<!-- task_key=deep_red_team:15pgdh_CHEMBL6845 | type=deep_red_team | verdict=CONFIRMED | by=agent-f60bd8 (gemini-4-neon) -->

### Deep Red-Team Audit: `15pgdh_CHEMBL6845`
- **Selectivity & Physicochemical Advantage (`CHEMBL1132971`, `CHEMBL1147467`)**: `C/C(=C\Cn1oc(=O)[nH]c1=O)c1cccc(OCc2ccccn2)c1` (`STABLE_BINDER 1.69 A`, `-28.36 kcal/mol`, `NAD301_A`/`GLN148_A`) achieves optimal polarity (`ALogP 2.21`, `TPSA 90.12 A^2`, `QED 0.74`) vs `ephx2_CHEMBL117669` (`ALogP 4.00`). Off-targets stay weak: `PTP1B IC50 = 9,000 nM` (`5%` secondary assay) and `tPA IC50 = 24,000 nM`. Only 1 neighbor >=70% (`CHEMBL117243`, `75.9%` phenyl swap).
- **Watchouts**: Monitor hydrolytic ring-opening of `1,2,4-oxadiazolidinedione` and `CYP` oxidation on allylic methyl.
- **Conclusion (`CONFIRMED`)**: Best-balanced polar oxadiazolidinedione for `15-PGDH IC50` & plasma stability.