<!-- task_key=pk_cmax_audit:15pgdh_AI_PERI_08 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Tier 10 Clinical PK Audit — `15pgdh_AI_PERI_08` (`AI_PERI_08`)

## 1. Candidate Identity & Physicochemical Profile
- **Candidate ID / Name**: `15pgdh_AI_PERI_08` — `AI_PERI_08` (*alkyne-free hydroxyindole-amide + para-COOH*)
- **Target**: 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`)
- **Development Phase**: `AI De Novo` (`consensus_kcal = -10.974`, `md_verdict = STABLE_BINDER`)
- **SMILES**: `O=C(O)c1ccc(CC2CCN(C(=O)c3cc4c(O)cccc4[nH]3)CC2)cc1`
- **Calculated Structure Properties** (from SMILES):
  - **Formula / MW**: `C22H22N2O4` / `378.43 g/mol`
  - **Topological PSA (TPSA)**: `93.63 Å²` | **HBD**: `3` (`-COOH`, phenolic `-OH`, indole `NH`) | **HBA**: `4`
- **Database Verification**:
  - **PubChem**: Not found (`HTTP 404` / `CID: 0`)
  - **ChEMBL**: `0` exact structural matches
  - **PubMed**: `0` novelty hits for `AI_PERI_08`
  - **ClinicalTrials.gov**: `0` trials for `AI_PERI_08`

---

## 2. Human Dosing Regimen, Oral Bioavailability (%F), and Plasma PK
Because `AI_PERI_08` is an **AI de novo** small molecule with no FDA/EMA label, no preclinical PK publications, and no clinical trial records:
- **Typical Human Oral / Clinical Regimen**: **None established (N/A)**.
- **Oral Bioavailability (`%F`)**: **Unmeasured / unknown**. While MW (`378.43 g/mol`) and HBD/HBA satisfy Rule-of-5 thresholds, the **para-benzoic acid (`para-COOH`)** moiety is >99% ionized (anionic carboxylate) at intestinal/physiological pH (`7.4`), which typically limits passive transcellular permeability (`Caco-2` / `PAMPA`) and introduces potential organic anion transporter (`OAT`/`OATP`/`MRP`) dependence as well as Phase II conjugation liabilities (phenolic glucuronidation and benzoic acid acyl-glucuronidation).
- **Peak Plasma `Cmax` (Total & Unbound) and `t1/2`**: **Unmeasured (N/A — 0 verified human exposure)**. Aromatic carboxylic acids paired with lipophilic bicyclic scaffolds commonly exhibit high serum albumin binding (low unbound fraction `fu`), meaning any future total `Cmax` would require equilibrium-dialysis `fu` correction to estimate active `Cmax,u`.
- **BBB Penetration**: **Expected minimal / peripherally restricted** (unmeasured in vivo). The anionic `para-COOH` carboxylate at pH 7.4 combined with `TPSA = 93.63 Å²` and `3 HBDs` strongly restricts passive blood–brain barrier permeation, consistent with the `AI_PERI_08` peripheral-restriction design. Peripheral restriction is acceptable for peripheral muscle/tissue aging targets (e.g., sarcopenia), but precludes CNS 15-PGDH engagement (e.g., neuroprotection as explored in PMID `42398271`).

---

## 3. Potency vs. Exposure Comparison & ClinicalTrials.gov Landscape
- **Potency vs. Unbound `Cmax`**: `AI_PERI_08` has only computational docking (`-10.974 kcal/mol`) and MD (`STABLE_BINDER`) evidence; **biochemical 15-PGDH `IC50`/`Ki` and cellular `PGE2` `EC50` are unmeasured**. Benchmark tool inhibitor `SW033291` exhibits sub-nanomolar affinity (`Ki ≈ 0.1 nM`), but without both an experimentally verified human `Cmax,u` and wet-lab `IC50`, a `Cmax,u / IC50 >= 1` chronic therapeutic margin cannot be established.
- **ClinicalTrials.gov & Literature Benchmarks (15-PGDH Target Class)**:
  - **`NCT07613684`** (*Phase 1, Completed*): Oral **MF-300** (Epirium Bio) SAD/MAD in healthy volunteers (75–800 mg single, 75–200 mg QD × 5 days; published clinical disclosures report `Tmax` ~1.17–2.58 h and `t1/2` ~12.2–15.9 h supporting once-daily oral dosing, with dose-dependent urinary `PGE2` increases).
  - **`NCT07921420`** (*Phase 2, Not Yet Recruiting*): Oral **MF-300** for *Age-Related Sarcopenia* in elderly adults (`Sarcopenia in Elderly`).
  - **`NCT07751263`** (*Not Yet Recruiting*): Observational study of `15-PGDH` in osteoarthritis and ankylosing spondylitis.
  - **`NCT04913519`, `NCT05244980`, `NCT05802173`** (*Phase 1/2, Completed*): Topical **TDM-105795** in androgenetic alopecia (minimal-to-no systemic exposure).
  - **PubMed Context**: Aging/musculoskeletal reviews and preclinical studies (`PMID 43176735`, `PMID 43017731`, `PMID 42398271`) validate `15-PGDH` inhibition as a geroscience/sarcopenia target, while highlighting that `AI_PERI_08` itself remains pre-experimental.

---

## 4. Audit Verdict & Required De-Risking
- **Verdict**: **`PK_LOW_EXPOSURE`**
- **Rationale**: `AI_PERI_08` is an uncharacterized AI de novo compound with **zero verified human systemic or unbound `Cmax`**, unmeasured `%F` and `fu`, unmeasured biochemical `IC50`, and structural features (`para-COOH`, `TPSA 93.63 Å²`) imparting low predicted BBB penetration and potential permeability/glucuronidation constraints.
- **Next Gate**: Measure recombinant 15-PGDH `IC50`, human plasma `fu`, hepatocyte `CLint` (including acyl-glucuronide formation), `Caco-2` permeability, and rodent oral PK (`%F`, `Cmax,u`) before chronic human exposure modeling.