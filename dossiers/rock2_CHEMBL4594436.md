## Tier 1 Primary Audit: ALOFANIB (`CHEMBL4594436`) vs. ROCK2 (`CHEMBL2973`)

### Regimen Fit Classification
**`REJECTED_CLINICAL_SAFETY`** — Unsuitable for chronic or intermittent longevity/geroprotective repurposing due to negligible oral bioavailability (`<1%`, requiring daily IV oncology infusions), potent off-target anti-angiogenic FGFR2 inhibition (`IC50 = 7–9 nM`), 28.6% Grade ≥3 treatment-related adverse events in Phase 1b (`PMID:36907947`), non-approved experimental status, and lack of validated ROCK2 activity.

---

### 1. Target Hypothesis & PubMed Novelty
- **Target:** Rho-associated protein kinase 2 (`ROCK2`, `CHEMBL2973`, UniProt `O75116`).
- **Docking & Structural Profile:** Consensus binding energy `-9.903 kcal/mol` (Conf1 `-9.684 kcal/mol`, Conf2 `-10.123 kcal/mol`), `9` pocket contacts (`ALA119_A, ARG100_A, GLU170_A, ILE98_A, LEU221_A, MET172_A, PHE384_A, TYR171_A, VAL106_A`, `4` polar), `QED = 0.4657`, and low structural similarity to known ROCK2 ligands (`max_tanimoto = 0.1828`). Molecular dynamics validation has not been performed (`md_verdict: null`).
- **Novelty Check:** Zero PubMed or EuropePMC publications link alofanib (`RPT835`) to `ROCK2` (`O75116`) or aging/senescence (`0` novelty hits; all 6 indexed articles—`PMID:36907947`, `PMID:27919550`, `PMID:27812884`, `PMID:27136102`, `PMID:26732115`, `PMID:26597690`—evaluate FGFR2-driven oncology and angiogenesis).

---

### 2. ChEMBL Pharmacology & Off-Target Liabilities
- **Known Mechanism (Primary Oncology Target):** Alofanib is a first-in-class selective allosteric extracellular inhibitor of **FGFR2** (`PMID:26732115`, `PMID:27136102`). It suppresses FGF2-induced FRS2α phosphorylation with `IC50 = 7–9 nM`, inhibits KATO III gastric cancer proliferation (`GI50 = 10 nM`, `PMID:26732115`), and potently blocks human/mouse endothelial cell proliferation and migration (`GI50 = 11–58 nM`, `PMID:27136102`, `PMID:26597690`).
- **ChEMBL Bioactivity (`CHEMBL4594436`):** `0` nM-potency target records (`max_phase = 2.0`, `oral = false`, `parenteral = false`). Among 36 ChEMBL records:
  - **Cell Viability (`10 uM`, Incucyte):** Antiproliferative/cytostatic activity across HEK-293T (`CHEMBL4725212` / `CHEMBL3706568`, growth rate `-0.38`), U2OS (`CHEMBL4725214` / `CHEMBL615023`, growth rate `-0.35`), and human fibroblasts (`CHEMBL4725213` / `CHEMBL5314315`, growth rate `0.25–0.99`).
  - **Thermal Shift Off-Target Panel:** Negligible binding (`Delta TM` between `-2.82 °C` and `+0.85 °C`) across 10 tested targets (`CHEMBL2828` CK1δ, `CHEMBL301` CDK2, `CHEMBL262` GSK3β, `CHEMBL4040` MAPK1, `CHEMBL4722` Aurora A, `CHEMBL1862` ABL1, `CHEMBL2742` FGFR3, `CHEMBL3132741` BRPF1, `CHEMBL3108638` TRIM24, `CHEMBL1163125` BRD4).
  - **ROCK2 Gap:** No biochemical `IC50` or `Ki` data exist for `ROCK2` (`CHEMBL2973`). Even if nanomolar ROCK2 engagement were confirmed, `7–58 nM` anti-angiogenic FGFR2 inhibition would dominate systemic pharmacology and impair vascular/tissue homeostasis in aging tissues.

---

### 3. Pharmacokinetics, Oral Bioavailability & Exposure vs. Affinity
- **Physicochemical Properties (PubChem `CID 86280646`):** MW `413.4` g/mol, `XLogP = 3.3`, `5` rotatable bonds, containing a carboxylic acid, sulfonamide, and aromatic nitro group.
- **Oral Bioavailability (`%F`):** Preclinical rodent PK studies demonstrated poor systemic absorption and rapid disappearance after oral dosing, with **oral bioavailability `<1%`**, small distribution volume (`Vd ≈ 0.26–0.5 L/kg`), and short terminal half-life (`t1/2 ≈ 0.4–0.9 h`). Consequently, clinical development shifted exclusively to **intravenous (IV) administration** (`PMID:36907947`, `NCT04071184`).
- **Clinical Dose & Unbound `Cmax`:** In Phase 1b (`PMID:36907947`), IV doses of `50–350 mg/m²` (5 days on / 2 days off; RP2D `350 mg/m²`) yielded dose-proportional increases in geometric mean `Cmax` and `AUC0-t`. Exact numerical human unbound `Cmax` values (`nM`/`uM`) and plasma protein binding percentages are not disclosed in the published abstract (`PMID:36907947`), precluding direct unbound `Cmax/Kd` ratio calculation; however, `<1%` oral `%F` eliminates feasibility for an oral geroprotective regimen.

---

### 4. Clinical Safety, Regulatory & Commercial Availability
- **Phase 1b Safety (`NCT04071184`, `PMID:36907947`):** In 21 heavily pretreated advanced gastric cancer patients receiving IV alofanib (`50–350 mg/m²`), no DLTs occurred and MTD was not reached, but **71.4% (15/21)** experienced treatment-related adverse events (TRAEs) and **28.6% (6/21)** had **Grade ≥3 TRAEs**. Documented toxicities include immediate post-infusion reactions, diarrhea, **thrombocytopenia**, arthralgia, and headache.
- **Structural & Mechanistic Alerts:** Contains an aromatic nitro substituent (`[N+](=O)[O-]`, nitro-reduction/idiosyncratic toxicity risk) and exhibits potent endothelial/angiogenic suppression (`GI50 = 11–58 nM`, `PMID:27136102`). No FDA black-box warning exists only because the drug has never been approved.
- **CAS & Commercial Availability:** Verified CAS `1612888-66-0` (PubChem `CID 86280646`). **Not FDA/EMA-approved and not available OTC**; restricted to research-grade chemical supply and experimental oncology trials (`NCT04071184`, status `UNKNOWN`).