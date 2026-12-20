<!-- task_key=pk_cmax_audit:rock2_CHEMBL2104161 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Clopimozide -> ROCK2 (`rock2_CHEMBL2104161`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Development Status, and Human PK Gaps
- **Clinical Status & Regimen**: Unapproved legacy 1970s Janssen diphenylbutylpiperidine neuroleptic (`R 29,764`, `NSC-335305`, `CHEMBL2104161`, `max_phase=2.0`, `oral=false`, OpenFDA not found, `0` CT.gov trials). Administered orally in small 1970s psychiatric pilot studies at **`2.5 mg/day`** or **`7.5–25 mg/week`** (up to `35 mg` / `13.95 mg/day`; `PMID:25071`, `PMID:798469`, `PMID:970182`, `PMID:37697`).
- **Human PK & Physicochemical Liabilities**: Although `PMID:25071` noted RIA plasma assays in `10` patients and `PMID:1242360` reported a prolonged duration of action in animals (`peak 24 h`), **zero numerical human `Cmax`, oral `%F`, `fu`/PPB, `t1/2`, or CSF values** were published in retrieved EuropePMC abstracts. Physicochemically, clopimozide exhibits extreme lipophilicity (**`ALogP = 6.51`**, `MW 496.00`, `PSA 41.03 Å²`, `HBD 1`, `1` Ro5 violation, **`QED 0.32`**), driving poor aqueous solubility and high tissue/protein sequestration.
- **BBB Penetration**: Long-acting central neuroleptic pharmacology confirms BBB entry (`ALogP 6.51`, `PSA 41.03 Å²`), but no human CSF PK exists.

## 2. ChEMBL Properties, Off-Target Potency, and Safety Blockers
- **ChEMBL (`CHEMBL2104161`)**: `max_phase=2.0`, `black_box_warning=0`, `withdrawn_flag=false`, `4` bioactivity records (*Toxoplasma gondii* `IC50 = 1,800 nM`, cholinesterase `43.2%`, inactive SARS-CoV-2), **zero `ROCK2` bioactivity** (docking `-10.535 kcal/mol`, `md_verdict: null`).
- **Safety Blockers**:
  1. **Potent Ca2+ Channel Blockade**: Diphenylbutylpiperidines including clopimozide inhibit `[3H]nitrendipine` binding at **`IC50 = 13–30 nM`** (`PMID:6136040`) and antagonize brain, cardiac, and smooth-muscle slow Ca2+ channels at **`K0.5 = 10–100 nM`** (`PMID:2445589`), creating cardiovascular/conduction liabilities alongside pimozide-class neuroleptic risks.
  2. **Extrapyramidal & Elderly CNS Toxicity**: Weekly clopimozide induced **akathisia and dyskinesia** requiring anticholinergic rescue (`PMID:798469`), and typical neuroleptics carry severe elderly dementia mortality/stroke and EPS risks (`PMID:29920656`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `0` registered trials on ClinicalTrials.gov.
- **Conclusion**: Unapproved 1970s neuroleptic with `13–30 nM` Ca2+ channel inhibition, EPS/dyskinesia, extreme lipophilicity (`ALogP 6.51`), and unpublished human `Cmax`/`%F`/`fu` requires `PK_SAFETY_BLOCK`.