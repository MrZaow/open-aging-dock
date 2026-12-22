# Tier 1 Primary Audit: Letrazuril (`BROAD_02485`) on ROCK2 (`CHEMBL2973`)

## 1. Executive Summary & Regimen Classification
- **Audit Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit Classification:** `INTERMITTENT_PULSE_ONLY` *(disqualified as `CHRONIC_DAILY_CANDIDATE` due to a 20–47% incidence of early-onset drug-related rash in Phase 1 human trials [`PMID:7648284`, `PMID:7986407`] and uncharacterized chronic safety; conditional even for intermittent pulsing on experimental ROCK2 potency and PK/hERG clearance)*
- **Candidate:** Letrazuril (`BROAD_02485`, PubChem `CID:59745`, `CHEMBL2104819`, `CAS:103337-74-2`, `UNII:U8736VCB22`)
- **Target:** Rho-associated protein kinase 2 (`ROCK2`, `CHEMBL2973`, UniProt `O75116` / `ROCK2_HUMAN`)

Letrazuril is an abandoned Phase 1 oral benzeneacetonitrile antiprotozoal (*p*-fluoro analog of diclazuril) that displays high structural novelty (`max_tanimoto = 0.1948`) and strong consensus docking (`-9.999 kcal/mol`) against `ROCK2`. However, there are **zero** published experimental `IC50` or `Ki` measurements (in `nM` or `uM`) linking letrazuril to `ROCK2` or any human kinase, quantitative human oral bioavailability (`%F`) and unbound plasma `Cmax` are absent from public records, and clinical development stalled after Phase 1 due to modest antiprotozoal efficacy and frequent rash.

---

## 2. Structural, Docking & Novelty Assessment
- **Physicochemical Properties:** MW `391.2`, `XLogP = 3.5`, `RotatableBondCount = 3`, `QED = 0.7432`, SMILES `N#C[C@H](c1ccc(F)cc1)c1c(Cl)cc(-n2ncc(=O)[nH]c2=O)cc1Cl`.
- **In-Silico Binding (`CHEMBL2973` / UniProt `O75116`):**
  - Consensus affinity: `-9.999 kcal/mol` (`conf1 = -9.868 kcal/mol`, `conf2 = -10.13 kcal/mol`).
  - Interaction profile: `16` total contacts, `3` polar contacts across `ILE98_A`, `ARG100_A`, `GLY101_A`, `ALA102_A`, `GLY104_A`, `GLU105_A`, `ALA119_A`, `LEU123_A`, `ALA231_A`, `ASP232_A`.
  - Molecular dynamics (`md_verdict`): Not yet executed (`null`).
- **Literature & Scaffold Novelty:**
  - Pre-fetched `pubmed_novelty` returned `0` hits; an independent PubMed search for `letrazuril` returned only `7` publications total (`PMID:34562754`, `PMID:9061412`, `PMID:7648284`, `PMID:7986407`, `PMID:8280410`, `PMID:8216993`, `PMID:8471212`), with `0` articles linking letrazuril to `ROCK2`, `ROCK1`, human kinases, or aging/senescence.
  - `max_tanimoto = 0.1948` confirms scaffold novelty relative to known `CHEMBL2973` ligands.

---

## 3. Pharmacology, Off-Targets & Target Engagement Gap
- **Experimental Potency (`IC50`/`Ki`) & ChEMBL Status:** No experimental biochemical `IC50`, `Ki`, or `Kd` values (whether sub-`uM` or `nM`) for letrazuril against `ROCK2` (`CHEMBL2973`) or human off-targets were verified. Note: the ChEMBL REST API returned HTTP 500 errors during lookup of `CHEMBL2104819`, and PubMed/literature contain no mammalian kinase profiling for letrazuril.
- **Human Clinical Dosing & PK:**
  - Evaluated in `NCT00001018` (Phase 1, `COMPLETED`, `n = 32` in AIDS-related cryptosporidial diarrhea) and open-label Phase 1/pilot studies at oral doses of `50 mg/day` (`PMID:7648284`, `n = 35`), `50–100 mg/day` for 6 weeks (`PMID:7986407`, `n = 15` evaluable), and `150–200 mg/day` (`PMID:9061412`).
  - **Oral Bioavailability (`%F`) & Unbound `Cmax`:** Letrazuril was selected over diclazuril for better oral absorption (`NCT00001018`), and `PMID:8471212` investigated clinical response and PK. However, `PMID:8471212` has no abstract in PubMed XML, `NCT00001018` has no posted quantitative results, and public records do not report exact human `%F`, plasma protein binding (`fu`), or unbound `Cmax` (`nM`/`uM`). Consequently, free plasma exposure at `50–200 mg/day` cannot be benchmarked against a measured `ROCK2` `IC50` or the predicted `-9.999 kcal/mol` docking score.

---

## 4. Clinical Safety, Commercial Status & Risk Profile
- **Cutaneous Toxicity (Dose-Limiting):**
  - `PMID:7986407` (`50–100 mg/day` PO for 6 weeks): `7/15` evaluable patients (**47%**) developed a transient drug-related rash.
  - `PMID:7648284` (`50 mg/day` PO initial dose, `n = 35`): `7/35` patients (**20%**) developed a rash within 1 week of initiation, resolving upon drug cessation; the authors explicitly concluded *"Rash is a major limiting side effect of the drug."*
- **Organ, Cardiac & Long-Term Safety Gaps:**
  - Short-term Phase 1 monitoring (`PMID:7986407`, `PMID:9061412`) noted no serious acute hematologic, ECG, or dose-related organ toxicities, though transient liver function test elevations have been noted in clinical summaries of benzeneacetonitrile analogs and long-term high-dose rodent studies of the parent analog diclazuril showed hepatic centrilobular changes.
  - Formal human **hERG**, **CYP inhibition/DDI**, **DILI**, **carcinogenicity**, and **endocrine/reproductive** datasets are missing because development terminated at Phase 1.
- **CAS & Commercial/OTC Availability:** Verified `CAS:103337-74-2` (`CID:59745`, `CHEMBL2104819`). **Not** FDA/EMA-approved, **not** marketed clinically, and **not** available OTC (research-grade chemical supply only).

---

## 5. Required Next Steps Before Advancement
1. Run biochemical `ROCK2` (`UniProt:O75116` / `CHEMBL2973`) enzymatic `IC50`/`Ki` assay (`nM`–`uM` range) plus `ROCK1` and kinome selectivity panel.
2. Perform `100+ ns` MD simulation to verify pocket stability (`md_verdict`).
3. Profile in-vitro `hERG`, `CYP3A4/2D6`, hepatocyte cytotoxicity, and plasma protein binding (`fu`) + Caco-2/hepatic clearance, and retrieve original `PMID:8471212` PK values (`%F`, `Cmax`, `t1/2`).