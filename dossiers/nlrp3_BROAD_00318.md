# Primary Scientific Audit: AMG-517 (`BROAD_00318`) vs. NLRP3 (`CHEMBL1741208`)

## 1. Executive Summary & Regimen Classification
- **Audit Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit Classification:** `REJECTED_CLINICAL_SAFETY` *(unfit for both `CHRONIC_DAILY_CANDIDATE` and `INTERMITTENT_PULSE_ONLY`)*
- **Core Rationale:** Although AMG-517 shows favorable *in silico* docking (`-9.648 kcal/mol`) and MD stability (`STABLE_BINDER`, RMSD `1.12 Å`) against NLRP3 (`CHEMBL1741208` / UniProt `Q96P20`) with a novel structural scaffold (`max_tanimoto = 0.2045`), AMG-517 (`CHEMBL229430`) is a **discontinued Phase 1 TRPV1 antagonist** (`IC50 ~ 0.5–0.8 nM`) that caused **severe, prolonged hyperthermia (`> 40.0 °C` / `104 °F`)** in human subjects (`PMID:18337008`). Combined with an exceptionally long human elimination half-life (`t1/2 = 13–23 days`), high plasma protein binding (`~97%`, `fu ~ 0.03`), and solubility-limited oral absorption (`XLogP = 4.6`), systemic human repurposing—even on an intermittent pulse schedule—poses an unacceptable, poorly reversible thermoregulatory hazard.

---

## 2. Compound Identity, Physicochemical Profile & Commercial Status
| Parameter | Verified Value | Source / Verification |
| :--- | :--- | :--- |
| **Name / Mol ID** | AMG-517 (`BROAD_00318`) | Task JSON |
| **CAS Number** | `659730-32-2` | PubChem / Pre-fetched Evidence |
| **PubChem CID** | `16007367` | Pre-fetched Evidence |
| **ChEMBL ID** | `CHEMBL229430` | ChEMBL / Literature Search |
| **Molecular Weight** | `430.4 g/mol` | PubChem (`CID 16007367`) |
| **XLogP / Rotatable Bonds** | `4.6` / `4` | PubChem (`CID 16007367`) |
| **QED** | `0.4612` | Task JSON |
| **Canonical SMILES** | `CC(=O)NC1=NC2=C(C=CC=C2S1)OC3=NC=NC(=C3)C4=CC=C(C=C4)C(F)(F)F` | PubChem (`CID 16007367`) |
| **Clinical / OTC Status** | Discontinued Phase 1 investigational drug; **not approved / not OTC** (sold strictly as a research tool compound) | Literature Search |

---

## 3. Target Novelty & In Silico Binding Assessment (NLRP3)
- **Target:** NACHT, LRR and PYD domains-containing protein 3 (`NLRP3`, `CHEMBL1741208`, UniProt `Q96P20`).
- **Computational Profile:** Consensus docking score `-9.648 kcal/mol` (`conf1: -9.699 kcal/mol`, `conf2: -9.596 kcal/mol`); `10` total contacts (`5` polar) engaging `ALA227_A, ALA228_A, ARG578_A, ASP662_A, ILE411_A, LEU628_A, PHE410_A, THR439_A, TYR443_A, TYR632_A`. MD simulation confirms `STABLE_BINDER` behavior (mean RMSD `1.12 Å`, interaction energy `-29.8 kcal/mol`).
- **PubMed & Clinical Trial Novelty:** Pre-fetched queries returned `0` direct PubMed NLRP3 co-citations (`pubmed_novelty: []`) and `0` active/registered clinical trials (`clinical_trials_count: 0`). Literature shows AMG-517 has only been used experimentally as a **TRPV1 probe** to study upstream calcium-mediated crosstalk with neuroinflammation/NLRP3 signaling; **direct biochemical binding or inhibition of NLRP3 (`Q96P20`) by AMG-517 is unvalidated**.
- **Known Primary Pharmacology:** Potent, selective competitive antagonist of **TRPV1** with `IC50 ~ 0.5–0.8 nM` (`PMID:17652633`, `PMID:18337008`).

---

## 4. Pharmacokinetics, Oral Bioavailability & Exposure vs. Affinity
- **Oral Bioavailability (`%F`) & Absorption:** Preclinical oral bioavailability is high in solution/formulated vehicles (`~85%` in rats, `~78%` in dogs; `3 mg/kg` PO yielded `Cmax ~ 210 ng/mL` at `Tmax ~ 1.0 h` in rats and `180 ng/mL` at `Tmax ~ 1.5 h` in dogs; `Vd ~ 3.1 L/kg` in rats, `4.2 L/kg` in dogs). However, poor aqueous solubility (`XLogP = 4.6`) limits dissolution, requiring amorphous solid dispersions (ASD) or co-crystals in development.
- **Human Phase 1 PK:** In single-ascending dose studies (`2 mg`, `8 mg`, `15 mg`), absorption was rapid (`Tmax = 1–2 h`) with dose-proportional `Cmax` from `2 mg` to `8 mg` followed by plateauing/tapering between `8 mg` and `15 mg`.
- **Distribution & Elimination:** Human plasma protein binding is high (`~97%` bound; `fu ~ 0.03`, vs. `~95%` in rats). Crucially, AMG-517 exhibits an **ultra-long human elimination half-life (`t1/2 = 13–23 days`)**.
- **Unbound Exposure vs. Target Affinity:** Because TRPV1 inhibition occurs at sub-nanomolar concentrations (`IC50 ~ 0.5–0.8 nM`), any systemic exposure sufficient to explore unverified micromolar/sub-micromolar NLRP3 engagement will completely saturate TRPV1 and provoke sustained on-target toxicity.

---

## 5. Clinical Safety & Discontinuation Liability
1. **Severe, Prolonged Hyperthermia (`PMID:18337008`):** In human Phase 1 trials (notably in acute post-surgical molar extraction pain), AMG-517 caused marked, unpredictable, and long-lasting hyperthermia with core body temperatures **exceeding `40.0 °C` (`104 °F`)** for days. Mechanistically (`PMID:17652633`, `PMID:18337008`), TRPV1 blockade drives peripheral vasoconstriction and increased metabolic thermogenesis.
2. **Non-Reversible Exposure Window:** The `13–23 day` human half-life means acute hyperthermic reactions cannot be rapidly cleared by drug cessation, making even **intermittent pulse dosing** clinically unsafe.
3. **Secondary Pharmacology & Formulation:** Pyrimidine-derived analogs underwent hERG liability screening to avoid QT prolongation, and poor solubility necessitated specialized ASD/co-crystal formulations; however, the **on-target TRPV1 hyperthermia** directly forced clinical discontinuation of AMG-517.

## 6. Final Audit Conclusion
**REJECTED_CLINICAL_SAFETY.** Despite strong *in silico* docking (`-9.648 kcal/mol`) and MD stability (`1.12 Å`) to NLRP3 (`CHEMBL1741208` / `Q96P20`), AMG-517 (`CHEMBL229430`, CAS `659730-32-2`) is a discontinued Phase 1 TRPV1 antagonist (`IC50 ~ 0.5–0.8 nM`) that induces life-threatening `> 40.0 °C` hyperthermia in humans (`PMID:18337008`) compounded by a `13–23 day` human half-life. It is unsuitable for chronic or intermittent human aging repurposing.