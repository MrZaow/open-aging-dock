# Tier 1 Primary Audit: Bencianol (`CHEMBL2106469`) for ROCK2 (`CHEMBL2973`)

## 1. Executive Summary & Verdict
- **Audit Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit Classification:** `INTERMITTENT_PULSE_ONLY` *(tentative/conditional — cannot justify `CHRONIC_DAILY_CANDIDATE` without human PK, kinome selectivity, and chronic toxicology; not `REJECTED_CLINICAL_SAFETY` as no overt toxicity flags exist)*
- **Candidate Identity:** **Bencianol** (INN; code `ZY 15051` / `ZY15051`; `CHEMBL2106469`; PubChem CID `65639`; CAS `85443-48-7`; formula `C28H22O6`, MW `454.48 g/mol`; ChEMBL `max_phase = 2.0`, `first_approval = None`).

Bencianol is a semi-synthetic diphenylmethylene-catechin flavonoid with a strong predicted docking affinity (`-10.157 kcal/mol`) and high structural novelty (`max_tanimoto = 0.175`) against **Rho-associated protein kinase 2 (ROCK2; `CHEMBL2973`, UniProt `O75116`)**. Although legacy 1980s vascular pharmacology demonstrates functional vasorelaxant/anti-spasmogenic and endothelial cytoprotective activity, **zero biochemical `IC50`/`Ki` data against ROCK2** and **zero public human PK/clinical trial records** currently prevent validation of target engagement at achievable unbound human plasma concentrations.

---

## 2. Novelty & Target Alignment (`ROCK2` / `CHEMBL2973` / UniProt `O75116`)
- **Literature & Patent Novelty:** PubMed queries return **0 publications** linking Bencianol (`ZY 15051`, CAS `85443-48-7`) to ROCK2, Rho-kinase signaling, or cellular senescence/aging.
- **Structural Novelty:** `max_tanimoto = 0.175` relative to known ROCK2 ligands confirms a distinct polyphenolic chromane-benzodioxole scaffold (`SMILES: Oc1cc(O)c2c(c1)O[C@H](c1ccc3c(c1)OC(c1ccccc1)(c1ccccc1)O3)[C@@H](O)C2`).
- **Docking Pose & Binding Site Contacts:**
  - Consensus binding score: **`-10.157 kcal/mol`** (`conf1 = -9.655 kcal/mol`, `conf2 = -10.659 kcal/mol`), `11` total contacts, `4` polar contacts.
  - Interacting residues: `ALA119_A, ASP232_A, GLU170_A, ILE98_A, LEU221_A, LYS121_A, MET169_A, MET172_A, PHE384_A, TYR171_A`.
  - These encompass the canonical ROCK2 ATP-binding hinge (`GLU170_A`, `TYR171_A`, `MET172_A`), P-loop/hydrophobic pocket (`ILE98_A`, `ALA119_A`, `LEU221_A`, `MET169_A`), catalytic lysine (`LYS121_A`), and DFG-region/C-terminal hydrophobic clamp (`ASP232_A`, `PHE384_A`).
  - **MD Status:** `md_verdict = null` (no molecular dynamics stability confirmation yet).

---

## 3. ChEMBL Pharmacology & Historical Preclinical Evidence
- **ChEMBL Bioactivity & Mechanism:** `CHEMBL2106469` has **0 quantitative bioactivity records** (`chembl_total_nM_records = 0`), **0 documented mechanisms of action**, and **0 linked ChEMBL drug indications**. No `IC50` or `Ki` values exist for ROCK2, ROCK1, or off-target kinases.
- **Verified PubMed Pharmacology:**
  - **Human cerebral/basilar arteries in vitro (`PMID:4084977`, 1985):** Bencianol caused concentration-dependent (`1–100 µg/mL`, equivalent to ~`2.2–220 µM`) reversal of vascular contractions induced by multiple spasmogens (5-HT, noradrenaline, angiotensin II, PGF2α, and thromboxane-A2 mimetic U-46619). Broad reversal across unrelated GPCR agonists is phenotypically compatible with downstream smooth-muscle sensitization modulation (such as RhoA/ROCK or Ca²⁺-handling), though direct kinase inhibition was never tested.
  - **Feline pial arteries in situ (`PMID:2872863`, 1986):** Perivascular application (`1–100 µM`) dose-dependently attenuated norepinephrine (`2.5 × 10⁻³ M`) vasoconstriction, achieving maximal blockade at `100 µM` comparable to the α2-antagonist idazoxan (`RX 781094`), without altering resting tone per se.
  - **Porcine aortic endothelial cells in vitro (`PMID:3959160`, 1986):** Pretreatment at **`0.1–100 nM` (`10⁻¹⁰–10⁻⁷ M`)** conferred cytoprotection against CCl4 (`0.2 µL/mL`) injury across LDH release, scanning EM morphology, and replating survival.

