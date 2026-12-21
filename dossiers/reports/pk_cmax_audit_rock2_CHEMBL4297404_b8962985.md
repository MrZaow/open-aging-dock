<!-- task_key=pk_cmax_audit:rock2_CHEMBL4297404 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: MK-0767 -> ROCK2 (`rock2_CHEMBL4297404`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Status & Regulatory**: Unapproved (`OpenFDA` `404`, `0` FAERS). **All `10` ClinicalTrials.gov Phase 2/3 trials were `TERMINATED`**, including `NCT00543010` (`n=247`, cardiac safety), `NCT00543751` (`n=610`), `NCT00543556` (`n=514`), and `NCT00703690` (`n=436`). Peer-reviewed safety profiling (`PMID:40969870`) explicitly lists MK-0767 (`KRP-297`) as a **clinically discontinued compound**.
- **Clinical Dosing & Human PK**: Dosed orally at `2.5–5 mg/day` in Phase 2 (`NCT00703690`), `1–80 mg` SAD and `0.3–25 mg QD` x `14 days` MAD in healthy volunteers (`PMID:16542056`), and `5 mg` (`200 µCi`) `[14C]MK-0767` in human ADME (`PMID:16772365`).
  - `[14C]` recovery was `~50%` urine (`<0.5%` parent) and `~40%` feces (`~14%` parent), indicating substantial oral absorption (`~76–86%` absorbed, exact `%F` unestablished without IV arm), with intact parent comprising `>96%` of plasma radioactivity (`91%` of total AUC, `PMID:16772365`).
  - Apparent terminal `t1/2 ~ 36 h`, steady state reached around Day `8` (`PMID:16542056`), rapid chiral inversion favoring `(+)-(R)` (`R/S` `2–2.5` by `8 h`, `PMID:17322144`). Clinical LC-MS/MS assay spanned `4–2,000 ng/mL` (`9.5 nM–4.7 µM` at MW `422.36`, `PMID:15358302`), but exact mean `Cmax` and human `fu` were not printed in retrieved abstracts (in vitro human plasma protein `R/S` binding ratio `1.5–1.7`, `PMID:15799073`).
- **BBB Penetration**: `MW 422.36`, `ALogP 2.82`, `PSA 93.73 Å²`, `HBD 2`, `0` Ro5 violations; zero human CSF or brain PK data exist.

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL4297404`)**: `max_phase=3.0`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `QED 0.75`, `0` experimental ChEMBL bioactivities.
- **On-Target Metabolic Pharmacology vs. ROCK2**: Dual **PPARγ** (`CHEMBL235`) and **PPARα** (`CHEMBL239`) agonist (`PMID:15120604`). In humans at `0.3–25 mg QD`, it potently altered systemic metabolism (`-33%` triglycerides, `-67%` FFA, `+332%` adiponectin, `-29%` LDL-C, `PMID:16542056`). Zero `ROCK2` experimental bioactivity; docking `-9.87 kcal/mol`.
- **Safety Blockers**:
  1. **Universal Clinical Termination**: All `10` Phase 2/3 studies were terminated (`NCT00543010`, `NCT00543491`, `NCT00543751`, etc.), and MK-0767 is classified among clinically discontinued compounds (`PMID:40969870`).
  2. **Class Nuclear-Receptor & TZD Liabilities**: PPARα/γ dual agonists (`glitazars`/TZDs) carry severe risks of hepatotoxicity, cardiotoxicity/edema, bone loss, and rodent carcinogenicity (`PMID:39065726`, `PMID:35775494`, `PMID:23137497`).
  3. **Reactive TZD Metabolism**: CYP3A4 cleaves the TZD ring to mercapto/sulfoxide/sulfone metabolites (`PMID:15319344`), plus an arene-oxide-derived glutathione conjugate in preclinical species (`PMID:15229171`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `10/10` `TERMINATED`, `0` aging trials.
- **Conclusion**: Universal Phase 2/3 clinical termination, discontinued safety profile, nuclear receptor/TZD liabilities, and zero `ROCK2` bioactivity dictate `PK_SAFETY_BLOCK`.