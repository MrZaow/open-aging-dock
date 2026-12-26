## Executive Audit Summary: PF-04457845 (`BROAD_03341`) on ROCK2 (`CHEMBL2973`)

**PF-04457845** (Redafamdastat, JZP-150; `CHEMBL1651534`, PubChem `CID 24771824`, CAS `1020315-31-4`) is a Phase 2 clinical-stage, irreversible covalent inhibitor of **fatty acid amide hydrolase-1 (FAAH1)** (`CHEMBL2243`, human `IC50 = 1.8–7.2 nM`, `kinact/Ki = 40,300 M^-1 s^-1`). While in silico docking (`-10.592 kcal/mol` consensus; `conf1 = -10.69`, `conf2 = -10.495`) and MD (`STABLE_BINDER`, `RMSD = 2.142 Å`, interaction `-26.89 kcal/mol`) suggest plausible hinge/P-loop pocket complementarity with **ROCK2** (`CHEMBL2973`, UniProt `O75116`), **existing orthogonal kinase profiling in ChEMBL directly contradicts ROCK2 activity**: in the DiscoverX ScanMax binding screen (`CHEMBL4879939`, document `CHEMBL4507297`), PF-04457845 was **Not Active** against human ROCK2 (`100.0% Control`, i.e., 0% displacement/inhibition at `1,000 nM` / `10 µM`).

---

## 1. PubMed Novelty & Target Selectivity vs. ROCK2
- **PubMed Novelty:** Searches across PubMed (`pubmed_novelty = []` and targeted queries for `PF-04457845` + `ROCK2` / `Rho-associated` / `Rho kinase`) returned **zero publications** linking PF-04457845 to ROCK2 inhibition or modulation.
- **Experimental Counter-Evidence (ChEMBL):** Although chemically novel relative to known ROCK2 scaffolds (`max_tanimoto = 0.181`), PF-04457845 has already been screened against `CHEMBL2973` (ROCK2) in `CHEMBL4879939` (ScanMax, DiscoverX) and registered **`100.0% Control` ("Not Active")**.
- **On-Target Pharmacology:** PF-04457845 was engineered as an exquisite, proteome-selective serine hydrolase inhibitor (`PMID:21505060`) that irreversibly carbamylates FAAH1 (`CHEMBL2243` human `IC50 = 7.2 nM`, `CHEMBL3229` rat `IC50 = 7.4 nM`). At realistic clinical exposures, virtually all pharmacological effect in vivo is driven by complete (>97%) FAAH1 blockade and consequent elevation of anandamide and related N-acylethanolamines (`PMID:22044402`, `PMID:26082009`).

---

## 2. Oral Bioavailability, Human PK & Dose Realism
- **Preclinical Absorption & Permeability:** High passive permeability in MDCK (`15.2–20.2 × 10^-6 cm/s`, efflux ratio `1.33`, `CHEMBL614068`) and high oral bioavailability in preclinical species (`%F = 88.0%` in rat `CHEMBL376`, `58.0%` in dog `CHEMBL373`), with moderate microsomal clearance (`t1/2 = 1.75 h`, `CHEMBL613373`). No phytosome, liposomal, or sublingual delivery enhancement is required.
- **Human Clinical PK (`NCT00836082`, `PMID:22044402`):** Rapid oral absorption (`Tmax = 0.5–1.2 h`), no clinically meaningful food effect, and target-mediated drug disposition (TMDD) at low doses (supraproportional exposure from `0.1–10 mg`, dose-proportional `10–40 mg`).
  - **4 mg PO (Phase 2 clinical dose, `NCT00981357`):** Total plasma `Cmax ≈ 13.9 ng/mL` (`30.5 nM` at `MW = 455.4 g/mol`). Assuming `~90%` plasma/microsomal protein binding (`fu ≈ 0.10`, `CHEMBL613373`), **unbound human `Cmax ≈ 3.1 nM`**.
  - **10 mg PO single dose:** Total `Cmax ≈ 53.7 ng/mL` (`117.9 nM`; unbound `≈ 11.8 nM`).
  - **40 mg PO single dose:** Total `Cmax ≈ 129 ng/mL` (`283.3 nM`; unbound `≈ 28.3 nM`).
- **PK vs. Affinity Realism:** Even though docking (`-10.592 kcal/mol`) predicts ~17 nM affinity, experimental DiscoverX ScanMax data (`CHEMBL4879939`) show **no ROCK2 binding even at 1–10 µM** (`35×–3,200×` above unbound clinical `Cmax`), indicating that the predicted docking score is a false-positive affinity estimate for ROCK2.

---

## 3. Clinical Safety Profile & Regimen Classification
- **Clinical Trials & Tolerability:** Evaluated across 5 completed clinical trials (`NCT00836082` Phase 1 SAD/MAD; `NCT00981357` Phase 2 knee osteoarthritis, 4 mg QD; `NCT01092845` Phase 1 sleep; `NCT01618656` Phase 2 cannabis withdrawal; `NCT01665573` Early Phase 1 fear response).
- **Safety Findings:** Well tolerated in healthy volunteers (`PMID:22044402`), osteoarthritis patients (`PMID:22727500`; terminated for analgesic futility, not toxicity), and cannabis use disorder (`PMID:30528676`). Unlike the non-selective FAAH inhibitor BIA 10-2474 (`PMID:31901141`), PF-04457845 exhibits clean selectivity without cannabinoid-like psychotomimetic/motor AEs, clinical DILI flags, or hERG/CYP liabilities (`CYP3A4 IC50 = 30 µM` [`CHEMBL340`], `CYP2D6 IC50 = 14.5 µM` [`CHEMBL289`]; `0` hERG flags in ChEMBL). Non-clinical toxicology noted monitoring boundaries in male reproductive tract, liver, and CNS at high multiples.
- **Regimen & Safety Classification:** **`CHRONIC_DAILY_CANDIDATE`** (clinically proven safe for chronic daily oral dosing at `4 mg QD` for ≥2–4 weeks), **but NOT viable for ROCK2 repurposing** unless enzymatic IC50 disproves `CHEMBL4879939`, due to confirmed ROCK2 inactivity at `1–10 µM` and unavoidable >97% covalent FAAH1 inhibition at ≥0.5 mg/day.

---

## 4. Commercial & Lab Access
- **CAS Number:** `1020315-31-4` (verified via PubChem `CID 24771824` and vendor catalogs).
- **Vendor / OTC Status:** Not an approved prescription or OTC generic drug (failed Phase 2 OA pain efficacy; later licensed as JZP-150). Readily available as a high-purity research biochemical from **Cayman Chemical**, **MedChemExpress (MCE)**, **Selleckchem**, and **Sigma-Aldrich**.

---

## Final Audit Verdict
**`UNCERTAIN_NEEDS_DATA`** — Clinically safe and orally bioavailable (`CHRONIC_DAILY_CANDIDATE`), with no PubMed link to ROCK2, **but experimental DiscoverX ScanMax data in ChEMBL (`CHEMBL4879939`) show 0% ROCK2 inhibition (`100.0% Control`, Not Active at `1–10 µM`)**. Requires direct orthogonal enzymatic ROCK2 IC50 verification before further investment, and chronic FAAH1 covalent blockade would strongly confound any in vivo ROCK2 readout.