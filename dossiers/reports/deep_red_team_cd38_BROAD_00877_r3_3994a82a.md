<!-- task_key=deep_red_team:cd38_BROAD_00877:r3 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

# Tier 6 Deep Red-Team Audit: Cabotegravir (`cd38_BROAD_00877`) vs. CD38 (`CHEMBL4660`)

## Executive Verdict: `DOWNGRADE_RISK`
Cabotegravir (`CHEMBL2403238`; CAS `1051375-10-0`) is a potent sub-nanomolar HIV-1 integrase strand transfer inhibitor (INSTI) with strong in-silico scores against CD38 (`-10.636` kcal/mol, `STABLE_BINDER`), but it faces severe translational, pharmacokinetic, selectivity, and FTO barriers for aging/CD38 repurposing. No experimental CD38 enzymatic inhibition data exist for cabotegravir or any of its 38 close ChEMBL analogs (`>= 0.70` Tanimoto), and clinical deployment is constrained by extreme plasma protein binding (`>99.8%`, yielding unbound `Cmax < 39.5 nM`), hepatotoxicity warnings, an FDA Boxed Warning for HIV-1 resistance emergence, and active ViiV Healthcare patent exclusivity.

---

## 1. Patent / Freedom-to-Operate (FTO) & Prior Art
- **Commercial / Patent Status**: Cabotegravir is a prescription-only branded antiretroviral marketed by ViiV Healthcare as **Vocabria** (30 mg oral tablet), **Apretude** (600 mg/3 mL extended-release IM suspension), and **Cabenuva** (with rilpivirine). Primary composition-of-matter/compound patents (e.g., **US Patent No. `8,410,103`**) have base expiration timelines around 2026 internationally / late 2020s, while long-acting nanosuspension formulation, delivery, and secondary-use patents extend US and EU market exclusivity into the **2030s**.
- **Prior Art & PubMed Novelty**:
  - Pre-fetched PubMed (`PMID: 42300985`, *Immunology* 2026) and clinical literature evaluate long-acting cabotegravir/rilpivirine in people with HIV where **CD38+** T-cell frequency is measured as a *biomarker* of immune activation and immunosenescence downstream of viral suppression.
  - Direct enzymatic inhibition of CD38 (ADP-ribosyl cyclase / NADase) by cabotegravir is **novel and experimentally unvalidated**: across 1,000 fetched (of 1,284 total) ChEMBL activity records for human CD38 (`CHEMBL4660`), **0** records involve cabotegravir or any structural analog (`>= 0.70` Tanimoto).

---

## 2. ChEMBL Selectivity & Close-Analog Liabilities (`>= 0.70` Tanimoto)
- **Primary Off-Target (HIV-1 Integrase, `CHEMBL3471`)**: Cabotegravir potently inhibits HIV-1 integrase strand transfer (`IC50 = 0.22–3.0 nM` in ChEMBL). Its carbamoyl-pyridone metal-chelating pharmacophore binds catalytic `Mg2+` ions in viral integrase; any CD38 catalytic pocket interaction requires biochemical counter-screening to rule out artifactual metal-chelation or pan-assay interference.
- **Close Analogs (`38` molecules at `>= 0.70` Tanimoto)**: Includes **dolutegravir** (`CHEMBL1229211`, `84.6%` Tanimoto; HIV-1 integrase `IC50 = 0.5–2.7 nM`, `EC50 = 1.5 nM`) and 35 unapproved GSK/ViiV analog entries (`CHEMBL2403236`, `CHEMBL4303416`, `CHEMBL2403240–2403253`, etc.). **Zero** analogs have measured CD38 activity in ChEMBL.
- **Primary-Target Counter-Screen Requirement**: Any analog series derived from cabotegravir for CD38 must include an **HIV-1 integrase (`CHEMBL3471`) counter-screen** and a **human CD38 NADase / ADP-ribosyl cyclase enzymatic assay** (plus `Mg2+`-dependency check).

---

