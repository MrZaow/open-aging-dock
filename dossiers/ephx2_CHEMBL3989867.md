# Primary Scientific Audit: Bictegravir Sodium (`CHEMBL3989867`) on sEH / EPHX2 (`CHEMBL2409`)

## 1. Executive Summary & Regimen Classification
- **Verdict:** `PROMISING_NOVEL`
- **Regimen & Safety Fit:** **`CHRONIC_DAILY_CANDIDATE`** (mechanistically compatible with once-daily oral dosing as a single agent, contingent on biochemical validation of EPHX2 $\text{IC}_{50}$/$K_i$ and sourcing pure bictegravir API rather than the marketed triple-drug HIV tablet).
- **Target & Ligand Identifiers:** Human Bifunctional epoxide hydrolase 2 (sEH / *EPHX2*, `CHEMBL2409`, UniProt `P34913`) paired with Bictegravir sodium (`CHEMBL3989867`; free-acid parent `CHEMBL3989866`; PubChem CID `102593990`; CAS `1807988-02-8`; salt MW `471.4` g/mol).

---

## 2. PubMed Novelty & ChEMBL Pharmacology
- **Target Novelty:** PubMed literature search (`pubmed_novelty: []`) and targeted web checks returned **0 publications** linking bictegravir to `EPHX2` or soluble epoxide hydrolase (`sEH`) modulation. ChEMBL records **0 bioactivity entries** (`chembl_total_nM_records: 0`) for bictegravir against `CHEMBL2409`.
- **Structural Novelty:** `max_tanimoto = 0.2198` against known EPHX2 ligands, indicating a distinct chemotype unrelated to classical diaryl-urea sEH inhibitors (e.g., TPPU, EC5026).
- **Known Primary Pharmacology:** Parent bictegravir (`CHEMBL3989866`) is an FDA/EMA-approved second-generation HIV-1 integrase strand transfer inhibitor (INSTI) with potent antiviral activity against `CHEMBL3471` (HIV-1 integrase $\text{IC}_{50} = 7.5\text{ nM}$, $\text{EC}_{50} = 5.0\text{ nM}$) and `CHEMBL378` (HIV-1 $\text{EC}_{50} = 1.0\text{ nM}$).

---

## 3. Computational Binding & Molecular Dynamics
- **Docking & Drug-Likeness:** Consensus docking affinity of **`-11.281 kcal/mol`** (`conf1 = -11.221 kcal/mol`, `conf2 = -11.341 kcal/mol`), `QED = 0.7549`, and `3` rotatable bonds.
- **Active-Site Contacts:** Forms `14` contacts (`5` polar) directly within the EPHX2 hydrolase catalytic pocket, engaging catalytic residue `ASP335_A` alongside `ASP496_A`, `TRP336_A`, `GLN384_A`, `LEU408_A`, `LEU499_A`, `MET419_A`, `PHE267_A`, `PHE381_A`, and `PHE497_A`.
- **MD Stability:** Classified as `STABLE_BINDER` (`md_rmsd_mean_A = 2.301` Å; `md_interaction_kcal = -22.74 kcal/mol`), supporting stable pocket residence despite lacking a canonical urea pharmacophore.

---

## 4. Oral Bioavailability, Metabolism & Clinical PK Realism
- **Oral Absorption (`%F`) & Delivery:** While an exact absolute `%F` is not defined on the FDA label, human mass-balance/ADME data demonstrate robust oral absorption (`>60%` to `>64%`) with rapid $T_{\max}$ (`2–4 h`) and no clinically meaningful food effect. No liposomal, phytosome, or sublingual reformulation is required.
- **First-Pass & Systemic Metabolism:** Cleared via dual **CYP3A4** oxidation and **UGT1A1** glucuronidation, with P-gp interaction potential (`PMID:40518723`), eliminating into feces (~60%) and urine (~35%) with a long terminal half-life ($t_{1/2} \approx 17–18\text{ h}$).
- **Unbound Plasma $C_{\max}$ vs. Predicted Affinity:**
  - At the standard clinical oral dose of **50 mg/day**, steady-state total plasma $C_{\max}$ is **6.15–9.46 µg/mL** (~**13.7–21.0 µM** free acid).
  - Bictegravir is **>99% plasma protein bound** (free fraction $f_u \approx 0.25\%$), yielding an estimated **unbound $C_{\max,u} \approx 34–53\text{ nM}$**.
  - This unbound exposure (`34–53 nM`) overlaps with the single-digit to low-nanomolar potency range implied by `-11.281 kcal/mol`, though docking routinely overestimates experimental affinity and direct `P34913` $\text{IC}_{50}$/$K_i$ measurement is mandatory before assuming clinical target engagement.

---

## 5. Safety Profile, Regimen Fit & Commercial Access
- **Safety & Black-Box Context:** As an antiretroviral agent, bictegravir is generally well tolerated in chronic daily human use (most common AEs: diarrhea, nausea, headache; mild benign creatinine elevation via OCT2/MATE1 inhibition). **Crucial formulation distinction:** the FDA Black Box Warning on **Biktarvy** (acute post-treatment exacerbation of Hepatitis B) is attributable to the co-formulated NRTIs (emtricitabine and tenofovir alafenamide), not bictegravir itself. Key liabilities for pure bictegravir are **CYP3A4/UGT1A1 drug-drug interactions** (`PMID:40518723`; contraindicated with strong inducers like rifampin/St. John's wort or OCT2/MATE1 substrates like dofetilide) and potential chronic antiretroviral resistance pressure if used in HIV-positive individuals without combination therapy.
- **Lab & Commercial / OTC Access:** CAS `1807988-02-8` (`CHEMBL3989867`) is available from specialty chemical suppliers for *in vitro* sEH enzymatic validation. Clinically, it is **Rx-only**, **NOT available OTC**, has **no cheap generic**, and is commercially marketed solely as the fixed-dose triple combination **Biktarvy** (50/200/25 mg).

---

## 6. Recommended Next Gate
1. Run an *in vitro* recombinant human sEH (`UniProt:P34913` / `CHEMBL2409`) biochemical hydrolase assay ($\text{IC}_{50}$ / $K_i$) using pure bictegravir sodium (`CAS 1807988-02-8`) to verify sub-100 nM potency compatible with human unbound $C_{\max}$ (`34–53 nM`).
2. Confirm absence of off-target cytotoxicity in primary human hepatocytes/cardiomyocytes prior to any repurposing study.