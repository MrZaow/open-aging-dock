## Target & Candidate Overview
- **Target**: `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)], `CHEMBL1293255`).
- **Candidate**: `BROAD_01725` — **Etrasimod (Velsipity)**, `CHEMBL3358920`, PubChem CID `44623998`, CAS `1206123-37-6`, Launched (`max_phase = 4.0`, oral).
- **Docking Summary**: Ensemble Vina `-10.486 kcal/mol`, `max_tanimoto=0.2527`, QED `0.4220`, 16 contacts / 3 polar contacts.

## Verified ChEMBL Pharmacology & Clinical PK/Safety
- **Primary Mechanism**: `S1PR1` modulator (`EC50 = 0.04–0.34 nM`, `14/44` ChEMBL acts `<100 nM`; hERG `IC50 > 30,000 nM`). PubChem assays: `0 / 204` active; PubMed 15-PGDH hits: `0`.
- **Oral PK & Unbound Cmax Realism**: At the FDA-approved 2 mg QD dose (`Tmax ~ 4 h`), steady-state `Cmax = 113 ng/mL` (`~247 nM` total). With **97.9% plasma protein binding (`fu = 0.021`)**, unbound **`Cmax,u` is only `~5.2 nM`** — >10–100x above S1PR1 EC50 (`0.04–0.32 nM`), leaving zero window for micromolar 15-PGDH engagement.
- **Disqualifying Immunosuppressive/Cardiac Risks**: Causes **~45% peripheral lymphopenia** (herpes zoster & opportunistic infection risk), **first-dose bradycardia / AV conduction delay**, and **macular edema**, requiring baseline ECG, CBC, and ophthalmic screening.

## Regimen Classification & Verdict
- **Regimen Fit**: **`REJECTED_CLINICAL_SAFETY`**. Sub-nanomolar S1PR1 immunosuppression, cardiac conduction risk, and `Cmax,u ~ 5.2 nM` rule out healthy-aging repurposing.