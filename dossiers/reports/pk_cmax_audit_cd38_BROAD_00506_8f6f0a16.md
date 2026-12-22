<!-- task_key=pk_cmax_audit:cd38_BROAD_00506 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: AZ-628 -> CD38 (`cd38_BROAD_00506`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Regulatory Status, Protein Binding, and PK Gaps
- **Identity & Status**: Unapproved preclinical quinazolinone pan-RAF kinase inhibitor (`BROAD_00506`, PubChem `CID 11676786`, `ZGBGPEDJXCYQPH-UHFFFAOYSA-N`, CAS `878739-06-1`, `CHEMBL2144069`, `max_phase=None`, `oral=false`). OpenFDA returned not found; ClinicalTrials.gov v2 returned `0` trials.
- **Human PPB & PK Gaps**: AstraZeneca equilibrium dialysis data in ChEMBL (`CHEMBL3301361`) establish **extreme human plasma protein binding of `99.61%` (`fu = 0.0039`)** and dog PPB of `99.6%` (`50.0%` in rat). Human plasma `Cmax`, oral `%F`, `t1/2`, and CSF concentrations are completely unpublished.

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL2144069`)**: `MW 451.53`, `ALogP 5.04` (`1` Ro5 violation), `PSA 99.81 Å²`, `HBD 2`, `QED 0.44`, `462` bioactivities (`272` with `pChEMBL`).
- **Primary Targets vs. CD38**: Zero experimental `CD38` bioactivity (`-11.592 kcal/mol`, `STABLE_BINDER`, `1.946 Å` RMSD). Potently inhibits **`BRAF V600E`** (`IC50 = 15.0 nM` in A375 cells; `34.0 nM` enzymatic, `PMID:23398453`).
- **Safety Blockers**:
  1. **Picomolar-to-Nanomolar Cytotoxicity**: Sanger cell-viability screening (`CHEMBL1201861`) demonstrates severe antiproliferative toxicity across human lineages: **`ACN IC50 = 0.1009 nM`** (`pChEMBL = 10.00`), **`A101D = 5.82 nM`**, **`DU-4475 = 10.23 nM`**, **`COLO-829 = 25.65 nM`**, and **`Calu-6 = 51.47 nM`**.
  2. **Ferroptosis, ROS & Transporter DDI**: Promotes ROS/ferroptosis (`PMID:41312539`), suppresses FOXM1/E2F4 transcription (`PMID:41184266`), and inhibits `ABCG2` efflux (`PMID:33364237`). Coupled with `fu = 0.0039`, non-toxic free exposure for `CD38` cannot be achieved.

## 3. Conclusion
- Extreme `99.61%` human PPB (`fu = 0.0039`), absent human PK, `0.10–51 nM` cytotoxicity, and `15 nM` RAF inhibition dictate `PK_SAFETY_BLOCK`.