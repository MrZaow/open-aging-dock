<!-- task_key=pk_cmax_audit:hsd11b1_BROAD_02245 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Indirubin -> 11β-HSD1 (`hsd11b1_BROAD_02245`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Regulatory Status, Clinical Formulations, and Human PK Gaps
- **Identity & Formulation Context**: Input SMILES (`BROAD_02245`, PubChem `CID 10177`, `JNLNPCNGMHKCKO-UHFFFAOYSA-N`) maps to `CHEMBL35349` (`max_phase=None`, `7` CO-ADD antimicrobial screens), while the clinical `(Z)`-isomer `INDIRUBIN` maps to `CHEMBL1276127` (`max_phase=2.0`, `oral=false`, `first_approval=None`). OpenFDA returned not found.
- **ClinicalTrials.gov**: `5` trials for `"indirubin"` (`NCT02669888`, `NCT03614221`, `NCT02088281`, `NCT01445886`, `NCT01735864`) are all **topical** `Indigo naturalis` / `Lindioil` ointment studies in psoriasis or atopic dermatitis. Broader Indigo naturalis/Qing-Dai queries (`22` trials) add oral ulcerative colitis (`NCT06777706`) and arsenic-containing Realgar-Indigo Naturalis Formula (RIF) leukemia trials (`NCT02899169`, `NCT04175587`, `NCT07503730`), not purified indirubin monotherapy.
- **Human PK Gaps**: No purified indirubin human `Cmax`, oral `%F`, `fu`, or `t1/2` is published. Indirubin has notoriously poor aqueous solubility (`PMID:40546113`, `PMID:41403675`); rat `Indigo naturalis` extract profiling (`PMID:42948172`) shows predominant N-glucuronidation and N-sulfation.

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL1276127`)**: `MW 262.27`, `ALogP 2.66` (`3.19` on `CHEMBL35349`), `PSA 58.20 Å²`, `HBD 2`, `0` Ro5 violations, `QED 0.72`.
- **Targets vs. 11β-HSD1**: Zero experimental `HSD11B1` bioactivity across `172` (`CHEMBL1276127`) + `7` (`CHEMBL35349`) records (`-10.361 kcal/mol`, `MARGINAL_BINDER`, `3.556 Å` RMSD). Known pharmacology includes `GSK-3alpha/beta` (`IC50 = 1,000–2,500 nM`, `PMID:14761195`, `PMID:15163202`, `PMID:16854069`), `CDK2` (`IC50 = 2,200 nM`, `PMID:12672248`), `CDK1/5` (`IC50 = 5,000–10,000 nM`), `AhR` agonism (`PMID:41074553`), `MTHFD1` (`PMID:43119257`), and cancer/macrophage cytotoxicity (`LoVo IC50 = 2,200 nM`, `MCF7 6,700 nM`, `DU145 6,800 nM`, `RAW264.7 6,100 nM`, `PMID:20627564`).
- **Clinical Safety Blockers**:
  1. **Pulmonary Arterial Hypertension (PAH)**: Oral `Qing-Dai` is recognized in the 2022 ESC/ERS guidelines as a PAH-associated drug (`PMID:41403416`, `n=20`, mPAP `52.5 mmHg`, `35%` persistent PAH; MS identified indirubin as driving vascular endothelial apoptosis).
  2. **Hepatotoxicity / NLRP3 Activation**: Poorly soluble indirubin transported by macrophages from Peyer's patches to liver activates **NLRP3 inflammasome** and macrophage extracellular traps, elevating hepatic transaminases (`PMID:40546113`, `PMID:41951352`).

## 3. Conclusion
- Absent purified human PK, zero `HSD11B1` evidence, and documented clinical PAH and hepatotoxicity risks mandate `PK_SAFETY_BLOCK`.