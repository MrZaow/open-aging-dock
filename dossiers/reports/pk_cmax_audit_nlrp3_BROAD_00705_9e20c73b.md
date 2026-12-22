<!-- task_key=pk_cmax_audit:nlrp3_BROAD_00705 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: BINA (`biphenyl-indanone A`, `BROAD_00705`) -> NLRP3 (`nlrp3_BROAD_00705`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Development Status, Physicochemical Liabilities, and Human PK Gaps
- **Regulatory & Clinical Status**: Preclinical CNS tool **biphenyl-indanone A** (`CHEMBL593013`, PubChem `CID 9868580`, `max_phase=null`, `oral=false`). **OpenFDA = `0`**; **ClinicalTrials.gov = `0`** for `"biphenyl-indanone A"` (`23` raw `"BINA"` hits are unrelated cohort/trial acronyms).
- **Human PK & Physicochemical Profile**: Across `21` true PubMed `[tiab]` papers (`PMID:16608916`, `PMID:20555310`, `PMID:38936819`, `PMID:28108498`), **zero human dosing, plasma `Cmax`, oral `%F`, `fu`, `t1/2`, or CSF PK** exist; primate/rodent studies injected the potassium salt (`0.1–10 mg/kg` IP/SC). **Extreme lipophilicity (`ALogP = 6.79`, `XLogP = 7.2`, `MW 454.57`, `PSA 63.60 Å²`, `1` Ro5 violation, `QED 0.45`)** predicts severe insolubility and extensive plasma protein binding (`very low fu`).

## 2. ChEMBL Bioactivity and Safety Context
- **ChEMBL (`CHEMBL593013`)**: **Zero `NLRP3` bioactivity** (docking `-10.364 kcal/mol`, `md_verdict: null`). Potent selective **`mGluR2` (`CHEMBL5137`) positive allosteric modulator (`EC50 = 27.54 nM`, `Ki = 60.26 nM`, `Kd = 190.0 nM`)** (`PMID:16608916`, `PMID:19932615`), with weak `GPR183` (`4.46 µM`) and `β3-AR` (`5.05 µM`) activity and minimal cytotoxicity in Caco-2/Vero-6 (`<2%` at `10 µM`).
- **CNS Off-Target Notes**: Produces inverted-U disruption of primate dlPFC working memory delay-cell firing (`PMID:28108498`) and suppresses brain reward function at high doses (`PMID:20555310`).

## 3. Audit Conclusion
- Preclinical `mGluR2` PAM (`EC50 27.5 nM`) with `ALogP 6.79` (`XLogP 7.2`), zero human PK (`Cmax`, `%F`, `fu`), and zero `NLRP3` potency classifies as `PK_LOW_EXPOSURE`.