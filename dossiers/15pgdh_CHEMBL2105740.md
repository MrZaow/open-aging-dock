# Tier 1 Primary Audit: Sitaxentan Sodium (`CHEMBL2105740`) vs. 15-PGDH (`CHEMBL1293255`)

## Verdict & Regimen Classification
- **Verdict:** **REJECTED_CLINICAL_SAFETY**
- **Regimen & Safety Classification:** **`REJECTED_CLINICAL_SAFETY`** — **Not suitable for chronic daily or intermittent/pulse geroprotective repurposing.** Sitaxentan (Thelin) was **voluntarily withdrawn worldwide in December 2010** by Pfizer and had its EU marketing authorization suspended/revoked by the EMA CHMP due to unpredictable, severe, and fatal idiosyncratic **drug-induced liver injury (DILI)** / acute liver failure.

---

## 1. Computational Binding & Target Novelty
- **15-PGDH Docking & MD Profile (`CHEMBL1293255`):**
  - Consensus docking score: **-10.439 kcal/mol** (`conf1`: -10.498 kcal/mol; `conf2`: -10.381 kcal/mol), `max_tanimoto`: **0.191**, QED: **0.503**.
  - Binding pocket interactions: **15** total contacts (**6** polar) involving `ALA140_A, GLN148_A, GLY184_A, ILE190_A, LEU139_A, LEU191_A, MET213_A, NAD302_A, PHE185_A, SER138_A`.
  - MD simulation: `STABLE_BINDER` with mean ligand RMSD **1.855 Å** and mean interaction energy **-53.65 kcal/mol**.
- **PubMed & ChEMBL Novelty:**
  - ChEMBL contains **0** nM-potency bioactivity records for `CHEMBL2105740` against 15-PGDH (`CHEMBL1293255`).
  - Literature searches confirm **no published experimental evidence** linking sitaxentan to 15-PGDH / `HPGD` inhibition or modulation (co-occurrences are limited to broad chemical catalogs and computational target-panel databases).

---

## 2. Known Pharmacology & Off-Target Profile
- Sitaxentan (parent acid `CHEMBL282724`, TBC-11251) is a potent, selective **endothelin-A ($ET_A$) receptor antagonist** originally launched for pulmonary arterial hypertension (PAH):
  - $ET_A$ receptor: **$K_i \approx 0.43\text{ nM}$**, **$IC_{50} \approx 1.4\text{ nM}$**.
  - $ET_B$ receptor: **$IC_{50} \approx 9,800\text{ nM}$** (~7,000-fold selectivity over $ET_B$).
- Because systemic $ET_A$ blockade occurs at sub-nanomolar concentrations, any realistic clinical exposure would produce full $ET_A$ antagonism (vasodilation, fluid retention, teratogenicity/class effects) before achieving meaningful off-target 15-PGDH engagement.

---

## 3. Human Oral Bioavailability, PK & Dose Realism
- **Clinical Dose & Oral Absorption (*PMID: 17635499*):** At the therapeutic **100 mg** once-daily oral dose, oral bioavailability ($\%F$) is **70–100%** with $T_{max}$ of **0.5–4 h** and elimination $t_{1/2}$ of **7–10 h**. High-fat meals reduce $C_{max}$ by ~43% without altering total $AUC$.
- **Metabolism:** Extensively cleared hepatically via **CYP2C9** and **CYP3A4**, exhibiting nonlinear PK above 100 mg/day and clinically relevant CYP2C9 inhibition.
- **Plasma $C_{max}$ vs. Unbound Fraction:**
  - Total $C_{max}$ after 100 mg fasting is **7–13.9 µg/mL** (typically ~10–13 µg/mL, or **~14.7–29.1 µM** total at MW 476.9 g/mol).
  - Plasma protein binding is extreme (**>99% to >99.5%**, mainly albumin), restricting unbound plasma $C_{max,u}$ to approximately **<70–290 nM**.
  - While unbound exposure could theoretically approach a low-nM virtual hit range, it is severely confounded by >99% albumin binding, CYP2C9 drug-interaction liabilities, and sub-nanomolar $ET_A$ on-target potency ($K_i \approx 0.43\text{ nM}$).

---

## 4. Clinical Safety & Hepatotoxicity (Fatal DILI)
- **Global Regulatory Withdrawal (Dec 2010):** Withdrawn worldwide and all active trials halted (e.g., `NCT00995566` safety registry `TERMINATED`; completed studies include `NCT00981968`, `NCT00303498`, `NCT01445873`, `NCT00744211`) after clinical-trial and post-marketing fatalities from **idiosyncratic acute liver failure**.
- **Published Clinical & Mechanistic Toxicology:**
  - *PMID: 19483056* (*Eur Respir J*, 2009): Severe sitaxentan-associated hepatitis.
  - *PMID: 19720805* (*Eur Respir J*, 2009): Severe, delayed-onset acute liver failure and marked hyperbilirubinemia.
  - *PMID: 23721565* (*Chem Res Toxicol*, 2013): Demonstrates human CYP-mediated bioactivation in liver microsomes and hepatocytes, where the **benzodioxole** moiety is oxidized to reactive *ortho*-quinone intermediates forming glutathione conjugates—providing a direct structural liability for idiosyncratic DILI.

---

## 5. Lab & Commercial Availability
- **PubChem CID:** `11477084` | **CAS:** `210421-74-2` (sodium salt) | **MW:** `476.9` g/mol.
- **Access:** **Not available OTC or as a clinical generic** due to worldwide withdrawal. Available solely as a research chemical/probe from specialty vendors (e.g., MedChemExpress, Ambeed) for non-clinical *in vitro* validation if desired, though the benzodioxole DILI liability argues against pursuing this scaffold clinically.