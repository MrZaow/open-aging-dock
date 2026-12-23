# Primary Audit: NANDROLONE PHENPROPIONATE (`CHEMBL1200412`) vs. Soluble Epoxide Hydrolase (`EPHX2` / `CHEMBL2409`)

## 1. Executive Verdict & Regimen Classification
- **Audit Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen & Safety Classification:** **`REJECTED_CLINICAL_SAFETY`** (Neither suitable for `CHRONIC_DAILY_CANDIDATE` nor `INTERMITTENT_PULSE_ONLY` geroprotective repurposing).
- **Summary:** Despite strong in-silico binding metrics against human soluble epoxide hydrolase (sEH / `EPHX2`, `UniProt: P34913`; consensus docking `-11.304 kcal/mol`, `conf1 = -11.792 kcal/mol`, `conf2 = -10.816 kcal/mol`; `STABLE_BINDER` with MD `RMSD = 1.396 Å` and interaction energy `-45.85 kcal/mol`), **nandrolone phenpropionate** (19-nortestosterone phenylpropionate, CAS `62-90-8`, PubChem CID `229455`) is a **Schedule III controlled anabolic-androgenic steroid (AAS)** and an injectable prodrug ester. It fails clinical repurposing due to negligible oral bioavailability, rapid ester hydrolysis in vivo, potent on-target androgen receptor agonism at sub-nanomolar/low-nanomolar systemic concentrations, and severe chronic hepatic, cardiovascular, and endocrine toxicities.

---

## 2. PubMed Novelty & Target Biology (`EPHX2` / `CHEMBL2409`)
- **Direct EPHX2 Inhibition Novelty:** Pre-fetched PubMed novelty queries returned **0 direct publications** establishing nandrolone phenpropionate as a biochemical inhibitor of human sEH (`EPHX2`, `CHEMBL2409`, `UniProt: P34913`). Structurally, it is novel relative to classical urea/amide sEH inhibitors (`max_tanimoto = 0.2597`).
- **Endocrine-sEH Crosstalk:** Literature links *Ephx2* and androgen biology indirectly rather than via direct enzymatic inhibition—for example, `PMID: 19458064` (Luria et al., 2009) demonstrated altered plasma testosterone and reproductive phenotypes in *Ephx2*-null mice, and androgen exposures (testosterone/nandrolone) transcriptionally modulate epoxide hydrolase expression in liver/kidney rather than acting as selective small-molecule sEH inhibitors.
- **Structural Caveat:** Docking positioned the intact phenylpropionate ester across 9 pocket contacts (`3` polar; `ASP335_A`, `TYR383_A`, `GLN384_A`, `TRP336_A`, `TRP525_A`, `PHE267_A`, `LEU408_A`, `LEU417_A`, `MET339_A`, `MET419_A`). However, in vivo the phenylpropionate ester is rapidly cleaved by plasma/tissue esterases to release free nandrolone, meaning the docked intact prodrug species is transient in circulation.

---

## 3. ChEMBL Pharmacology & Known Off-Targets
- **ChEMBL Bioactivity Profile (`9` nM records for `CHEMBL1200412`):**
  - **Galactocerebrosidase (`CHEMBL3713095`):** `Potency = 707.9 nM` (`0.708 µM`).
  - **Unchecked screening assays (`CHEMBL612545`):** `AC50 = 1,995.26 nM` to `39,820.0 nM` (`~2.0–39.8 µM`).
- **Primary Endocrine Pharmacology:** Nandrolone (the active metabolite) is a potent **Androgen Receptor (AR)** agonist with strong anabolic-to-androgenic activity, driving HPG-axis suppression and systemic endocrine signaling at low nanomolar concentrations well below micromolar off-target thresholds.

---

## 4. Oral Bioavailability, Clinical PK & Dose Realism
- **Oral Bioavailability (`%F`):** **Negligible / Clinically ineffective orally.** Because nandrolone lacks a `17α`-alkyl substituent, both free nandrolone and its phenylpropionate ester undergo extensive first-pass gut/hepatic metabolism (`~0.3%–2.9%` oral bioavailability reported in porcine models). Clinical formulations are strictly **intramuscular (IM) oil depots** (e.g., Durabolin).
- **Parenteral PK & Unbound Plasma `Cmax`:**
  - IM nandrolone phenylpropionate (`t1/2 ~2.7 days` depot absorption-limited flip-flop kinetics; `PMID: 9103484`, `PMID: 4010287`) produces a faster peak (`Tmax ~24–48 h`) than nandrolone decanoate, while systemic free nandrolone has a short plasma half-life (`<4.3 h`).
  - After a single `50 mg` IM dose in humans, peak total plasma nandrolone reaches `~4.6 ± 3.2 nmol/L` (`~1.2–1.3 ng/mL`), scaling up to `~20 nmol/L` (`0.02 µM`) on repeated weekly/multi-dose regimens (`50–200 mg`).
  - With `~58%` plasma protein binding (`~42%` unbound fraction; low SHBG affinity ~5% of testosterone), realistic **unbound `Cmax` of active nandrolone is only `~1.9–8.4 nM`**—and intact unhydrolyzed ester levels are even lower—making sustained intracellular sEH active-site occupancy without overwhelming AR activation pharmacologically unrealistic.

---

## 5. Clinical Safety, Regulatory Warnings & Access
- **Clinical Trials Context:** Trials such as `NCT02055456` (Nandrolone Decanoate in Telomeropathies, Phase 1/2, COMPLETED), `NCT00000854` (HIV weight loss, Phase 1, COMPLETED), and `NCT00250536` (hemodialysis, COMPLETED) evaluated injectable nandrolone strictly in severe wasting or telomere-biology diseases, not healthy aging prophylaxis.
- **Severe Safety Liabilities (`REJECTED_CLINICAL_SAFETY`):**
  1. **Hepatotoxicity (FDA Label Warnings):** Risk of **peliosis hepatis** (life-threatening blood-filled hepatic/splenic cysts), hepatocellular neoplasms/liver tumors, and elevated transaminases.
  2. **Cardiovascular & Lipid Toxicity:** Markedly **decreases HDL** and **increases LDL**, accelerating atherosclerosis; induces **sodium and water retention**, risking hypertension and congestive heart failure.
  3. **Endocrine & Reproductive Toxicity:** Potent HPG-axis suppression (hypogonadism, testicular atrophy, oligospermia), gynecomastia, and irreversible virilization in women.
  4. **Controlled Substance & Abuse Liability:** **DEA Schedule III** controlled substance with physical/psychological dependence and misuse risks.
- **CAS & Commercial/OTC Availability:** CAS `62-90-8` (`XLogP = 5.1`, `MW = 406.6 g/mol`, `QED = 0.6049`). Available only as a **controlled prescription injectable** / research chemical—**NOT available OTC** and unsuitable for oral supplement or chronic longevity use.