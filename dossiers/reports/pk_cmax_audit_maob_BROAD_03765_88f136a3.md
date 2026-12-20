<!-- task_key=pk_cmax_audit:maob_BROAD_03765 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Risperidone -> MAO-B (`maob_BROAD_03765`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Dosing Regimen**: Oral **`4–8 mg/day`** target in adults (`1–16 mg/day` effective range; `Risperdal`, OpenFDA; also LAI formulations).
- **Bioavailability (%F) & Clearance**: Absolute oral **`%F = 70%`** (`CV = 25%`, OpenFDA; `66%` in PMID:7690693, `~100%` for active moiety risperidone + 9-hydroxyrisperidone); `Tmax = 1 h` (parent), `3–17 h` (metabolite); `t1/2 = 3 h` (CYP2D6 EM) / `20 h` (PM), active moiety `~20 h`, `Vd = 1–2 L/kg`, `70%` urinary / `14%` fecal recovery (OpenFDA, PMID:7507814).
- **Total & Unbound Plasma Cmax**:
  - `4 mg` single oral dose: parent **`Cmax = 32.44 ± 6.05 ng/mL` (`79.0 nM` at MW `410.49`)** (PMID:17381666).
  - `2 mg` single oral dose: parent `Cmax = 16.0 ± 2.3 ng/mL` (`39.0 nM`), 9-OH-risperidone `21.0 ± 1.7 ng/mL` (`49.2 nM`) (PMID:21118746).
  - Plasma protein binding is **`~90%` (`fu ≈ 0.10`)** for parent (`77%` for 9-OH-risperidone; OpenFDA), yielding **`unbound parent Cmax ≈ 7.9 nM`** at `4 mg`.
- **BBB / Brain Efflux**: `ALogP 3.59`, `PSA 64.16 Å²`; achieves ~70% brain D2 occupancy, **but** both risperidone and 9-OH-risperidone are strong **P-gp (`ABCB1`) substrates** (`B/P` `6.6–17×` higher in P-gp KO mice, PMID:15502009, PMID:17962372; `5.4-fold` regional brain efflux difference, PMID:26809840).

## 2. ChEMBL Properties, Potency, and Safety Warnings
- **ChEMBL (`CHEMBL85`)**: Phase `4`, `oral=true`, `parenteral=true`, **`black_box_warning=1`**, `withdrawn_flag=false`, first approved `1993`, `MW 410.49`, `ALogP 3.59`, `PSA 64.16`, `0` Ro5 violations, `QED 0.66`.
- **Targets vs. MAO-B**: Sub-nanomolar **5-HT2A (`Ki = 0.16–0.70 nM`), D2 (`Ki = 0.54–7.3 nM`), and α1 (`Ki = 0.74 nM`)** antagonist. **Zero** experimental `MAO-B` (`CHEMBL2039`) bioactivity in ChEMBL (`1,723` records; `0` MAO-B hits; PMID:15536490/PMID:22507762 report only mRNA upregulation, not enzyme inhibition); docking `-12.159 kcal/mol` (`STABLE_BINDER`).
- **FDA Black Box Warning & Safety**: Explicit **Boxed Warning for increased mortality (`1.6–1.7×`, `4.5%` vs `2.6%`) in elderly patients with dementia-related psychosis** (OpenFDA), plus cerebrovascular events/stroke, NMS, tardive dyskinesia, metabolic syndrome, hyperprolactinemia (`88%` in females, PMID:12650681), QTc prolongation (PMID:41918925), and age-dependent EPS requiring `0.25–1 mg/day` caps in Alzheimer's patients (PMID:33176899).

## 3. ClinicalTrials.gov & Audit Conclusion
- `607` trials (`32` aging/dementia queries, e.g. `NCT00208819`, `NCT01119638`), none for MAO-B geroprotection. An explicit elderly mortality Black Box Warning and `0` MAO-B activity dictate `PK_SAFETY_BLOCK`.