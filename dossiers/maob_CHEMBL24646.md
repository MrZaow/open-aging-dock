# Tier 1 Primary Audit: Pimobendan (`CHEMBL24646`) on Monoamine Oxidase B (`CHEMBL2039`)

## 1. Verdict & Regimen Classification
- **Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit:** `REJECTED_CLINICAL_SAFETY` — Unsuitable for either `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` aging/geroprotective repurposing. Chronic oral administration in humans at cardiovascular doses (2.5–5 mg/day) carries an established PDE3-inhibitor/positive-inotrope mortality signal (`PMID:8868980`), while high plasma protein binding (`97.6%`) limits unbound systemic exposure (`~2.3 nM` at 7.5 mg oral, `PMID:7768258`) well below micromolar monoamine oxidase and HepG2 cytotoxicity thresholds.

## 2. Candidate & Target Profile
- **Compound:** Pimobendan (`CHEMBL24646`, PubChem CID `4823`, CAS `74150-27-9` [racemate]; enantiomers `118428-37-8` / `118428-38-9`), MW `334.4` Da, `XLogP = 2.7`, `3` rotatable bonds, `QED = 0.7723`.
- **Commercial / Regulatory Status:** Approved globally only as a **veterinary** positive inotrope/vasodilator (Vetmedin) and approved in humans only in Japan (Acardi) for heart failure; **not FDA/EMA-approved for human use** and **not OTC**.
- **Docking & Structural Novelty (`CHEMBL2039`):** Consensus docking score `-11.314 kcal/mol` (`-11.809` / `-10.82 kcal/mol` across conformers), `11` total contacts (`3` polar) engaging `FAD600_A`, `TYR326_A`, `ILE199_A`, `ILE198_A`, `CYS172_A`, `GLN206_A`, `LEU171_A`, `PHE168_A`, `TRP119_A`, and `LEU164_A`, with low Tanimoto similarity (`0.2656`) to known MAO-B ligands.

## 3. Literature Novelty & ChEMBL Pharmacology
- **PubMed Novelty:** `0` direct PubMed publications linking pimobendan to MAO-B (`CHEMBL2039`).
- **ChEMBL Bioactivity & MAO Paralog Cross-Reactivity:** No direct `CHEMBL2039` assay is recorded in ChEMBL, but screening reveals measurable inhibition of the paralog **MAO-A** (`CHEMBL1951`, `AC50 = 6300.0 nM` / `6.3 uM`), supporting structural plausibility of the pyridazinone-benzimidazole scaffold within flavin-containing amine oxidases.
- **Primary Target Dominance (PDE3 / Calcium Sensitization):** Pimobendan is a potent **PDE3 / PDE3A** inhibitor (`CHEMBL2094125`, `IC50 = 410.0 nM`, `pChEMBL = 6.39`; `CHEMBL241`, `AC50 = 450.0 nM`) and cardiac troponin C calcium sensitizer.
- **Additional Off-Targets:** Adenosine A2a (`CHEMBL251`, `AC50 = 10999.9 nM`), Type-1 angiotensin II receptor (`CHEMBL3374`, `IC50 = 17000.0 nM`), and BSEP (`CHEMBL6020`, `AC50 = 69000.1 nM`). KCNH2/hERG (`CHEMBL240`) showed `AC50 > 30000.0 nM` in ChEMBL screening.

## 4. Human Pharmacokinetics vs. Exposure Window
- **Oral Bioavailability & Half-Life (`PMID:7768258`):** In healthy human subjects (7.5 mg oral racemate; 5 mg IV comparator), absolute oral bioavailability is moderate (**%F = 51%** for (+)-pimobendan, **55%** for (-)-pimobendan), with short elimination half-lives (`t1/2 = 1.81–1.86 h`) and `tmax = 1.2 h`.
- **Unbound Plasma Cmax vs. Affinity:** Total plasma `Cmax` after 7.5 mg oral is `15.8 ng/mL` ((+)-enantiomer) and `16.8 ng/mL` ((-)-enantiomer), giving `~32.6 ng/mL` total racemate (`~97.5 nM`). Given very high plasma protein binding (**97.6%**, `Fu = 0.024` in `PMID:7768258` and `CHEMBL612558`; active O-demethylated metabolites `92.2–92.5%` bound), **unbound parent plasma Cmax is only ~2.3 nM** (and lower at 2.5–5 mg/day clinical doses). Thus, achieving micromolar MAO engagement (cf. MAO-A `AC50 = 6300 nM`) is pharmacologically impossible without severe supratherapeutic PDE3A (`IC50 = 410 nM`) overexposure.

## 5. Clinical Safety & Toxicology Liabilities
- **Human Mortality Signal (`PMID:8868980`):** In the randomized, double-blind, placebo-controlled **PICO** trial (`n = 317`, chronic heart failure, `2.5–5 mg/day` for >=24 weeks), pimobendan modestly increased exercise duration (+6%) but showed a **1.8-fold higher hazard of death versus placebo** (95% CI `0.9–3.5`), aligning with the class-wide proarrhythmic and sudden-cardiac-death liability of chronic oral PDE3 inhibitors / positive inotropes that blocked FDA/EMA human approval.
- **Cellular Cytotoxicity:** ChEMBL HepG2-CD81 toxicity profiling (`CHEMBL4543887`) flags cytotoxicity at **`CC50 = 5.4 uM`** (`CC90 = 5.4 uM`), overlapping its `6.3 uM` MAO-A activity window.
- **Conclusion:** Despite an attractive docking score (`-11.314 kcal/mol`) and novelty on MAO-B, pimobendan's potent inotropic/PDE3A activity (`IC50 = 410 nM`), human trial mortality risk (`HR = 1.8`, `PMID:8868980`), narrow unbound exposure (`~2.3 nM`), and `5.4 uM` HepG2 cytotoxicity preclude safe repurposing in aging humans.