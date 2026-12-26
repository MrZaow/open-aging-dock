# Primary Audit: Zatolmilast (`CHEMBL4541964`) vs 15-PGDH (`CHEMBL1293255`)

## 1. Executive Summary & Regimen Classification
- **Candidate:** Zatolmilast (`BPN14770`, `CHEMBL4541964`, PubChem `CID:90111638`, CAS `1606974-33-7`, MW `405.8`, `XLogP = 5.4`, `QED = 0.5974`).
- **Target:** Human 15-Hydroxyprostaglandin dehydrogenase `[NAD(+)]` (`15-PGDH` / `HPGD`, `CHEMBL1293255`, UniProt `P15428`), a validated pro-aging "gerozyme" whose inhibition restores tissue PGE2 to promote muscle and cartilage regeneration (`PMID:41308124`).
- **Verdict:** `PROMISING_NOVEL` — Genuine repurposing novelty (`0` PubMed hits linking zatolmilast to `15-PGDH`, `max_tanimoto = 0.2027`), strong consensus docking (`-10.36 kcal/mol`) and MD stability (`1.787 Å` RMSD, `-31.91 kcal/mol`), high preclinical oral bioavailability (`80–82%`), and clean Phase 3 clinical safety.
- **Regimen Fit:** **`CHRONIC_DAILY_CANDIDATE`** — Supported by human `t1/2 ~ 8–10 h`, linear oral PK at `15–50 mg` (`25 mg BID` clinical regimen), clean multi-month safety in Phase 2/3 Fragile X trials, and absence of vascular/hERG/genotoxic flags (`PMID:31013090`). Caveat: potent co-inhibition of `PDE4D` (`IC50 = 7.4–7.8 nM`) is unavoidable during chronic systemic dosing, so Tier 2 biochemical `15-PGDH` `IC50`/`Ki` confirmation is required to verify selectivity and therapeutic window.

---

## 2. PubMed Novelty & Computational Binding Evidence
- **Literature Novelty:** PubMed queries for `(zatolmilast OR BPN14770) AND (15-PGDH OR HPGD OR prostaglandin)` returned **0 results** (`pubmed_novelty = []`). All 23 PubMed records for zatolmilast focus on `PDE4D` modulation in Fragile X Syndrome (`PMID:39488698`), Alzheimer's disease, or neuroinflammation (`PMID:37525115`). Structural similarity to known `15-PGDH` inhibitors is low (`max_tanimoto = 0.2027`).
- **Docking & Molecular Dynamics:**
  - **Consensus Score:** `-10.36 kcal/mol` (`conf1 = -10.027 kcal/mol`, `conf2 = -10.692 kcal/mol`), nominally corresponding to low-nanomolar affinity (~25 nM) subject to enzymatic confirmation.
  - **Binding Pocket & Contacts:** `13` protein-ligand contacts (`4` polar) engaging `ASN95_A, GLN147_A, GLN148_A, GLY184_A, ILE190_A, ILE210_A, LEU139_A, LEU191_A, MET143_A, MET213_A`.
  - **MD Stability:** `STABLE_BINDER` with mean ligand RMSD `1.787 Å` and MD interaction energy `-31.91 kcal/mol`.

---

## 3. ChEMBL Pharmacology & Off-Target Profile
- **Primary Annotated Mechanism (`CHEMBL4541964`):** Selective negative allosteric modulator/inhibitor of phosphodiesterase 4D (`PDE4D`, `CHEMBL288`; `PMID:31013090`, `PMID:39125619`):
  - `PDE4D3` UCR1 S54D mutant: `IC50 = 7.4 nM` (`pChEMBL 8.13`)
  - `PDE4D7` UCR1 S129D mutant: `IC50 = 7.8 nM` (`pChEMBL 8.11`)
  - `PDE4D2`: `IC50 = 127.0 nM` (`pChEMBL 6.90`)
  - Wild-type `PDE4D7` UCR1: `IC50 = 1018.0 nM` (`pChEMBL 5.99`); UCR2-deleted catalytic domain: `IC50 = 6561.0 nM` (`pChEMBL 5.18`)
  - `PDE4B1` UCR1 S133D (`CHEMBL275`): `IC50 = 2013.0 nM` (`pChEMBL 5.70`, >250-fold selective for activated dimeric `PDE4D`).
- **CYP450 Panel (Low DDI Risk):** `CYP3A4` (`CHEMBL340`) `IC50 = 15,000 nM` (`pChEMBL 4.82`); `CYP2C19` (`CHEMBL3622`) `IC50 = 43,000 nM` (`pChEMBL 4.37`); `CYP2D6` (`CHEMBL289`) `IC50 > 100,000 nM`; `CYP2C9` (`CHEMBL3397`) `IC50 > 51,000 nM`. Clinical DDI study with rosuvastatin completed (`NCT07011992`).
- **Target Gap:** No experimental `15-PGDH` (`CHEMBL1293255`) `IC50`/`Ki` record exists in ChEMBL or PubMed.

