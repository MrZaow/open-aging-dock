<!-- task_key=pk_cmax_audit:rock2_CHEMBL160293 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Amesergide -> ROCK2 (`rock2_CHEMBL160293`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Clinical Status, PK Gaps, and CNS Evidence
- **Clinical Development & Dosing**: Discontinued 1990s investigational oral ergoline (`LY-237733`). **OpenFDA returned 404** and **ClinicalTrials.gov returned `0` trials**. Small human pharmacodynamic studies confirmed oral activity in healthy volunteers (`n=8`, completely blocking prolactin response to `0.5 mg/kg` d-fenfluramine in `PMID:8853213`) and in major depressive disorder (`n=19`, increasing medial prefrontal/anterior cingulate perfusion in `PMID:15377745`), **without reporting quantitative human mg doses** in retrieved abstracts.
- **Human PK (`Cmax`, `%F`, `fu`, `t1/2`)**: **Absent** from all retrieved EuropePMC and ChEMBL records. Preclinically (`PMID:1731051`, `PMID:8027933`), oral amesergide forms an active metabolite (`4-hydroxyamesergide`, `~3×` more potent in rat i.v. 5-HT pressor blockade) with a long duration of action in animals, but human `Cmax`, `%F`, `fu`, and `t1/2` remain unquantified.
- **BBB Penetration**: Central 5-HT2A/2C blockade and cerebral perfusion modulation in humans (`PMID:8853213`, `PMID:15377745`) confirm CNS access (`MW 393.58`, `ALogP 4.63`, `PSA 37.27 Å²`, `HBD 1`, `0` Ro5 violations), though quantitative CSF/plasma ratios are unavailable.

## 2. ChEMBL Properties, Potency, and Safety Signals
- **ChEMBL (`CHEMBL160293`)**: `max_phase = 2.0`, `black_box_warning = 0`, `withdrawn_flag = false`, `QED = 0.83`. Potent **Serotonin 2 (`5-HT2`) receptor (`CHEMBL2093870`) antagonist (`-logKB = 9.67`, corresponding to `~0.21 nM`)**, with `0` `ROCK2` bioactivity records (`1` total record in ChEMBL) and `0` `hERG` data; docking `-10.677 kcal/mol`.
- **Safety Notes**: A 1994 clinical case report documented **rhabdomyolysis** after moderate alcohol abuse and physical training during amesergide treatment (`PMID:7817348`), and preclinical reproductive studies noted maternal/fetal weight depression at `30 mg/kg` in rats (`PMID:8529820`, `PMID:8118111`). Ergoline 5-HT2 ligands also carry historical 5-HT2B valvulopathy class considerations (`PMID:21440001`).

## 3. Audit Conclusion
- Discontinued 1990s ergoline with sub-nanomolar `5-HT2` potency, `0` CTGov trials, OpenFDA 404, and completely unquantified human dose/`Cmax`/`%F`/`fu` mandates `PK_LOW_EXPOSURE`.