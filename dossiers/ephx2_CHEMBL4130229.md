# Tier 1 Primary Audit: Vodobatinib (`CHEMBL4130229`) vs. Soluble Epoxide Hydrolase (`EPHX2` / `CHEMBL2409`)

**Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Fit:** `REJECTED_CLINICAL_SAFETY` (unsuitable for either chronic daily or intermittent pulse geroprotective use)

---

## 1. Compound & Target Identification
- **Candidate:** Vodobatinib (`K0706`, `SCO-088`, `CHEMBL4130229`, PubChem `CID:89884852`, CAS `1388803-90-4`)
- **Physicochemical Profile:** MW `453.9 g/mol`, XLogP `6`, 4 rotatable bonds, QED `0.3319`; third-generation ATP-competitive BCR::ABL1 / c-Abl tyrosine kinase inhibitor (TKI).
- **Target:** Soluble epoxide hydrolase (sEH / `EPHX2`, `CHEMBL2409`, UniProt `P34913`).
- **Docking Summary:** Consensus score `-11.375 kcal/mol` (Conf1 `-11.721 kcal/mol`, Conf2 `-11.029 kcal/mol`), `14` contacts (`3` polar) involving `ASP335_A`, `ASP496_A`, `GLN384_A`, `LEU417_A`, `LEU499_A`, `MET339_A`, `MET419_A`, `PHE267_A`, `PHE381_A`, and `PHE497_A`, with high scaffold novelty (`max_tanimoto = 0.1905`). Molecular dynamics metrics are unassessed (`null`).

---

## 2. Literature Novelty & Known Pharmacology
- **Target Novelty:** PubMed queries return **zero publications** connecting vodobatinib or CAS `1388803-90-4` to `EPHX2` / sEH (`pubmed_novelty = []`), and ChEMBL contains **zero bioactivity entries** for `CHEMBL4130229` on `CHEMBL2409`. The predicted sEH interaction is entirely unvalidated in vitro.
- **Primary On-Target Potency:** In ChEMBL (`5` nM-scale records), vodobatinib potently inhibits **Bcr/Abl fusion protein** (`CHEMBL2096618`, `IC50 = 0.9 nM`, `pChEMBL = 9.05`) and **BCR/ABL1** (`CHEMBL4523652`, `IC50 = 165.0 nM` and `1967.0 nM`; `CHEMBL612545`, `IC50 = 154.0–167.0 nM`). Consequently, any systemic exposure capable of engaging a putative sEH off-target will cause near-complete c-Abl/BCR-ABL1 kinase inhibition first.

---

## 3. Human Oral Bioavailability, PK & Unbound Exposure vs. Affinity
- **Solubility & Absorption:** Vodobatinib exhibits poor aqueous solubility (`2.5 µM` in phosphate buffer; `PMID:42320588`) and limited oral bioavailability in its crystalline form (`PMID:41802502`), necessitating high clinical oral doses (`174–384 mg` once daily).
- **Metabolism & Protein Binding:** Primarily cleared by **CYP3A4 (`~70%`)** with minor CYP2C19/CYP2D6 involvement (`PMID:42320588`). Plasma protein binding is **extensive (`>99.8%`, unbound fraction `fu < 0.002`)** across species (`PMID:42320588`).
- **Exposure vs. Target Engagement:** Across clinical dose-escalation studies (`48`, `192`, and `384 mg/day` QD in healthy volunteers), mean CSF `Cmax` values—a surrogate for unbound CNS exposure—reached `1.8 nM`, `11.6 nM`, and `12.2 nM`, respectively, exceeding the `0.9 nM` c-Abl `IC50` by 6–13× (`PMID:36717298`). Broad clinical total plasma `Cmax` spans `~500–15,000 ng/mL` (`~1.1–33 µM`), which after accounting for `>99.8%` protein binding corresponds to low-nanomolar free plasma `Cmax` (`~2–66 nM`). Although these free concentrations overlap theoretical sub-10 nM docking estimates, sEH `IC50`/`Ki` is unknown and c-Abl inhibition dominates at `0.9 nM`.

---

## 4. Clinical Safety, Toxicity & Commercial Status
Vodobatinib fails Tier 1 clinical safety criteria for aging/geroprotective repurposing targeting sEH:
1. **Severe Oncology Toxicities (`NCT02629692`, `PMID:39929221`):** In a Phase 1/2 CML/ALL trial (`N = 78`, daily oral `12–240 mg`), dose-limiting toxicities at `240 mg` included **Grade 3 dyspnea** and **Grade 2 fluid overload**, setting the MTD at `204 mg/day` and RP2D at `174 mg/day`. Overall, **94% (73/78)** experienced TEAEs and **60% (47/78) developed Grade ≥3 TEAEs**, notably **thrombocytopenia (18%)**, **neutropenia (13%)**, **anemia (12%)**, and **increased lipase (10%)**. Seven patients (`9%`) died on study, including **1 treatment-related death**. `NCT02629692` is `TERMINATED`.
2. **Adverse Biomarker & Tolerability Signals in Aging Cohorts (`PMID:41634026`):** In the randomized, placebo-controlled Phase 2 *PROSEEK* trial (`N = 513` early Parkinson's disease patients, `192 mg` or `384 mg` QD), vodobatinib caused dose-dependent AE withdrawals (**`31.8%`** at `384 mg`, **`15.2%`** at `192 mg` vs. `7.8%` placebo), GI toxicity (`34.0%` vs. `24.0%`; diarrhea `11.0%`, nausea `10.5%`), worse clinical scores than placebo, and a **statistically significant increase in serum neurofilament light chain (NfL)** in both active arms—indicating potential neuroaxonal injury/toxicity alongside clinical inefficacy. (A small 3-month DLB study, `N = 29`, `PMID:40939527`, showed short-term tolerability without clinical efficacy.)
3. **CAS & Availability:** CAS `1388803-90-4` is an **unapproved investigational drug** (`NCT07517315` expanded access `TEMPORARILY_NOT_AVAILABLE`); it is **not OTC** and is available strictly as a laboratory research chemical.

**Conclusion:** Given Grade ≥3 myelosuppression, pancreatitis-linked lipase elevation, cardiopulmonary DLTs, a treatment-related death in CML, and elevated serum NfL in an older PD cohort—coupled with potent `0.9 nM` c-Abl inhibition and zero experimental validation on `EPHX2` (`P34913`)—vodobatinib is rejected on clinical safety grounds (`REJECTED_CLINICAL_SAFETY`).