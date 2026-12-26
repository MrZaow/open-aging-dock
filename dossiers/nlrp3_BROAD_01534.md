# Primary Scientific Audit: Drospirenone (`BROAD_01534`) vs NLRP3 (`CHEMBL1741208`)

**Regimen & Safety Classification:** `REJECTED_CLINICAL_SAFETY`

---

## 1. Candidate & Target Identity
- **Compound:** Drospirenone (`BROAD_01534`, `CHEMBL1509`, PubChem CID `68873`, CAS `67392-87-4`)
- **Structure & Physicochemical Properties:** `C[C@]12CCC(=O)C=C1[C@@H]1C[C@@H]1[C@H]1[C@@H]3[C@@H]4C[C@@H]4[C@@]4(CCC(=O)O4)[C@@]3(C)CC[C@@H]12` | MW `366.5 g/mol` | `XLogP` `3.5` | Rotatable bonds `0` | `QED` `0.6003` | Max Phase `4.0` (Launched)
- **Target:** NACHT, LRR and PYD domains-containing protein 3 / NLRP3 (`CHEMBL1741208`, UniProt `Q96P20`)
- **In Silico Docking Summary:** Consensus affinity **`-9.432 kcal/mol`** (`conf1`: `-9.79 kcal/mol`, `conf2`: `-9.075 kcal/mol`), `11` total contacts (`1` polar), interacting pocket residues: `ALA227_A, ALA228_A, ARG578_A, ASP662_A, GLN624_A, GLU629_A, ILE411_A, LEU628_A, MET661_A, PHE410_A`. Structural novelty is high (`max_tanimoto = 0.1228` vs known NLRP3 ligands); MD simulation has not yet been run (`md_verdict: null`).

---

## 2. PubMed Novelty & Pharmacology
- **NLRP3 Target Novelty:** Direct PubMed queries (`drospirenone AND (NLRP3 OR inflammasome)`) return **0 hits** (confirmed in both pre-fetched `pubmed_novelty: []` and live E-utilities search). While drospirenone is used clinically in hormone-driven inflammatory disorders such as endometriosis (`NCT04256200`) and acne, and mineralocorticoid receptor (MR) antagonism has broader indirect crosstalk with inflammasome priming in metabolic models, **no published experimental `IC50` or `Ki` demonstrates direct drospirenone binding or inhibition of NLRP3 (`Q96P20`)**.
- **Verified Primary ChEMBL Pharmacology (`CHEMBL1509`):**
  - **Progesterone receptor agonist** (`CHEMBL208`)
  - **Mineralocorticoid receptor (MR) antagonist** (`CHEMBL1994`, `CHEMBL3507` relative potency `685.0`)
  - **Antiandrogenic activity** (`CHEMBL3072` Androgen receptor competition factor `66.0`)

---

## 3. Human Oral Bioavailability, PK & Affinity Realism
- **Oral Absorption (`%F`) & Metabolism:** Drospirenone exhibits strong oral absorption (**~76–85% absolute bioavailability** in 3 mg formulations, dose-proportional across `1–10 mg`), eliminating any need for liposomal or phytosomal delivery. It undergoes extensive hepatic and extrahepatic metabolism primarily via non-CYP pathways (D-ring reduction, lactone ring opening to the inactive acid, and sulfation to 4,5-dihydrodrospirenone 3-sulfate; minor CYP3A4 hydroxylation), with a long terminal half-life of **~30 hours** (range `25–33 h`).
- **Human Clinical $C_{\max}$ vs Predicted Affinity:**
  - At the **4 mg/day** progestin-only clinical dose (`PMID:43152802`, Slynd FDA label), single-dose total $C_{\max} \approx 27\text{ ng/mL}$ (**~73.7 nM**), rising to steady-state total $C_{\max} \approx 41\text{ ng/mL}$ (**~111.9 nM**) after ~10 days.
  - Serum protein binding is **95–97%** (predominantly albumin; zero binding to SHBG or CBG), yielding an unbound fraction $f_u \approx 0.03\text{–}0.05$.
  - **Unbound steady-state $C_{\max,u}$:** **~3.4–5.6 nM** (`0.0034–0.0056 uM`).
  - **PK Realism Gap:** Even treating `-9.432 kcal/mol` as an optimistic rigid-docking thermodynamic $K_d \approx 120\text{ nM}$ (and acknowledging typical unoptimized cellular NLRP3 `IC50` values in the `1–10 uM` range), realistic clinical unbound $C_{\max,u}$ (**3.4–5.6 nM**) sits **~20–35× below** the theoretical $K_d$ and **~200–2,000× below** typical micromolar cellular activity. Dose escalation to achieve micromolar unbound exposure is clinically impossible due to severe hormonal and electrolyte toxicity.

---

## 4. Clinical Safety & Repurposing Verdict
Drospirenone is **`REJECTED_CLINICAL_SAFETY`** for chronic or pulsed geroprotective NLRP3 repurposing:
1. **Boxed Warning & Vascular/Thrombotic Risk:** Combined drospirenone contraceptives carry an FDA **Black-Box Warning** for serious cardiovascular events (contraindicated in smokers >35 years) and carry an elevated signal for **venous thromboembolism (VTE / DVT / PE)** relative to older progestins (`PMID:42965049`, `NCT00413062`).
2. **Hyperkalemia (MR Antagonism):** Its spironolactone-derived antimineralocorticoid activity causes potassium retention (`CHEMBL1994`), creating significant hyperkalemia risk; it is contraindicated in renal, hepatic, or adrenal insufficiency and interacts dangerously with ACE inhibitors, ARBs, NSAIDs, and potassium-sparing diuretics—all highly prevalent in aging populations.
3. **Profound Endocrine Off-Target Liability:** Potent progestogenic (`CHEMBL208`) and antiandrogenic (`CHEMBL3072`) activity at nanomolar clinical exposure causes unacceptable systemic endocrine disruption (gonadal suppression, menstrual/reproductive alterations, antiandrogenic effects in males/older adults) incompatible with broad aging prophylaxis.

---

## 5. Lab & Commercial Access
- **CAS:** `67392-87-4` | **Status:** Prescription-only (`Rx`) pharmaceutical (not OTC; generic combined oral contraceptive tablets and 4 mg drospirenone-only tablets exist clinically, while research-grade powder is available from standard chemical suppliers such as Sigma-Aldrich and Cayman Chemical).
- **Recommendation:** **Do not advance** to wet-lab NLRP3 validation or MD simulation (`REJECTED_CLINICAL_SAFETY`).