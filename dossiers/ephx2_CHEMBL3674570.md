# Tier 1 Scientific Audit: Edicotinib (`CHEMBL3674570`) vs. Soluble Epoxide Hydrolase (`EPHX2` / `CHEMBL2409`)

## 1. Executive Summary & Regimen Classification
- **Audit Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit:** **`INTERMITTENT_PULSE_ONLY`** *(conditional on wet-lab EPHX2 enzymatic validation; chronic daily geroprotective dosing is precluded by potent on-target CSF-1R/KIT-mediated macrophage/Kupffer-cell depletion and hepatic/muscle enzyme elevations).*
- **Compound Identity & Availability:** **Edicotinib** (**JNJ-40346527**, **PRV-6527**; `CHEMBL3674570`; PubChem CID `25230468`; CAS `1142363-52-7`; MW `461.6 g/mol`, `XLogP 4.3`, `4` rotatable bonds, `QED 0.5833`). Investigational Phase 2 small molecule (not FDA/EMA-approved, not OTC; available only as research chemical / clinical investigational supply).

---

## 2. Target Novelty & Structural Docking Assessment
- **Aging Target Novelty:** **High / Unverified.** Zero PubMed or EuropePMC records link edicotinib to `EPHX2` / soluble epoxide hydrolase (sEH, UniProt `P34913`), and structural similarity to known `CHEMBL2409` ligands is very low (`max_tanimoto = 0.1667`). While both sEH inhibition and CSF-1R inhibition are independently studied in inflammaging and Alzheimer's neuroinflammation (`PMID:31504240`), direct sEH inhibition by edicotinib has never been experimentally reported.
- **Binding Pocket Plausibility:** Docking yields a strong consensus score (`-11.226 kcal/mol`; `conf1 = -11.251`, `conf2 = -11.200 kcal/mol`) with `15` total contacts (`4` polar). Crucially, contacts include **`ASP335_A`** (the catalytic nucleophile of the human sEH C-terminal hydrolase domain, UniProt `P34913`) and **`GLN384_A`** (active-site tunnel loop residue), alongside hydrophobic tunnel residues `PHE267_A`, `PRO268_A`, `MET339_A`, `THR360_A`, `PHE387_A`, `LEU408_A`, `MET419_A`, and `LEU499_A`. Edicotinib's central amide linker flanked by bulky cyclic lipophilic moieties (`4,4-dimethylcyclohexenyl` and `2,2,6,6-tetramethyltetrahydropyran`) could sterically fit the L-shaped sEH pocket, though canonical oxyanion/epoxide-polarizing partners (`Tyr383`, `Tyr466`, `His524`) are absent from the reported contact list.

---

## 3. ChEMBL Pharmacology & Off-Target Liability
Edicotinib is a potent, clinical-stage **CSF-1R (FMS)** tyrosine kinase inhibitor with nanomolar activity on related class III RTKs:
- **CSF-1R (`CHEMBL1844`, `CHEMBL5570`):** `IC50 = 2.9–18.0 nM` (`pChEMBL = 7.75–8.54`; multiple independent records `2.9`, `3.2`, `10.0`, `18.0 nM`; one outlier `1000 nM`).
- **KIT (`CHEMBL1936`):** `IC50 = 20.0 nM` (`pChEMBL = 7.70`).
- **FLT3 (`CHEMBL1974`):** `IC50 = 190.0 nM` (`pChEMBL = 6.72`).
- **Non-kinase / Cellular:** Inhibits **ABCG2**-mediated drug efflux (`PMID:39405897`); `HepG2` (`CHEMBL395`) `IC50 relative = 2800 nM`; inactive against SARS-CoV-2 (`CHEMBL4303835`, `IC50 > 19,952.6 nM`).

**Selectivity Red Flag:** Any systemic plasma concentration sufficient to engage an unverified secondary target like EPHX2 would first achieve near-complete systemic CSF-1R blockade (`>80%` inhibition of CSF-1R phosphorylation confirmed in humans, `PMID:25628399`) and substantial KIT engagement.

---

## 4. Human Pharmacokinetics, Oral Bioavailability & Exposure vs. Affinity
- **Oral Bioavailability (`%F`) & PK:** Orally active in humans across `100 mg BID` to `600 mg QD` regimens (`NCT01054014`, `NCT01572519`, `NCT01597739`). Absolute human oral `%F` and exact human unbound fraction (`f_u`) are not disclosed in peer-reviewed abstracts. In Phase I/II cHL (`PMID:25628399`), median `Tmax` is `~2 h`, exposure increases near-dose-proportionally from `150` to `450 mg QD` and plateaus at `600 mg QD`, while preclinical elimination `t1/2` spans `~7 h` (rat) to `~32 h` (dog).
- **Plasma `Cmax` vs. Predicted Affinity:** In Phase IIa clinical PK, mean total plasma `Cmax` reached **`~347 ng/mL`** (`~752 nM` at MW `461.6`). Assuming typical high plasma protein binding (`f_u ≈ 0.01–0.05` for `XLogP = 4.3`), estimated unbound `Cmax,u` is `~7.5–38 nM`. While comparable to single-digit nanomolar CSF-1R `IC50` (`~3 nM`), docking scores (`-11.226 kcal/mol`) routinely overestimate experimental `Ki` by `10–1000×`; thus, human unbound exposure is unlikely to selectively engage EPHX2 without saturating CSF-1R.

---

## 5. Clinical Safety Profile & Trial History
Edicotinib has been tested in **7 registered clinical trials**:
- **Completed:** `NCT01054014` (Phase 1, healthy volunteers), `NCT01572519` (Phase 1/2, relapsed/refractory cHL, `PMID:25628399`), `NCT01597739` (Phase 2a, active RA, `PMID:26233509`), `NCT03177460` (Phase 1, prostate cancer), `NCT03854305` (Phase 2a, Crohn's disease).
- **Terminated:** `NCT03557970` (Phase 2, relapsed/refractory AML) and `NCT04121208` (Phase 1, Alzheimer's/MCI).
- **Safety Signals:** Generally well tolerated over `12–16` weeks without DLTs (`PMID:25628399`: most common AEs `≥20%` were nausea, headache, pyrexia; `PMID:26233509` at `100 mg BID`: AEs `58.7%` vs `50.0%` placebo, SAEs `1.6%` vs `9.4%` placebo). Mild-to-moderate asymptomatic elevations in **AST, ALT, LDH, and CK** occurred more often on active drug—consistent with reduced clearance due to **hepatic Kupffer cell depletion** from CSF-1R blockade, alongside decreased circulating **CD16+ monocytes**. Unlike pexidartinib, severe idiosyncratic DILI has not been reported for edicotinib, and no hERG/cardiac black-box or carcinogenicity signal is established, though long-term macrophage/microglial depletion poses infection and tissue-homeostasis risks that preclude chronic daily aging use.

---

## 6. Recommended Next Steps (Tier 2 De-Risking)
1. **Biochemical Assay:** Measure direct human recombinant sEH (`EPHX2`, `P34913`) hydrolase `IC50` / `Ki` (e.g., PHOME/t-DPPO fluorometric substrate) to verify whether `-11.226 kcal/mol` translates to `<100 nM` potency.
2. **PK/Selectivity Verification:** Obtain human `f_u,plasma` and confirm whether any sEH window exists below CSF-1R (`IC50 ~3 nM`) / KIT (`IC50 ~20 nM`) engagement; if `EPHX2 IC50 > 50 nM`, deprioritize due to inevitable CSF-1R ablation.