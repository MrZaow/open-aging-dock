# OpenAgingLab Tier 1 Primary Audit: Elopiprazole (`CHEMBL292187`) on 15-PGDH

**Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Fit:** `REJECTED_CLINICAL_SAFETY` (unsuitable for either `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` dosing in aging)

---

## 1. Compound & Target Identity
- **Candidate:** Elopiprazole (`CHEMBL292187`, developmental codes `DU-29894` / `DU29894`, PubChem `CID 208917`, CAS `115464-77-2`), `C23H22FN3O`, MW `375.45 g/mol`, `XLogP 4.3` (`alogp 4.89`), `PSA 35.41 Å²`, `QED 0.5516`, `0` Lipinski violations.
- **Target:** 15-Hydroxyprostaglandin dehydrogenase `[NAD(+)]` (`15-PGDH` / `HPGD`, `CHEMBL1293255`, UniProt `P15428`), a validated aging-associated "gerozyme" that degrades `PGE2`; its age-related upregulation drives muscle stem cell dysfunction and sarcopenia (`PMID:43017731`, `PMID:42706321`, `PMID:42228536`).
- **Commercial / OTC Availability:** **Not approved and not commercially marketed** (`first_approval: None`, `max_phase: 2.0`, `ClinicalTrials.gov: 0` registered trials). Discontinued Phase 2 antipsychotic candidate; available only as a specialty research chemical via CAS `115464-77-2`, with no prescription or OTC human formulation.

---

## 2. Novelty & In Silico Docking / MD Assessment
- **Literature Novelty:** **High structural novelty** for `15-PGDH` (`P15428`). Both pre-fetched PubMed queries and follow-up searches (`elopiprazole` / `DU-29894` / `115464-77-2` + `15-PGDH` / `HPGD`) returned **0 publications** linking elopiprazole to prostaglandin dehydrogenase inhibition.
- **Computational Profile:** Consensus docking score `-10.425 kcal/mol` (`conf1: -10.674`, `conf2: -10.177 kcal/mol`), `max_tanimoto = 0.175`, `17` protein-ligand contacts (`1` polar) involving `NAD302_A`, `GLY184_A`, `LEU139_A`, `ALA140_A`, `MET143_A`, `GLN148_A`, `ILE190_A`, `LEU191_A`, `ILE194_A`, and `MET213_A`. MD classifies it as `STABLE_BINDER` (`RMSD mean = 1.035 Å`, interaction energy `-48.39 kcal/mol`).
- **Experimental Gap:** Zero biochemical `IC50` or `Ki` measurements exist for elopiprazole against `15-PGDH` (`CHEMBL1293255`).

---

## 3. Known ChEMBL Pharmacology & Off-Target Selectivity Risk
ChEMBL bioactivity data (`CHEMBL292187`) show that elopiprazole is an **ultra-potent CNS monoamine receptor ligand**:
- **Dopamine D2 receptor (`CHEMBL217`, `CHEMBL339`):** `Ki = 0.42 nM` (`pChEMBL 9.38`) and `Ki = 0.45 nM` (`pChEMBL 9.35`) — potent antagonist.
- **Serotonin 5-HT1A receptor (`CHEMBL214`):** `Ki = 1.5 nM` (`pChEMBL 8.82`) — agonist.
- **Serotonin 5-HT2 receptor (`CHEMBL2093870`):** `Ki = 120.0 nM` (`pChEMBL 6.92`).
- **Alpha-1 adrenergic receptor (`CHEMBL1907610`):** `Ki = 220.0 nM` (`pChEMBL 6.66`).
- **SARS-CoV-2 (`CHEMBL4303835`):** `EC50 = 1100.0 nM` (`pChEMBL 5.96`).

Because primary D2 (`Ki = 0.42 nM`) and 5-HT1A (`Ki = 1.5 nM`) engagement occurs at sub-nanomolar to low-nanomolar concentrations, any unvalidated micromolar or high-nanomolar `15-PGDH` inhibition would occur orders of magnitude above full CNS receptor saturation.

---

## 4. Human Pharmacokinetics, Dose & Exposure vs. Affinity
- **Human Clinical Dosing (`PMID:7756102`):** Evaluated in a randomized, double-blind, 6-way crossover study in 19 healthy male volunteers at single oral doses of **`3 mg` and `10 mg` DU 29894** (elopiprazole) versus `3 mg` haloperidol, `400 mg` sulpiride, `1 mg` flesinoxan, and placebo.
- **Oral Bioavailability (`%F`) & Unbound `Cmax`:** Quantitative human absolute oral bioavailability (`%F`) and numerical unbound `Cmax` values were never published in open-access literature prior to Phase 2 discontinuation (plasma concentrations were sampled at 2, 3, 4, and 24 h in `PMID:7756102`).
- **Exposure Interpretation:** Despite missing numeric `%F`/`Cmax`, oral doses of `3–10 mg` produced immediate central pharmacodynamic effects equivalent to or exceeding `3 mg` haloperidol, demonstrating oral absorption and CNS penetration at low-milligram doses where unbound brain/plasma levels engage `0.42–1.5 nM` targets. Pushing doses higher to achieve hypothetical `15-PGDH` inhibition is clinically untenable.

---

## 5. Clinical Safety & Toxicity Assessment
1. **Verified Human Neuro-Endocrine & Thermoregulatory Toxicity (`PMID:7756102`):**
   - **Severe Hyperprolactinemia:** Both `3 mg` and `10 mg` oral elopiprazole caused statistically significant plasma prolactin elevations; `3 mg` matched `3 mg` haloperidol, while `10 mg` produced a **significantly larger prolactin surge than haloperidol**. Chronic prolactin elevation drives hypogonadism, bone mineral loss, and endocrine dysfunction—antithetical to geroprotection.
   - **HPA-Axis Activation & Hypothermia:** The `10 mg` oral dose significantly elevated plasma **ACTH, cortisol, and growth hormone** and induced a **statistically significant decrease in core body temperature (hypothermia)**, consistent with potent central `5-HT1A` agonism.
2. **Class & Structural Liabilities:** Sub-nanomolar `D2` antagonism (`Ki = 0.42 nM`) carries inherent risk of extrapyramidal symptoms (EPS), akathisia, sedation, and tardive dyskinesia; `alpha-1` blockade (`Ki = 220 nM`) adds orthostatic hypotension risk; and the lipophilic basic phenylpiperazine scaffold (`alogp 4.89`) warrants hERG/QT scrutiny (no dedicated hERG `IC50` or DILI dataset is publicly archived).

---

## 6. Conclusion & Regimen Classification
- **Classification:** **`REJECTED_CLINICAL_SAFETY`** (not suitable for `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY`).
- **Rationale:** Although elopiprazole (`CHEMBL292187`, CAS `115464-77-2`) is novel for `15-PGDH` (`P15428`) and shows stable in silico binding (`-10.425 kcal/mol`, MD RMSD `1.035 Å`), it is an unapproved, discontinued Phase 2 antipsychotic with sub-nanomolar D2 (`Ki = 0.42 nM`) and 5-HT1A (`Ki = 1.5 nM`) activity that already induces haloperidol-like or greater hyperprolactinemia, cortisol/ACTH surges, and hypothermia in healthy humans at `3–10 mg` oral doses (`PMID:7756102`).