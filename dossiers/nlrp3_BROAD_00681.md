# Tier 1 Primary Audit: BFH772 (`BROAD_00681`) vs. NLRP3 (`CHEMBL1741208`)

## 1. Verdict & Regimen Classification
- **Audit Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit Classification:** `REJECTED_CLINICAL_SAFETY` (neither `CHRONIC_DAILY_CANDIDATE` nor `INTERMITTENT_PULSE_ONLY` is viable)
- **Summary Rationale:** Although BFH772 shows favorable *in silico* docking and MD stability against NLRP3 and has no prior experimental NLRP3 association, it is an unapproved, topical-only (Phase 2) Novartis tyrosine kinase inhibitor with sub-nanomolar to low-nanomolar potency against VEGFR2 (`IC50 = 1.3–4.6 nM`; VEGF-HUVEC proliferation `IC50 < 0.01 nM`) and nanomolar off-target activity against RET, PDGFRβ, and mutant KIT (`IC50 = 27–30 nM`). Systemic dosing required to engage an unvalidated secondary target like NLRP3 carries unacceptable mechanism-based anti-angiogenic and vascular toxicities with no established human oral safety or PK data.

---

## 2. Compound Identity, Physicochemistry & Commercial Status
- **Identifier:** BFH772 (`BFH-772`, `BROAD_00681`)
- **CAS Number:** `890128-81-1` (verified via PubChem & chemical suppliers)
- **Database IDs:** PubChem CID `24756034` | ChEMBL `CHEMBL4080062` (`max_phase = 2.0`, `oral = False`)
- **Formula & Physicochemistry:** `C23H16F3N3O3`, MW `439.39 g/mol` (`439.4` in PubChem), XLogP `4.2` (ChEMBL ALogP `5.19`, 1 Lipinski violation), PSA `84.34 Å²`, HBD `2`, HBA `5`, Rotatable Bonds `5`, QED `0.4474`
- **Commercial / OTC Availability:** **Not an approved drug and not available OTC.** Available strictly as a research-grade chemical probe/reagent from specialty vendors (e.g., Cayman Chemical, MedChemExpress, SelleckChem).

---

## 3. Target Novelty & *In Silico* NLRP3 Binding Assessment
- **Target:** NACHT, LRR and PYD domains-containing protein 3 (`NLRP3`, `CHEMBL1741208`, UniProt `Q96P20`)
- **Computational Profile:**
  - Consensus docking score: `-9.805 kcal/mol` (`conf1`: `-9.707 kcal/mol`, `conf2`: `-9.902 kcal/mol`)
  - Ligand similarity to known NLRP3 actives: `max_tanimoto = 0.25`
  - Binding interactions: `13` contacts (`4` polar) across `ALA227_A, ALA228_A, ARG578_A, ASP662_A, GLY229_A, ILE411_A, LEU413_A, PHE575_A, THR439_A, THR524_A`
  - Molecular dynamics: `STABLE_BINDER`, mean RMSD `2.11 Å`, interaction energy `-26.58 kcal/mol`
- **Literature & Assay Novelty:**
  - **ChEMBL:** `0` bioactivity records for `CHEMBL4080062` against `CHEMBL1741208` (NLRP3).
  - **Literature (EuropePMC / PubMed):** No experimental publications link BFH772 to NLRP3, inflammasome inhibition, or aging/senescence (`PMID:26629594` covers oncology/angiogenesis; `PMID:39168013` is an *in silico* rosacea repositioning study; `PMID:25919144` is a Cochrane rosacea review). Target engagement against NLRP3 is computationally novel but completely unvalidated *in vitro*.

---

