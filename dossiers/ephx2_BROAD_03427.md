# Primary Audit: Pibenzimol (Hoechst 33258) vs. Soluble Epoxide Hydrolase (sEH / EPHX2)

## 1. Executive Verdict & Regimen Classification
- **Verdict**: `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit**: `REJECTED_CLINICAL_SAFETY` (unsuitable for either `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` aging intervention).
- **Rationale**: Despite a strong consensus docking score (`-11.978 kcal/mol`) against sEH (`CHEMBL2409`, UniProt `P34913`), **pibenzimol** (**Hoechst 33258**, NSC 322921) is a discontinued intravenous DNA minor-groove-binding antineoplastic agent and laboratory nuclear stain with weak bacterial mutagenicity, topoisomerase/telomerase off-target activity, no oral formulation/human `%F`, and dose-limiting **Grade 3 hyperglycemia / pancreatic toxicity** in Phase II human trials (`PMID:1709154`).

---

## 2. Compound Identity & Commercial Availability
- **Name / Synonyms**: Pibenzimol, Hoechst 33258, NSC 322921
- **CAS Registry Number**: `23491-44-3` (verified via PubChem)
- **PubChem CID**: `2392` | **MW**: `424.5 g/mol` | **XLogP**: `4` | **Rotatable Bonds**: `3` | **QED**: `0.4037`
- **ChEMBL Identifiers**: `CHEMBL301735` (free base `HOECHST 33258`), `CHEMBL34922` (trihydrochloride), `CHEMBL1290131` (monohydrochloride)
- **SMILES**: `CN1CCN(c2ccc3nc(-c4ccc5nc(-c6ccc(O)cc6)[nH]c5c4)[nH]c3c2)CC1`
- **Commercial / OTC Status**: **Non-drug / laboratory reagent only.** Widely sold as a fluorescent DNA stain (Hoechst 33258) for microscopy and flow cytometry; never FDA-approved and has zero OTC or approved pharmaceutical availability.

---

## 3. Target Engagement & PubMed Novelty
- **Target**: Soluble epoxide hydrolase (`EPHX2` / sEH, `CHEMBL2409`, UniProt `P34913`).
- **In Silico Docking**: Consensus `-11.978 kcal/mol` (`conf1 = -11.932`, `conf2 = -12.024 kcal/mol`), `max_tanimoto = 0.1733`, `9` contacts including catalytic-pocket residues (`ASP335_A, GLN384_A, LEU408_A, PHE267_A, TRP336_A, TRP525_A, TYR383_A, TYR466_A, VAL498_A`; `3` polar contacts). Molecular dynamics validation has not been performed (`md_verdict: null`).
- **PubMed & ChEMBL Novelty**: Pre-fetched `pubmed_novelty` returned `0` hits; EuropePMC and ChEMBL queries confirm **zero documented biochemical activity** of pibenzimol/Hoechst 33258 against `CHEMBL2409` (literature co-occurrences reflect routine use of Hoechst 33258 as a nuclear dye in EPHX2 studies).

---

## 4. ChEMBL Pharmacology & Off-Target Profile
ChEMBL records for `CHEMBL301735`, `CHEMBL34922`, and `CHEMBL1290131` establish pibenzimol as a promiscuous nucleic-acid binder and cytotoxic agent rather than a selective enzyme inhibitor:
- **Nucleic Acid / dsDNA (`CHEMBL345`)**: Minor-groove binding (`Kd = 14000.0 nM`, `C50 = 0.2–1.4 uM`, `IC50 = 1000.0–20000.0 nM`, thermal stabilization `Delta Tm` up to `32.4 °C`).
- **DNA Topoisomerase 2-beta (`CHEMBL3396`)**: `Ka = 0.264 uM` (`264 nM`).
- **DNA Topoisomerase 1 (`CHEMBL1781`) & 2-alpha (`CHEMBL1806`)**: `IC50 = 30000.0 nM` (`30 uM`).
- **Telomerase Reverse Transcriptase (`CHEMBL2916`)**: `81.0%` inhibition.
- **microRNA-21 (`CHEMBL1615322`)**: `Kd = 100.0 nM`.
- **Mammalian Cytotoxicity**: Active across tumor cell panels, e.g., P388 (`CHEMBL389`, `IC50 = 1200.0 nM`), Malme-3M (`CHEMBL614021`, `GI50 = 2636.33 nM`), NCI-H522 (`CHEMBL614387`, `GI50 = 9817.48 nM`), A2780 (`CHEMBL614004`, `IC50 = 12000.0 nM`), and HeLa (`CHEMBL399`, `IC50 = 23520.0 nM`).
- **hERG (`CHEMBL240`)**: No hERG assay data recorded in ChEMBL.

---

## 5. Human Pharmacokinetics, Oral Bioavailability & Exposure Margin
- **Oral Bioavailability (`%F`)**: **No human oral PK data exist.** Pibenzimol was formulated and dosed strictly via **intravenous infusion** (`PMID:2479268`, `PMID:1709152`, `PMID:1709154`). As a hydrophilic/polybasic bisbenzimidazole DNA stain with limited passive membrane permeability (lower than Hoechst 33342), systemic oral `%F` is unestablished and unsuitable for oral chronic dosing.
- **Clinical Dosing & Plasma PK**: In a Phase I–II study (`PMID:1709152`), pibenzimol hydrochloride was given as a 5-day continuous IV infusion at `6–28 mg/m2/day`. Preclinical pharmacology (`PMID:2410440`) reported rapid plasma concentration decline, high pancreatic tissue affinity, and severe adsorption to glass/plastic/membranes that prevented accurate plasma protein binding determination. No validated unbound human `Cmax` is established; however, micromolar DNA/topoisomerase engagement and clinical pancreatic toxicity already occur at IV oncology doses.

---

## 6. Clinical Safety Assessment
- **Human Clinical Toxicity (Phase I–II / Phase II)**:
  - **SWOG Phase II Trial (`PMID:1709154`)**: 23 patients with advanced pancreatic adenocarcinoma received daily IV pibenzimol for 5 days; **0 objective responses** were observed, and **Grade 3 hyperglycemia (pancreatic toxicity)** occurred in **11/23 patients (48%)**.
  - **Phase I–II Trial (`PMID:1709152`)**: 26 patients treated with 5-day continuous IV infusion (`6–28 mg/m2/day`) showed **0 objective responses** and self-limited **hyperglycemia** as the major dose-limiting toxicity.
- **Genotoxicity & Cell-Cycle Arrest**: Binds AT-rich dsDNA, inhibits DNA replication, arrests cells in late S / G2 phase (`PMID:1709152`), and demonstrated weak mutagenicity in *Salmonella typhimurium* strain TA102 (`PMID:7539521`).
- **Conclusion**: Unacceptable clinical safety profile (pancreatic toxicity/hyperglycemia, DNA minor-groove binding, topoisomerase/telomerase inhibition, genotoxic liability, and lack of oral PK) mandates immediate rejection (`REJECTED_CLINICAL_SAFETY`).