---

## 4. Human Oral Bioavailability, PK & Unbound Cmax Analysis
- **Absorption & First-Pass Stability:** Preclinical oral bioavailability (`%F`) is `82.0%` in C57Bl6 mice, `80.0%` in rats, and `80.0%` in dogs (`CHEMBL612558`, `PMID:31013090`). Human liver microsomal stability is high (`88.0%` parent remaining at `1 µM` after 30 min; matched in dog/rat/mouse). Permeability in MDCK-MDR1 cells is high (`Papp A->B = 53.0 × 10^-6 cm/s`, efflux ratio `1.3` in ChEMBL; `3.72–7.18 × 10^-6 cm/s` and efflux ratio `<1.92` in `PMID:37525115`, confirming it is not a P-gp substrate). Aqueous kinetic solubility at pH 7.4 is `95,000 nM` (`95 µM`, `CHEMBL2362975`).
- **Clinical Dosing & Human PK:** Investigated in human Phase 1–3 trials at oral doses of `15–50 mg` (typically `25 mg BID`; single doses up to `100 mg`), exhibiting linear dose-proportional PK and a human plasma half-life (`t1/2`) of `~8–10 hours` (mouse `t1/2 = 10.0 h`, brain-to-plasma ratio `0.45`). Exact human `%F` and numerical human `Cmax` at `25 mg BID` are proprietary/unpublished in peer-reviewed abstracts (`PMID:39488698` reports serum levels correlated with EEG N1 amplitude).
- **Unbound Plasma Exposure vs Predicted Affinity:**
  - Human plasma protein binding (`PPB`) is **`99.5%`** (unbound fraction **`fu = 0.005`**, `CHEMBL612558`).
  - In ICR mice (`CHEMBL612558`), oral dosing at `0.3 mg/kg` yields total `Cmax = 377.03 nM` (unbound `Cmax,u ≈ 1.89 nM`), while `3–10 mg/kg` po (allometrically equivalent to `~17–57 mg` human dose, bracketing the `25 mg` clinical dose) yields total `Cmax = 28,265.16 nM` (unbound **`Cmax,u ≈ 141.3 nM`**).
  - Thus, clinically relevant exposure reaches unbound concentrations sufficient to engage low-to-mid nanomolar targets (consistent with `-10.36 kcal/mol` predicted binding), though direct human `Cmax,u` and biochemical `15-PGDH` `IC50` remain to be measured.

---

## 5. Clinical Safety & Regulatory / Commercial Status
- **Preclinical Safety (`CHEMBL612558`, `PMID:31013090`):**
  - **hERG (`KCNH2`, `CHEMBL240`):** `IC50 > 10,000 nM` (low QT/arrhythmia risk).
  - **Genotoxicity & Vascular Tox:** Bacterial mutagenicity (Ames) Non-Toxic; 28-day rat and 90-day dog microscopic vascular toxicity studies Not Toxic (overcoming classical PDE4 vasculitis liability).
  - **Emesis & Tolerability:** No emesis in ferrets (up to `30 mg/kg` po) or cynomolgus monkeys (up to `50 mg/kg` po); rat CNS/pulmonary up to `60 mg/kg` po and dog CV at `100 mg/kg` po Not Toxic. Inappetence/weight loss (rat) and emesis/tremor/weight loss (dog) occurred only at `100 mg/kg` po.
- **Clinical Trial Safety:** Advanced across 5 registered trials (`NCT05358886` Phase 3 completed, `NCT05367960` Phase 3 open-label extension, `NCT05163808` Phase 2/3 completed in Fragile X Syndrome; `NCT06717438` Phase 2 in PPP2R5D; `NCT07011992` Phase 1). No FDA black-box warnings or DILI signals reported; allosteric `PDE4D` selectivity avoids the dose-limiting GI emesis of non-selective PDE4 inhibitors.
- **CAS & Commercial Availability:** Verified CAS **`1606974-33-7`** (`CID:90111638`). **Not FDA/EMA-approved and not available OTC**; investigational Phase 3 clinical candidate (Tetra Therapeutics / Shionogi), commercially accessible solely as a research reagent for preclinical testing.

---

## 6. Recommended Next Validation Steps
1. Perform biochemical human `15-PGDH` (`UniProt:P15428`) enzymatic `IC50`/`Ki` assay (`± NAD+`) to verify potency vs `PDE4D` (`IC50 = 7.4 nM`).
2. Quantify `PGE2` preservation and myogenic/chondrogenic regeneration readouts in aged primary cells (`PMID:41308124`).
3. Confirm human unbound `Cmax,u` at `25 mg BID` relative to measured `15-PGDH` `IC50`.