## 4. Known ChEMBL Pharmacology & Off-Target Liability
BFH772 was designed by Novartis as a selective, potent ATP-competitive **VEGFR2 (KDR, `CHEMBL279`)** inhibitor (`PMID:26629594`, ChEMBL document `CHEMBL5252510` and `CHEMBL4052831`). Measured potencies demonstrate extreme primary-target and multi-kinase engagement at low nanomolar concentrations:
- **Primary Target — VEGFR2 (`CHEMBL279`):**
  - Recombinant human VEGFR2 kinase domain: `IC50 = 2.7 nM` (`pChEMBL 8.57`)
  - HUVEC VEGFR2 autophosphorylation: `IC50 = 3.0 nM` (`pChEMBL 8.52`)
  - CHO VEGFR2 autophosphorylation: `IC50 = 4.6 nM` (`pChEMBL 8.34`)
  - Ba/F3 KDR / Tel-KDR proliferation: `IC50 = 1.3 nM` (`CHEMBL4052831`) and `2.0 nM` (`CHEMBL5252510`)
  - VEGF-stimulated HUVEC proliferation: `IC50 < 0.01 nM` (vs. bFGF-stimulated HUVEC `IC50 > 3000 nM`)
- **Potent Off-Target Kinases:**
  - **PDGFRβ (`CHEMBL1913`):** Autophosphorylation `IC50 = 30.0 nM`; Ba/F3 Tel-PDGFRβ proliferation `IC50 = 27.0 nM`
  - **RET (`CHEMBL2041`):** Autophosphorylation `IC50 = 30.0 nM`; Ba/F3 PTC3-RET proliferation `IC50 = 104.0 nM`
  - **c-KIT K642E (`CHEMBL1936`):** Mutant autophosphorylation `IC50 = 30.0 nM` (WT recombinant KIT `IC50 > 2000 nM`)
  - **VEGFR3 (`CHEMBL1955`) & VEGFR1 (`CHEMBL1868`):** `IC50 = 1100.0 nM` and `1700.0 nM`

---

## 5. Pharmacokinetics, Bioavailability & Exposure vs. Affinity
- **Preclinical Rat PK (`PMID:26629594` / `CHEMBL5252510`, OFA rat at `3 mg/kg p.o.` and `1 mg/kg i.v.`):**
  - Oral bioavailability `F = 46.0%`, `Tmax = 2.0 hr`, oral `t1/2 = 4.1 hr`
  - Dose-normalized `Cmax/dose = 1.57 µmol/L`, `AUC/dose = 13.2 µmol·L⁻¹·hr`
  - IV `CL = 3.0 mL/min/kg`, `Vdss = 0.63 L/kg`, IV `t1/2 = 2.5 hr`
- **Human PK & Route Gap:** Human oral `%F`, clinical oral dose, plasma protein binding (`fu`), and human unbound `Cmax` are **not publicly reported**. Notably, ChEMBL flags `oral = False` because clinical translation pivoted strictly to **topical** dermatologic formulations.
- **Therapeutic Window Failure:** Achieving unbound systemic concentrations capable of engaging an unvalidated secondary pocket on NLRP3 (predicted `-9.805 kcal/mol`, typically high-nanomolar to micromolar cellular `IC50`) would exceed BFH772's human VEGFR2 cellular `IC50` (`< 0.01–3.0 nM`) by **100- to >1,000-fold** and saturate PDGFRβ/RET (`~30 nM`).

---

## 6. Clinical Trials & Safety Assessment
- **Clinical Trials (ClinicalTrials.gov, Novartis-sponsored):**
  - `NCT00987870` (Phase 1/2, `COMPLETED`, **no posted results**): Topical **BFH772 1% cream and 1% ointment** vs. placebo and calcipotriol/betamethasone in psoriasis.
  - `NCT01449591` (Phase 2, `COMPLETED`, **no posted results**): Topical **BFH772 1% ointment** vs. vehicle and metronidazole (`Noritate 1% cream`) over 12 weeks in erythemato-telangiectatic rosacea.
- **Safety Risks & Gaps:**
  - **No systemic human safety dossier:** Neither Phase 1/2 trial tested oral administration or posted adverse event results; human hERG, DILI, and chronic systemic toxicology data are absent from public registries and ChEMBL.
  - **Class-defining anti-angiogenic toxicity:** Potent systemic VEGFR2/PDGFRβ/RET inhibition carries well-established clinical liabilities—including hypertension, endothelial dysfunction, impaired wound healing, proteinuria, hemorrhage, and GI/cardiovascular toxicity—that are incompatible with chronic or intermittent geroprotective repurposing.