# OpenAgingLab Tier 1 Primary Audit: Fenoverine vs. NLRP3

## Executive Summary & Regimen Classification
- **Verdict / Regimen Fit:** `REJECTED_CLINICAL_SAFETY` (unsuitable for both `CHRONIC_DAILY_CANDIDATE` and `INTERMITTENT_PULSE_ONLY` geroprotective regimens).
- **Target:** NACHT, LRR and PYD domains-containing protein 3 (`NLRP3`, `CHEMBL1741208`, UniProt `Q96P20`).
- **Candidate:** Fenoverine (`BROAD_01775`, `CHEMBL1512949`, PubChem CID `72098`, CAS `37561-27-6`), a launched phenothiazine-piperazine spasmolytic (`Spasmopriv`).
- **Rationale:** Despite strong in silico binding and structural novelty (`consensus_kcal = -9.731 kcal/mol`, `STABLE_BINDER` at `2.02 Å` mean RMSD, `max_tanimoto = 0.1622`) with zero prior PubMed link to NLRP3, fenoverine carries an unacceptable risk of **acute, potentially fatal rhabdomyolysis and acute renal failure** (`PMID:32334639`, `PMID:16252617`, `PMID:8906430`), lacks published human `%F` and unbound `Cmax` data, and is contraindicated in hepatic impairment and older adults with subclinical mitochondrial/oxidative muscle vulnerabilities.

---

## 1. Computational Hit Profile & PubMed Novelty
- **Docking & MD Stability:** Consensus score `-9.731 kcal/mol` (`conf1 = -10.04`, `conf2 = -9.422 kcal/mol`); `10` pocket contacts (`1` polar) across `ALA227_A, ALA228_A, ARG578_A, ASP662_A, GLU629_A, ILE411_A, ILE574_A, MET661_A, PHE410_A, PHE575_A` (canonical NLRP3 NACHT allosteric pocket). MD confirms `STABLE_BINDER` (`mean RMSD = 2.02 Å`, `interaction energy = -39.06 kcal/mol`).
- **Structural & Literature Novelty:** `max_tanimoto = 0.1622` vs. known NLRP3 ligands. PubMed queries for `fenoverine AND (NLRP3 OR inflammasome)` returned `0` publications, confirming novelty for direct NLRP3 binding. Indirectly, fenoverine inhibits intracellular Ca2+ influx and release (`PMID:2743871`), and Ca2+ mobilization is an upstream trigger of inflammasome assembly.

---

## 2. ChEMBL Pharmacology & Off-Target Profile
- **Compound Record:** `CHEMBL1512949` (`max_phase = 3.0` in ChEMBL; Phase 4 IBS trial `NCT01507922` completed). No curated mechanism entries in ChEMBL; functionally acts as a non-anticholinergic calcium-modulating smooth muscle relaxant (`PMID:2743871`, `PMID:7576832`).
- **Bioactivity Hits (No NLRP3 Data):** Only weak micromolar HTS potencies are recorded in ChEMBL (`CHEMBL1201862`, `CHEMBL4651402`):
  - Histone-lysine N-methyltransferase `EHMT2` (`CHEMBL6032`): potency `1584.9 nM` (~`1.58 µM`)
  - `PMP22` (`CHEMBL2007624`): `12817.8 nM` (~`12.8 µM`)
  - `TDP1` (`CHEMBL1075138`): `21136.0 nM`; `USP1` (`CHEMBL1795087`): `56234.1 nM`
  - `SARS-CoV-2` (`CHEMBL4303835`): `IC50 > 20000.0 nM`
- **hERG / NLRP3 Assay Gap:** No hERG `IC50` or `NLRP3` (`CHEMBL1741208`) `IC50`/`Ki` values exist in ChEMBL.

---

## 3. Pharmacokinetics, Clinical Dose & Target Exposure
- **Physicochemical Profile:** `MW = 459.6 Da`, `XLogP = 4.2`, `4` rotatable bonds, `QED = 0.5777`. Practically insoluble in water, prompting gastroretentive sustained-release formulation research (`PMID:20228043`).
- **Clinical Dosing & Regulatory Status:** Standard adult IBS/spasmolytic oral dosing is `100 mg` TID (`300 mg/day`, evaluated over `8 weeks` in `PMID:24262593`, and `20 days` in `PMID:1630696`) or `200 mg` BID (`400 mg/day`), capped for short-term use (`<= 6 weeks`). Not US FDA-approved; marketed regionally (e.g., South Korea; historically `Spasmopriv` in France). CAS `37561-27-6` verified via PubChem (`CID 72098`).
- **Human PK Gap (%F & Unbound Cmax):** Absolute oral bioavailability (`%F`), plasma protein binding (`fu`), and standardized unbound human `Cmax` at `100 mg` TID are not established in peer-reviewed PK literature (analytical assay ranges span `10–1000 ng/mL` in human plasma, with ~`800 ng/mL` total plasma noted only after a single `500 mg` dose—~`1.74 µM` total before protein binding). Without verified `%F` and `fu`, therapeutic unbound exposure in the NLRP3 pocket cannot be assured.

---

## 4. Clinical Safety Assessment (Disqualifying Toxicity)
- **Severe Rhabdomyolysis & Mortality:** In a 16-year South Korean cohort (`1999–2014`, `n = 8,257` fenoverine prescriptions; `PMID:32334639`), hospitalized rhabdomyolysis occurred in **0.27%** (`22/8257`) overall and surged to **2.03%** (`19` cases) in patients with liver cirrhosis vs. **0.04%** (`3` cases) without cirrhosis (`p < 0.001`). Seven patients developed acute renal failure (`ARF`) and **4 patients died** (`18.2%` case fatality, associated with oliguric ARF `p = 0.005` and severe cirrhosis `p = 0.017`).
- **Acute Onset in Older Adults Without Liver Disease:** Myalgia is a common adverse effect, and acute rhabdomyolysis with proximal weakness and markedly elevated CK occurred within **4 days** of therapy in a `77-year-old` patient with no prior liver disease (`PMID:16252617`; see also `PMID:7576832`, `PMID:1299995`).
- **Mitochondrial / Muscular Cytolysis Mechanism:** Muscle biopsy and `31P`-NMR testing of `7` patients with fenoverine-induced rhabdomyolysis (`n = 6`) or myalgia (`n = 1`) revealed underlying myopathies in `100%` (`7/7`)—including mitochondrial myopathy, lipid storage myopathy, malignant hyperthermia susceptibility, and oxidative metabolism disorders (`PMID:8906430`). Unmasking subclinical mitochondrial/muscle fragility is an unacceptable liability in aging cohorts.

---

## 5. Final Recommendation
Classify as **`REJECTED_CLINICAL_SAFETY`**. Do not advance fenoverine for chronic or pulse NLRP3 repurposing; prioritize safer scaffolds targeting the same `NLRP3` (`Q96P20`) NACHT pocket without myotoxic phenothiazine-piperazine liabilities.