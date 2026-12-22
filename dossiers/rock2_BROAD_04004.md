# Tier 1 Primary Audit: SGX523 (`rock2_BROAD_04004`) against ROCK2 (`CHEMBL2973`)

## 1. Executive Summary & Regimen Classification
- **Candidate**: SGX523 (`BROAD_04004`, `CHEMBL1236107`, PubChem CID `24779724`, CAS `1022150-57-7` / `1072116-01-8`)
- **Target**: Rho-associated protein kinase 2 (ROCK2, `CHEMBL2973`, UniProt `O75116`)
- **Docking Consensus**: `-9.884 kcal/mol` (`conf1: -9.776 kcal/mol`, `conf2: -9.992 kcal/mol`; `max_tanimoto = 0.2192`; QED `0.4924`; 10 contacts, 1 polar)
- **Regimen Fit Classification**: **`REJECTED_CLINICAL_SAFETY`** *(evaluated against `CHRONIC_DAILY_CANDIDATE`, `INTERMITTENT_PULSE_ONLY`, and `REJECTED_CLINICAL_SAFETY`)*
- **Verdict**: **`REJECTED_CLINICAL_SAFETY`** — SGX523 failed in human Phase 1 oncology trials (`NCT00606879`, `NCT00607399`) due to severe, dose-limiting **acute renal failure from obstructive crystal nephropathy** driven by species-specific hepatic aldehyde oxidase (AOX) metabolism (`PMID:22547164`, `PMID:20421447`).

---

## 2. Target & Aging Novelty Assessment (`ROCK2` / `O75116`)
- **PubMed Novelty**: Pre-fetched `pubmed_novelty` returned 0 hits, and EuropePMC literature checks confirm **no published experimental evidence** linking SGX523 to ROCK2 (`O75116`) inhibition or ROCK2-mediated anti-aging activity.
- **Known Pharmacology & Off-Target Mismatch**: SGX523 (`CHEMBL1236107`) was developed as an ATP-competitive inhibitor of the **MET** receptor tyrosine kinase, stabilizing an inactive MET conformation with biochemical potency of **`IC50 = 4 nM`** and **`>1,000-fold` selectivity** over >200 tested protein kinases (`PMID:19934279`). Consequently, the favorable in silico docking score against ROCK2 (`-9.884 kcal/mol` engaging `ALA102_A`, `ALA119_A`, `ALA231_A`, `ARG100_A`, `ASP232_A`, `GLU105_A`, `GLU170_A`, `GLY101_A`, `GLY104_A`, `ILE98_A`) lacks experimental support and contradicts published kinome selectivity profiling (`PMID:19934279`).

---

## 3. Clinical Safety & Mechanistic Toxicology (Disqualifying Liability)
- **Terminated Phase 1 Trials (`NCT00606879`, `NCT00607399`)**: Two open-label Phase 1 dose-escalation trials in advanced solid tumors—evaluating intermittent dosing (`60 mg PO BID`, 14 days on / 7 days rest) and continuous dosing (`20 mg PO BID` for 28 days)—were both **TERMINATED** early after enrolling 10 patients (`PMID:22547164`).
- **Human Nephrotoxicity**: **All 6 of 6 patients** receiving daily oral doses **`>= 80 mg`** developed unexpected **acute renal failure** (early rises in serum BUN and creatinine) (`PMID:22547164`).
- **Aldehyde Oxidase (AOX) Crystal Nephropathy**: Human and non-human primate hepatic **aldehyde oxidase (AOX)** oxidizes the quinoline ring of SGX523 into **2-quinolinone-SGX523 (M11)** and an N-demethyl analog (M8) (`PMID:20421447`). In monkeys, urinary M11 concentrations reached **~70-fold** those of parent SGX523 while M11 urinary solubility was only **~3%** that of SGX523 (`PMID:20421447`), leading to intratubular and macrophage crystal deposition (`PMID:22547164`). Dog S9 lacked M11 formation and rat S9 produced low levels, explaining why standard two-species preclinical toxicology missed this human risk (`PMID:20421447`). This AOX-dependent human-liver crystal nephropathy was independently reproduced in chimeric humanized-liver mice (`PMID:37806366`).

---

## 4. Human Pharmacokinetics, Exposure & Commercial Status
- **Oral Bioavailability & Exposure**: SGX523 is orally absorbed in humans and non-human primates (monkey oral bioavailability `~39%`, mean plasma `Cmax ~4.8 uM` in Diamond et al., `PMID:20421447`). Human absolute `%F` and steady-state `Cmax` across a therapeutic window were never established because trials were halted at `>= 80 mg/day` (`PMID:22547164`). No safe unbound plasma `Cmax` exists for chronic or intermittent dosing in humans.
- **Physicochemical & Regulatory Status**: MW `359.4 g/mol`, `XLogP 2.4`, 3 rotatable bonds (PubChem CID `24779724`). Clinical development is permanently discontinued (`PMID:22547164`). CAS `1022150-57-7` / `1072116-01-8` is **not FDA-approved or OTC** and is available strictly as a research-use-only chemical probe.

---

## 5. Audit Conclusion
SGX523 is **unsuitable for either `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` aging regimens** and must be **`REJECTED_CLINICAL_SAFETY`** due to irreversible/acute human AOX-mediated obstructive crystal nephropathy (`PMID:22547164`, `PMID:20421447`) combined with lack of validated ROCK2 (`CHEMBL2973`) activity (`PMID:19934279`).