<!-- task_key=pk_cmax_audit:rock2_CHEMBL4298152 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Tigolaner -> ROCK2 (`rock2_CHEMBL4298152`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Veterinary Regulatory Status and PK Profile
- **Non-Human Veterinary Agent**: Tigolaner (`BAY 1272858`, `BAH001600`, `CHEMBL4298152`) is an **EMA-approved (2021) feline spot-on ectoparasiticide** (`Felpreva®`, combined with emodepside and praziquantel for fleas, ticks, and ear mites; `PMID:40744246`, `PMID:37554314`, `PMID:35991085`). ChEMBL lists only `Parasitic Diseases, Animal` (`max_phase=2.0` is a database artifact; `0` human CT.gov trials; OpenFDA not found).
- **Animal vs. Human PK**: **Zero human clinical dosing, oral `%F`, `Cmax`, `fu`, or CSF PK exist.** In healthy cats receiving a single topical `14.5 mg/kg` spot-on dose (`PMID:37456557`), tigolaner showed `Cmax = 1,352 µg/L` (`2.45 µM` at MW `552.81`), `Tmax = 12 days`, `t1/2 = 24 days`, `%F = 57%` topical, very low `CL = 0.005 L/h/kg`, `Vd = 4 L/kg`, and `54%` fecal elimination.
- **Physicochemical Liabilities**: Violates two Lipinski rules (**`MW 552.81`**, **`ALogP 5.39`**, `PSA 88.53 Å²`, `HBD 1`, `2` Ro5 violations, `QED 0.43`).

## 2. ChEMBL Properties, Mechanism, and Safety Blockers
- **ChEMBL (`CHEMBL4298152`)**: `oral=false`, `parenteral=false`, `black_box_warning=0`, `withdrawn_flag=false`, **`0` bioactivity records**, `0` human indications.
- **Safety Blockers**: Tigolaner is an **allosteric modulator/inhibitor of GABA-gated chloride channels (`GABA-Cls`)** acting at the transmembrane subunit interface (`PMID:42919554`, `PMID:40744246`). Never tested in humans, it poses uncharacterized mammalian GABA-channel neurotoxicity, extreme persistence (`24-day` feline `t1/2`), and zero human safety clearance. Zero `ROCK2` bioactivity (`-9.939 kcal/mol` docking only).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `0` registered trials on ClinicalTrials.gov.
- **Conclusion**: Veterinary-only GABA-Cl insecticide/acaricide with zero human trials/PK, `2` Ro5 violations, and neurotoxic mechanism enforces `PK_SAFETY_BLOCK`.