## 3. Clinical PK, Oral Bioavailability & Dose Realism
- **Physicochemical Profile (`CHEMBL2403238`)**: `C19H17F2N3O5`, MW `405.36` Da, `ALogP 0.96`, `PSA 100.87` Å², `HBD 2`, `HBA 6`, `RTB 3`, `0` Lipinski Ro5 violations, `QED 0.79`. ChEMBL preclinical entries show `LogD 3.49`, aqueous solubility `42.0 µg/mL`, MDCK `Papp 425.0 nm/s`, and low animal oral `%F` (`6.2%` cynomolgus monkey, `8.0%` dog).
- **Human Oral Absorption & Metabolism (FDA Label — Cabenuva / Apretude)**:
  - Oral `30 mg` once daily achieves steady-state geometric mean **total `Cmax` ≈ `8.0 mcg/mL`** (`5th–95th percentile: 5.3–11.9 mcg/mL`, equivalent to `~19.7 µM` total). High-fat meal effect is modest (`AUC0-inf` ratio `1.14`, 90% CI `1.02–1.28`).
  - `[14C]` oral mass balance shows `27%` excreted in urine (`0%` unchanged) and `59%` in feces (`47%` unchanged). Hepatic clearance is primarily **UGT1A1** glucuronidation (minor **UGT1A9**); *UGT1A1\*28* variants increase exposure `~20–50%` (not clinically actionable).
- **Unbound Plasma `Cmax` vs. Predicted Affinity**:
  - Human plasma protein binding is **`>99.8%`** (`fu < 0.002`). Thus, at the approved `30 mg` QD oral dose, **unbound `Cmax` is `< 0.016 mcg/mL` (`< 39.5 nM`)** — and lower still for the `600 mg` q2m IM depot.
  - **CSF penetration** is negligible: median CSF-to-plasma ratio is **`0.003`** (`0.002–0.004`).
  - Unless true `Kd/IC50` for CD38 is low-nanomolar (`< 20–40 nM`), realistic clinical doses will **not** achieve meaningful free target engagement in plasma or CNS. Standard oral tablets (`Vocabria`) suffice for systemic total exposure without phytosome/liposomal reformulation, but extreme albumin binding (`>99.8%`) severely caps free drug concentration.

---

## 4. AMES / hERG / DILI / QT Safety & Regimen Classification
- **Genotoxicity / Carcinogenicity (Clean)**: Negative in Ames bacterial reverse mutation assay, mouse lymphoma assay, and in vivo rodent micronucleus assay; negative in 2-year mouse (`7–8×` RHD AUC) and rat (`26×` RHD AUC) carcinogenicity studies.
- **hERG / QT (Clean)**: No hERG (`CHEMBL240`) liability entries in ChEMBL; FDA thorough QT testing at `150 mg` oral q12h × 3 (`2.8×` oral `30 mg` Cmax, `5.6×` IM `600 mg` Cmax) showed **no clinically relevant QTc prolongation**.
- **DILI & Clinical Warnings (Key Risks)**:
  - **Hepatotoxicity**: FDA labels carry a Warning/Precaution for **hepatotoxicity** (transaminase elevations, hepatitis), requiring biochemical monitoring and immediate discontinuation if suspected.
  - **Hypersensitivity & CNS**: Risk of severe hypersensitivity reactions with organ/liver dysfunction, and depressive disorders.
  - **Boxed Warning (Antiviral Stewardship)**: Drug-resistant HIV-1 variants arise if used in undiagnosed HIV-1 infection; mandatory HIV-1 testing is required prior to initiation and before each IM dose.
- **Regimen Classification**: **`INTERMITTENT_PULSE_ONLY`** (and **unsuitable for chronic daily OTC/preventive geroprotective use**; requires prescription monitoring, HIV-1 screening, and hepatic LFT surveillance).

---

## 5. Lab & OTC Access
- **CAS Numbers**: `1051375-10-0` (free base), `1051375-13-3` (sodium salt).
- **Availability**: Commercial research-grade reference material is available from specialty chemical vendors, **not** available OTC or as a cheap generic (prescription-only branded **Vocabria** / **Apretude** / **Cabenuva**).

## Recommended Next Gate
1. Run an in vitro **human CD38 NADase / cyclase enzymatic `IC50` assay** (`1 nM – 100 µM`) alongside an **HIV-1 integrase (`CHEMBL3471`) counter-screen** before committing any further aging resources.
2. Only pursue non-antiviral scaffold hopping (disrupting HIV-1 integrase binding while lowering plasma protein binding from `>99.8%`) if direct CD38 potency is `< 100 nM`.