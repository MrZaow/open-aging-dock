# OpenAgingLab Tier 1 Primary Audit: MORAZONE (`CHEMBL2105072`) vs. ROCK2 (`CHEMBL2973`)

## 1. Verdict & Regimen Classification
- **Audit Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit Classification:** `REJECTED_CLINICAL_SAFETY` (neither `CHRONIC_DAILY_CANDIDATE` nor `INTERMITTENT_PULSE_ONLY` is viable for geroprotection).
- **Summary Rationale:** Morazone is an obsolete 1950s pyrazolone NSAID that undergoes *in vivo* cleavage into the controlled amphetamine-like stimulant **phenmetrazine**, carries pyrazolone-class **agranulocytosis** and **hepatotoxicity** risks, lacks any experimental ROCK2 binding/inhibition data (`IC50`/`Ki`), lacks modern human oral `%F` or unbound `Cmax` data, and has been withdrawn from major clinical markets.

---

## 2. Target & Compound Identity
| Attribute | Verified Value |
| :--- | :--- |
| **Target** | Rho-associated protein kinase 2 (ROCK2) — `CHEMBL2973`, UniProt `O75116` |
| **Candidate Molecule** | MORAZONE — `CHEMBL2105072` (PubChem CID `39609`) |
| **CAS Registry Number** | `6536-18-1` (verified via PubChem) |
| **Molecular Formula / MW** | `C23H27N3O2` / `377.49 g/mol` (XLogP `3.4`, PSA `39.40 Å²`, HBD `0`, HBA `5`, QED `0.70`) |
| **SMILES** | `Cc1c(CN2CCOC(c3ccccc3)C2C)c(=O)n(-c2ccccc2)n1C` |
| **ChEMBL Metadata** | `max_phase = 2.0`, `oral = false`, `availability_type = null`, `withdrawn_flag = false` (database lag; commercially discontinued/withdrawn in major markets) |
| **Commercial / OTC Status** | **Not OTC / Withdrawn.** Historically sold by prescription under brands such as *Rosimon* / *Rosimon-Neu*, *Tarugan*, *Novartrina*, *Orsimon*, and *Tarcuzate*; currently available only as an analytical/research chemical standard. |

---

## 3. Novelty & Docking vs. Pharmacology Assessment
- **ROCK2 Aging Relevance:** ROCK2 (`UniProt:O75116`) is a validated aging-related kinase (62 PubMed hits for `ROCK2 AND (aging OR senescence)`, e.g., renal fibrosis/cellular senescence in `PMID:41839244` and aged-mouse postoperative cognitive dysfunction in `PMID:41779095`).
- **Literature & ChEMBL Novelty:** There is **zero** published evidence linking morazone to ROCK2 or aging (`0` PubMed hits for morazone + ROCK2/aging; only 9 total PubMed records for `morazone`, all from 1973–1990). In ChEMBL, `CHEMBL2105072` has **0** quantitative bioactivity records (`nM`/`uM` `IC50`/`Ki` = none), **0** curated mechanisms, and **0** curated drug indications; ClinicalTrials.gov shows `0` trials.
- **In Silico Docking Metrics:** Consensus score `-9.837 kcal/mol` (`conf1 = -9.463 kcal/mol`, `conf2 = -10.211 kcal/mol`), `13` contacts (`2` polar) involving `ALA102_A, ALA119_A, ARG100_A, ASP232_A, GLU105_A, GLU170_A, GLY101_A, GLY104_A, ILE98_A, LEU122_A`, with `max_tanimoto = 0.1566` and `QED = 0.6992`. While structurally novel relative to known ROCK2 scaffolds, docking alone is unvalidated by any biochemical `IC50` or `Ki` assay.
- **Known Primary Pharmacology:** Classic pyrazolone-derivative NSAID (COX inhibition / analgesic-antipyretic) built as a Mannich-base conjugate of phenazone (antipyrine) and phenmetrazine.

---

## 4. Human Pharmacokinetics, Oral `%F`, and Exposure-Affinity Gap
- **Oral Bioavailability (`%F`) & `Cmax`:** No modern human pharmacokinetic studies establishing absolute oral `%F`, half-life, protein binding, or unbound plasma `Cmax` were found in PubMed or public PK databases (`pubmed_pk_safety = 0`; ChEMBL records `oral = false`). Rat plasma/urine GC assays reached a `5 ng/mL` (`~13.2 nM`) LOQ (`PMID:1969972`) for simultaneous morazone and phenmetrazine tracking, but human therapeutic `Cmax` is undocumented.
- **First-Pass / Metabolic Instability:** Morazone is chemically and metabolically labile (`PMID:989292`, `PMID:3991782`, `PMID:4001143`, `PMID:1969972`). In humans, it undergoes cleavage and oxidation to **phenmetrazine**, *p*-hydroxymorazone, and phenazone-4-carboxylic acid (`PMID:16867765`), plus minor sympathomimetic amines including norephedrine, cathine, ephedrine, and pseudoephedrine (`PMID:1982038`; `PMID:4745808`).
- **Exposure vs. Predicted Affinity:** Because morazone has no measured ROCK2 `IC50`/`Ki` (in `nM` or `uM`) and suffers cleavage into active sympathomimetic metabolites, achieving sustained unbound parent plasma `Cmax` adequate for selective ROCK2 inhibition without toxic phenmetrazine accumulation is pharmacologically untenable.

---

## 5. Clinical Safety & Regulatory Disqualifiers
1. **Prodrug/Metabolite Conversion to Phenmetrazine & Abuse Liability:** Metabolic release of the CNS stimulant **phenmetrazine** (`PMID:1969972`, `PMID:16867765`, `PMID:1982038`) creates stimulant toxicity, cardiovascular/sympathomimetic risk, and dependence/abuse liability reviewed by the WHO Expert Committee on Drug Dependence (`PMID:2874968`).
2. **Hepatotoxicity & Pellagra:** Clinical reports describe toxic parenchymal liver defects and pellagra secondary to morazone abuse (`PMID:6145264`).
3. **Pyrazolone-Class Agranulocytosis & NSAID Toxicity:** As an aminoantipyrine/pyrazolone NSAID, morazone carries class-associated risks of idiosyncratic **agranulocytosis**, GI bleeding/ulceration, and severe hypersensitivity reactions, driving its withdrawal/cancellation across major pharmaceutical markets.

---

## 6. Conclusion
Despite a favorable docking score (`-9.837 kcal/mol`) against ROCK2 (`CHEMBL2973`, `UniProt:O75116`), **MORAZONE (`CHEMBL2105072`, CAS `6536-18-1`) is rejected (`REJECTED_CLINICAL_SAFETY`)** due to metabolic generation of phenmetrazine, documented hepatotoxicity/pellagra, pyrazolone-class agranulocytosis risk, market withdrawal, and complete absence of human PK (`%F`, `Cmax`) or experimental ROCK2 `IC50`/`Ki` data.