---

## 4. Human Pharmacokinetics, Oral Bioavailability & Exposure vs. Affinity
- **Physicochemical Profile:** MW `454.48 g/mol`, `XLogP = 3.9` (`ALogP = 4.81`), `PSA = 88.38 Å²`, `HBD = 3`, `HBA = 6`, `RotatableBondCount = 3`, `0` Lipinski Ro5 violations, `QED = 0.4119`.
- **Missing Human PK Data:** No human oral bioavailability (`%F`), plasma `Cmax`, unbound fraction (`fu`), half-life, or clinical Phase 2 dosing regimen exist in PubMed, ChEMBL, PubChem, or ClinicalTrials.gov (`clinical_trials_count = 0`).
- **First-Pass Metabolism Risk:** As a resorcinol-bearing (+)-catechin derivative (`5,7-dihydroxy` A-ring plus `3-OH`), Bencianol is structurally susceptible to rapid gut and hepatic phase II conjugation (UGT glucuronidation, SULT sulfation, COMT-like or CYP oxidation) typical of catechins, which frequently restricts parent oral `%F` to low single digits and limits unbound systemic `Cmax`.
- **Exposure-Potency Gap:** While endothelial cytoprotection occurred at `0.1–100 nM` (`PMID:3959160`)—consistent with the theoretical ~`35 nM` affinity implied by `-10.157 kcal/mol`—functional vasorelaxation required `2.2–220 µM` (`PMID:4084977`, `PMID:2872863`), which is likely above realistic unbound human plasma `Cmax`.

---

## 5. Clinical Safety, Toxicology & Commercial Availability
- **Safety Profile:** No hERG inhibition, DILI, carcinogenicity, endocrine toxicity, or FDA black-box warnings are reported in ChEMBL or PubChem; acute in vitro endothelial data (`PMID:3959160`) showed cytoprotection rather than cytotoxicity up to `100 nM`. However, no modern GLP toxicology, kinome selectivity (e.g., vs. ROCK1/PKA/PKC), or Phase 2 clinical adverse-event data are publicly accessible, and systemic ROCK inhibition carries potential class risks of hypotension/vasodilation.
- **Regulatory & Commercial Status:** `CAS 85443-48-7` is **not an approved drug and not commercially available as an OTC supplement**; it is only listed as a research/reference chemical through specialty chemical vendors.
- **Regimen Fit Rationale:** Assigned `INTERMITTENT_PULSE_ONLY` (provisional) rather than `CHRONIC_DAILY_CANDIDATE` due to unverified human PK/first-pass clearance, lack of ROCK2/ROCK1 biochemical `IC50` validation, and absence of chronic human safety data.

---

## 6. Recommended Next Steps
1. **Biochemical Assay:** Measure enzymatic `IC50`/`Ki` against human ROCK2 (`UniProt O75116`) and ROCK1 (plus kinome panel) to test whether `-10.157 kcal/mol` translates to sub-µM potency.
2. **ADME / PK Profiling:** Run hepatocyte stability, Caco-2 permeability, and plasma protein binding (`fu`) to quantify UGT/SULT first-pass liability.
3. **MD Simulation:** Run explicit-solvent MD on the docked `CHEMBL2106469`–ROCK2 hinge complex to verify pose stability prior to wet-lab procurement.