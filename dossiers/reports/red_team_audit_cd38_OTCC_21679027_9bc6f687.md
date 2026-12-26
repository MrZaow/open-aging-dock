<!-- task_key=red_team_audit:cd38_OTCC_21679027 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

## Red-Team Audit Summary: Withanone (`OTCC_21679027`) vs. CD38 (`CHEMBL4660` / `P28907`)

**Audit Verdict:** `DOWNGRADE_RISK` (challenges `prior_verdict: UNCERTAIN_NEEDS_DATA`)  
**Regimen Classification:** `REJECTED_CLINICAL_SAFETY` for chronic daily geroprotective dosing (requires structural de-risking and enzymatic counter-screening; halt further GPU MD compute).

---

### 1. Challenge to Prior Verdict & Computational Assumptions
The prior assessment flagged `UNCERTAIN_NEEDS_DATA` based on favorable *in silico* binding (`consensus_kcal = -11.405`, `STABLE_BINDER`, `md_rmsd_mean_A = 1.217 Å`) versus missing biochemical IC50 and safety/PK gaps. However, critical structural and mechanistic evidence warrants an immediate **downgrade** rather than neutral data-gathering or further GPU MD:
- **Reactive Electrophile / PAINS-Like Structural Alerts:** The verified SMILES of Withanone (PubChem CID `21679027`, CAS `27570-38-3`, MW `470.6 g/mol`, `XLogP = 3.1`, `RotatableBondCount = 2`) contains both an **α,β-unsaturated ketone** (2-en-1-one Michael acceptor) and an **epoxide**, alongside an α,β-unsaturated δ-lactone. Non-covalent docking and equilibrium MD do not capture irreversible thiol/nucleophile reactivity, covalent off-target protein/DNA alkylation, or false-positive assay interference.

---

### 2. PubMed Novelty (Target Validation)
- **CD38 Enzymatic Novelty:** Direct enzymatic inhibition (IC50/Ki) of human **CD38** (`CHEMBL4660`, UniProt `P28907`) NAD+-glycohydrolase or ADP-ribosyl cyclase activity by isolated Withanone is **unverified** (`pubmed_novelty: []`).
- **Literature Context:** Published *Withania somnifera* studies linking to CD38 report indirect immunological modulation (reduced `CD38+CD8+` T-cell activation markers in human cohorts) or NF-κB-mediated surface CD38 alterations in B-cell/lymphoma models tested with **Withaferin A**, not direct catalytic CD38 blockade by Withanone.

---

### 3. Oral Bioavailability, Delivery & Clinical PK/Dose Realism
- **Preclinical PK (`PMID:39793220`):** In Sprague-Dawley rats, pure Withanone exhibits **poor, saturable oral bioavailability (<15%)** and non-proportional systemic exposure. Oral dosing at 10, 20, and 40 mg/kg produced total plasma $C_{\max}$ values of only **60.53 ± 20.33 ng/mL** (~0.13 µM), **116.30 ± 16.89 ng/mL** (~0.25 µM), and **91.62 ± 6.20 ng/mL** (~0.19 µM), respectively—demonstrating absorption saturation above 20 mg/kg.
- **Human Clinical PK & Trial Gap:** `NCT07008300` (*Safety, Tolerability, and Pharmacokinetics of an Oral Withania Somnifera Product in Older Adults*, Early Phase 1, 120/240 mg crossover) was **WITHDRAWN** before enrollment (`count = 0`) due to time and budgetary constraints. Across human studies of *Withania somnifera* extracts, quantified individual withanolide plasma $C_{\max}$ typically spans **0.1–49.5 ng/mL** (and up to ~86 ng/mL for *total* withanolides in specialized enhanced-bioavailability formulations), with isolated Withanone largely sparse or unquantified.
- **Unbound $C_{\max}$ vs. Potency Realism:** Accounting for low oral %F, extensive hepatic glutathione (GSH) scavenging, and plasma protein binding (expected high for `XLogP 3.1` steroidal lactones), **unbound human plasma $C_{\max}$ at realistic oral doses is likely in the low- or sub-nanomolar range**—inadequate for target engagement unless enzymatic $K_i$ is sub-nanomolar (unlikely for an unoptimized phytochemical). Liposomal/phytosomal delivery could raise absorption, but would simultaneously elevate hepatic exposure to a reactive electrophile.

---

### 4. Regimen & Safety Fit
- **Genotoxicity & Mechanistic DILI (`PMID:34345852`):** Withanone forms **non-labile covalent adducts with DNA nucleosides (dG, dA, dC)** and induces DNA damage in HepG2 cells when cellular **glutathione (GSH) is limited or depleted**.
- **Clinical DILI Signal (NIH LiverTox):** Commercial *Withania somnifera* (Ashwagandha) products are increasingly linked in *LiverTox* and pharmacovigilance case series to **idiosyncratic drug-induced liver injury (DILI)** (hepatocellular or mixed hepatitis, typically emerging weeks to months after daily initiation). Aging adults face heightened risk due to lower baseline hepatic GSH reserves and polypharmacy.
- **Unassessed Liabilities:** Direct **hERG** channel IC50, **blood-brain barrier (BBB)** penetration metrics, and chronic multi-organ genotoxicity data for pure Withanone remain absent in pre-fetched public records.
- **Regimen Verdict:** **`REJECTED_CLINICAL_SAFETY`** for chronic daily anti-aging use; even intermittent pulse dosing is unattractive given covalent DNA-adduct risk under transient GSH depletion.

---

### 5. Lab & OTC Access
- **CAS & Research Vendors:** Confirmed **CAS `27570-38-3`** (PubChem CID `21679027`). Pure Withanone is commercially available strictly as a laboratory/analytical chemical from **Cayman Chemical (`11804`)**, **Sigma-Aldrich (`PHL82683`)**, and **MedChemExpress (`HY-129692`)**.
- **Not an Isolated OTC Generic:** Withanone is **not** sold OTC as a pure, standardized single-molecule generic; OTC Ashwagandha extracts contain variable, unstandardized mixtures of withanolides (often co-containing cytotoxic Withaferin A and variable root/leaf ratios).

---

### 6. Actionable Recommendation
1. **Halt additional GPU MD compute** on native Withanone (`OTCC_21679027`).
2. **Require mandatory counter-screening** before any further consideration: (a) cell-free human CD38 (`CHEMBL4660`) enzymatic IC50 with and without DTT/GSH (to rule out covalent/promiscuous thiol reactivity), and (b) HepG2 cytotoxicity/γH2AX genotoxicity under BSO-mediated GSH depletion.
3. Unless converted to a non-electrophilic analog lacking the reactive Michael acceptor/epoxide warheads, deprioritize in favor of non-reactive, clinically reversible CD38 scaffolds.