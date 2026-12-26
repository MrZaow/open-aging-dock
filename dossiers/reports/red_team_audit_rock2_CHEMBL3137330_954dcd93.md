<!-- task_key=red_team_audit:rock2_CHEMBL3137330 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

# Red-Team Audit: Cabotegravir Sodium (`CHEMBL3137330`) on ROCK2

## 1. Executive Challenge to Prior Verdict (`UNCERTAIN_NEEDS_DATA` → `DOWNGRADE_RISK`)
Do **not** allocate further GPU MD compute to `rock2_CHEMBL3137330`. While consensus docking (`-10.018 kcal/mol`), MD stability (`STABLE_BINDER`, mean RMSD `0.825 Å`), and low scaffold similarity (`Tanimoto 0.1881`) look superficially novel, three red-team blockers justify immediate **downgrade**:
1. **Likely Chelating/Anionic Docking Artifact with Zero Kinase Precedent**: Cabotegravir is a carbamoyl pyridone HIV-1 integrase strand transfer inhibitor (INSTI) bearing a negatively charged β-hydroxyketone/enolate triad (`c(=O)c([O-])c3C(=O)N12`) evolved to chelate two active-site $\text{Mg}^{2+}$ ions. Anionic chelators frequently produce inflated scores in kinase ATP/$\text{Mg}^{2+}$ pockets without true hinge-mediated ROCK2 inhibition.
2. **Overstated Unbound Exposure Ceiling**: `prior_reason` cites `~37–79 nM` unbound $C_{\max}$, but FDA Vocabria data show `>99.8%` plasma protein binding ($f_u < 0.002$), capping geometric mean unbound $C_{\max}$ at **$\le 39.5\text{ nM}$** (and potentially far lower if $f_u \le 0.001$).
3. **Disqualifying Clinical Safety & Access Profile for Chronic ROCK2 Aging Use**: Hepatotoxicity/hypersensitivity warnings, sub-nanomolar primary antiviral potency (`IC50 0.22 nM`) with HIV-1 INSTI resistance risk, negligible CNS penetration, and branded Rx-only status render cabotegravir non-viable as a chronic geroprotector.

---

## 2. Clinical Audit Checklist Verification

### A. PubMed & ChEMBL Novelty
- **Zero experimental ROCK2/kinase evidence**: `chembl_total_nM_records = 0`, `pubmed_novelty = []`, and web search confirms **no published biological or pharmacological link** between cabotegravir and ROCK2 (or kinome-wide ROCK2 inhibition).
- The only pre-fetched PK/safety PubMed record (`PMID 35738464`, *J Control Release*, 2022) describes hydrogel microarray patches for HIV PrEP delivery, not kinase biology.

### B. Oral Bioavailability, Metabolism & Delivery
- **Oral %F & Food Effect**: FDA Vocabria prescribing information states absolute oral bioavailability has **not been established** in humans (though ~76% is reported in PK literature). High-fat meals increase AUC and $C_{\max}$ by ~14% (clinically insignificant; `NCT02799264`). Median $T_{\max}$ is **3 hours**.
- **First-Pass / Clearance**: Metabolized primarily by **UGT1A1** (major) and **UGT1A9** (minor) glucuronidation. UGT1A1 polymorphisms do not require dose adjustment, but **strong UGT1A1/UGT1A9 inducers** markedly reduce plasma levels.
- **Formulation**: Oral tablets (Vocabria 30 mg QD) already achieve high systemic exposure without liposomal/phytosome reformulation, though poor aqueous solubility requires nanosuspension/cyclodextrin strategies for long-acting IM/patch depot delivery (`NCT06033547`, `NCT02076178`, `NCT02478463`, `NCT01648257`, `PMID 35738464`).

### C. Clinical PK / Unbound $C_{\max}$ vs. Target Realism
- **Total $C_{\max}$ (30 mg QD, multiple-dose)**: Geometric mean **$8.0\text{ mcg/mL}$** (5th–95th percentile: `5.3–11.9 mcg/mL`), equivalent to **$\sim 19.7\text{ µM}$** (`13.1–29.4 µM` using free-acid MW ~405.35 g/mol; sodium salt PubChem CID `46215800` MW `427.3` g/mol).
- **Unbound $C_{\max}$**: At `>99.8%` PPB ($f_u < 0.002$), free plasma $C_{\max}$ is **$\le 39.5\text{ nM}$** at geometric mean exposure (5th–95th percentile upper bound `26–59 nM`, lower if PPB exceeds `99.9%`).
- **Selectivity Gap**: Primary HIV-1 integrase inhibition occurs at **$IC_{50} \approx 0.22\text{ nM}$** (>100-fold below the free $C_{\max}$ ceiling). Any unvalidated ROCK2 binding would face extreme primary-target saturation and likely requires sub-40 nM enzymatic $IC_{50}$ to engage ROCK2 in vivo.
- **CNS/BBB Penetration**: Very low free brain exposure (`CSF:plasma` ratio `~0.003`), limiting central ROCK2 indications.

### D. Regimen & Safety Fit (`REJECTED_CLINICAL_SAFETY` for Chronic Geroprotection)
- **Hepatotoxicity (DILI) & Hypersensitivity**: FDA Vocabria warnings highlight **hepatotoxicity** (acute transaminase elevations/liver injury even without pre-existing liver disease, requiring liver chemistry monitoring and immediate discontinuation) and serious hypersensitivity reactions.
- **Primary Pharmacology / Public Health Risk**: Unsupervised or off-label chronic use in individuals with undiagnosed HIV-1 infection risks selecting **INSTI-resistant HIV-1**.
- **Cardiac Safety**: Clean on **hERG / QTc** (no clinically meaningful hERG inhibition or QTc prolongation in non-clinical or thorough QT studies).
- **Regimen Classification**: **REJECTED_CLINICAL_SAFETY** as a chronic daily or intermittent geroprotector.

### E. CAS, Commercial Vendors & OTC / Generic Status
- **CAS**: `1051375-13-3` (cabotegravir sodium; PubChem CID `46215800`).
- **Research Vendors**: Available as an analytical/research chemical from **Sigma-Aldrich (Merck)**, **Selleck Chemicals**, **TargetMol / Biomol**, **Clearsynth**, and **Simson Pharma**.
- **Clinical Access**: Marketed by ViiV Healthcare as **Vocabria** (oral), **Apretude** (IM PrEP), and **Cabenuva** (with rilpivirine). **Strictly prescription-only** (requires baseline HIV-negative testing); **not OTC** and **not available as a cheap retail generic**.

---

## 3. Recommendation
Halt additional GPU MD simulations on `rock2_CHEMBL3137330` and downgrade priority. Only if structural curiosity persists for an unrelated scaffold probe should a cheap enzymatic ROCK2 biochemical counter-screen ($IC_{50}$ + kinase selectivity panel using CAS `1051375-13-3`) be run before any further computational spend.