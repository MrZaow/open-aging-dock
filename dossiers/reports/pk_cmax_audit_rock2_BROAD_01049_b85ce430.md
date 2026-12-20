<!-- task_key=pk_cmax_audit:rock2_BROAD_01049 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Chidamide (Tucidinostat) -> ROCK2 (`rock2_BROAD_01049`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Bioavailability, and Human Plasma Exposure
- **Clinical Dosing Regimen**: Approved ex-US (China/Japan) for R/R PTCL/ATLL at **`30 mg` orally twice weekly (BIW)** (PMID:26105599, PMID:28298231, PMID:42124356; MTD `40 mg BIW` in PMID:35649345; `20 mg BIW` in combinations PMID:42827632). Not FDA-approved (`OpenFDA` 404).
- **Human Oral Cmax & PK (`NCT02718066` & `PMID:22362161`)**:
  - `30 mg BIW` (`NCT02718066`): single-dose `Cmax = 111.1–117.6 ng/mL` (`285–301 nM` at MW `390.42`); **repeat-dose `Cmax = 112.8 ng/mL` (`289 nM`)**.
  - `40 mg BIW` (`NCT02718066`): single-dose `259.3 ng/mL` (`664 nM`); repeat-dose `228.6 ng/mL` (`586 nM`).
  - `Tmax = 1–2 h`, **`t1/2 = 16.8–18.3 h`** (PMID:22362161); absolute `%F`, plasma protein binding `%`, and human CSF `Cmax` were not quantitatively reported in retrieved records (`PSA 97.11 Å²`, `ALogP 3.38`).

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL4087968` / `CHEMBL3621988`)**: `MW 390.42`, `ALogP 3.38`, `PSA 97.11`, `0` Ro5 violations, `QED 0.44`, `BBW=0`, `withdrawn_flag=False`.
- **Targets vs. ROCK2**: Potent **HDAC1 (`IC50 = 62.0 nM`, `pChEMBL = 7.21`), HDAC2 (`66.5 nM`), HDAC3 (`67.0 nM`), and HDAC10 (`78.0 nM`)** inhibitor with cytotoxic leukemia cell potency (`HL-60 IC50 = 2.2–480 nM`). Zero direct `ROCK2` biochemical inhibition in ChEMBL (`302–360` records); `PMID:37926762` reported indirect `ROCK` pathway modulation at `1,000 nM` (`3.5×` above `30 mg` `Cmax`) via `GNAS-AS1/miR-34a-5p`.
- **Safety Blockers**: Epigenetic cytotoxic agent causing frequent **grade ≥3 thrombocytopenia (`10.2%` monotherapy, `18.1%–30%` combinations), neutropenia (`6.2%–35%`), leukopenia (`20%–90%`), anemia**, and **Grade 3 hepatotoxicity DLTs** (PMID:28298231, PMID:30700929, PMID:34815635, PMID:41200281, PMID:42827632, PMID:41833979, PMID:41896949).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `281` total trials (`17` in elderly oncology searches, e.g., `NCT06764017`, `NCT07397832`), all hematologic/solid-tumor oncology.
- **Conclusion**: Clinical `289 nM` total `Cmax` saturates Class I/IIb HDACs (`62–78 nM`), driving severe myelosuppression and hepatotoxicity that preclude chronic non-oncology aging repurposing (`PK_SAFETY_BLOCK`).