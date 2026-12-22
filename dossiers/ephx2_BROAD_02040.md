# Primary Scientific Audit: GSK3179106 (`BROAD_02040`) vs. Soluble Epoxide Hydrolase (sEH / `EPHX2`)

## 1. Candidate Summary & Identifiers
- **Compound**: GSK3179106 (`BROAD_02040`, `CHEMBL3355009`, PubChem `CID 78427026`)
- **CAS Numbers**: `1627856-64-7` (primary), `1884420-19-2`
- **Target**: Soluble epoxide hydrolase (`EPHX2`, `CHEMBL2409`, `UniProt:P34913`)
- **Physicochemical Profile**: MW 467.4 Da, XLogP 3.4, 7 rotatable bonds, QED 0.4957
- **Commercial / Regulatory Status**: Investigational Phase 1 clinical candidate (discontinued/inactive after Phase 1 for irritable bowel syndrome); **not** FDA/EMA-approved and **not** available OTC. Sold strictly as a research tool compound (e.g., Cayman Chemical, MedChemExpress, SelleckChem).

---

## 2. Target Novelty & Docking Assessment
- **Docking & Structural Novelty**: Strong consensus binding (`-11.277 kcal/mol`; `conf1`: `-11.187 kcal/mol`, `conf2`: `-11.367 kcal/mol`) with 14 total contacts (6 polar), engaging key `EPHX2` (`UniProt:P34913`) active-site residues including catalytic `ASP335_A` and `ASP496_A`, alongside `GLN384_A`, `PHE267_A`, `PHE381_A`, `PHE497_A`, `LEU408_A`, `LEU499_A`, `MET339_A`, and `MET419_A`. Structural similarity to known `CHEMBL2409` ligands is very low (`max_tanimoto = 0.1771`), indicating high scaffold novelty.
- **Literature Novelty**: Zero PubMed records link GSK3179106 to `EPHX2` or soluble epoxide hydrolase. Its known pharmacology is exclusively kinase inhibition.
- **MD & Biochemical Gap**: No molecular dynamics (`md_verdict = null`) and no experimental `EPHX2` `IC50`/`Ki` data exist.

---

## 3. ChEMBL Pharmacology & Off-Target Profile (`CHEMBL3355009`)
GSK3179106 was rationally designed by GlaxoSmithKline as a **gut-restricted, selective RET receptor tyrosine kinase inhibitor** (`PMID:30034590`):
- **Primary Target (`RET`)**: Biochemical `IC50 = 0.3–0.4 nM` (`PMID:30034590`; PubChem `AID 1384880`), cellular RET phosphorylation `IC50 = 11.1 nM` (human TT cells, `AID 1384884`), and rat colon lysate `Kd = 12.6–20 nM` (`AID 1384885`).
- **Known Off-Targets**:
  - **DDR1**: `Kd = 25.1–40 nM` (`AID 1384886`)
  - **DDR2**: `Kd = 50.1–90 nM` (`AID 1384887`)
  - **VEGFR2 / KDR**: `IC50 = 109 nM` (`AID 1384881`)
  - **p38 MAPK**: Direct binding and inhibition of LPS-induced p38 MAPK phosphorylation (`PMID:39468539`).

---

## 4. Human Oral Bioavailability (%F), PK & Exposure vs. Affinity
- **Intentional Gut-Restriction (Major PK Bottleneck)**: GSK3179106 was engineered for minimal systemic absorption to localize activity in the enteric nervous system (`PMID:30034590`, `PMID:30277655`).
- **Preclinical Rat PK** (`10 mg/kg PO BID` × 3.5 days): Colon tissue `Cmax = 7.18 uM` and colon contents `Cmax = 615.08 uM`, whereas **plasma `Cmax` was only `0.0856 uM` (`85.6 nM`, ~`40 ng/mL`)** (`AID 1384891`, `AID 1384895`, `AID 1384896`).
- **Human Phase 1 PK** (`NCT02727283` SAD 10–800 mg; `NCT02798991` MAD 5–100 mg QD and 100–200 mg BID × 14 days; `PMID:30277655`): Fasted oral bioavailability (`%F`) was **low and less than dose-proportional**, with a significant positive food effect at 100 mg QD. Systemic exposure saturated above 100 mg BID (no significant difference between 100 mg BID and 200 mg BID). Exact human `%F` and numerical plasma `Cmax` values are omitted from the published abstract (`PMID:30277655`) and ClinicalTrials.gov (`hasResults: False`).
- **Target Engagement Implications**: Given XLogP 3.4 (likely high plasma protein binding) and saturable low oral absorption, unbound human plasma `Cmax` is expected to be in the sub-nanomolar to low-nanomolar range—insufficient for systemic `EPHX2` (`UniProt:P34913`) engagement unless `EPHX2` `Ki`/`IC50` is `<1 nM`, while already exceeding the `0.3–0.4 nM` `IC50` for RET.

---

## 5. Clinical Safety & Regimen Classification
- **Clinical Tolerability**: In healthy volunteers (`n = 16` SAD up to 800 mg; `n = 46` 14-day MAD up to 200 mg BID = 400 mg/day), GSK3179106 was well tolerated with no reported safety concerns (`PMID:30277655`), largely attributable to low systemic exposure. No chronic (>14-day) human safety, hERG, or DILI datasets are publicly available (Ames mutagenicity was optimized out in SAR, `PMID:30034590`, `AID 1384883`).
- **Mechanistic Neurotrophic Liability**: Systemic RET inhibition blocks GDNF-mediated survival signaling in enteric neurons under metabolic stress (`PMID:34273501`) and retinal ganglion cells under hypoxia/reoxygenation (`PMID:39284507`), and `109 nM` KDR/VEGFR2 + `25–90 nM` DDR1/2 activity introduces vascular/kinase liabilities if systemic levels were forced higher.
- **Regimen Classification**: `INTERMITTENT_PULSE_ONLY` — Chronic daily systemic dosing is unsuitable due to sub-nanomolar RET (`IC50 = 0.3 nM`), low-nanomolar DDR1/2/VEGFR2/p38 off-targets, lack of >14-day safety data, and gut-restricted PK that prevents reliable systemic exposure.

---

## 6. Audit Verdict & Required Data
**Verdict: `UNCERTAIN_NEEDS_DATA`**
1. Biochemical `EPHX2` (`CHEMBL2409`) `IC50`/`Ki` assay to confirm whether predicted `-11.277 kcal/mol` affinity translates into sub-nanomolar sEH potency ahead of RET (`0.3 nM`).
2. MD simulation to verify stable engagement of `ASP335_A`/`ASP496_A`.
3. Disclosure of exact human `%F` and unbound plasma `Cmax` from `NCT02727283`/`NCT02798991` to determine if systemic `EPHX2` engagement is achievable outside the GI lumen.