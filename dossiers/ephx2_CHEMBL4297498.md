# Tier 1 Primary Audit: SSR-150106 (`CHEMBL4297498`) vs. Soluble Epoxide Hydrolase (`EPHX2` / `CHEMBL2409`)

## 1. Executive Summary & Verdict
- **Verdict:** `UNCERTAIN_NEEDS_DATA` (high off-target promiscuity risk; critical PK, safety, and target-engagement gaps)
- **Regimen Fit:** `REJECTED_CLINICAL_SAFETY` *(tentative)* — neither `CHRONIC_DAILY_CANDIDATE` nor `INTERMITTENT_PULSE_ONLY` is currently supportable. Although Phase 2 trial `NCT00545454` completed without posted adverse-event terminations, SSR-150106 is an unapproved, discontinued Sanofi CCR2/anti-inflammatory candidate ranked among the top 20 most promiscuous ToxCast compounds (`13` sub-micromolar `AC50` values ≤ 1 µM) with zero disclosed human oral `%F`/`Cmax` or Phase 2 safety outcomes.
- **Target Novelty:** **High computational novelty, unvalidated.** No published literature or ChEMBL bioactivity links SSR-150106 to `EPHX2` (UniProt `P34913`) or aging.

---

## 2. Candidate & Target Profile
| Parameter | Verified Value |
| :--- | :--- |
| **Compound** | SSR-150106 (`SSR150106`, `SSR150106XB`), `CHEMBL4297498`, PubChem CID `9842945` |
| **CAS / Registry** | `335267-09-9` (free base), UNII `5WX0OAF07I`, EPA CompTox `DTXSID1047362` |
| **Physicochemical** | MW `382.4` Da, `XLogP = 5.2`, 4 rotatable bonds, `QED = 0.5851` |
| **Target** | Soluble epoxide hydrolase (`sEH` / `EPHX2`), `CHEMBL2409`, UniProt `P34913` |
| **Docking Score** | Consensus `-11.087 kcal/mol` (`conf1`: `-10.825`, `conf2`: `-11.348`); `max_tanimoto = 0.1444` |
| **Pocket Contacts** | 10 contacts (2 polar): `ASP335_A`, `TYR383_A`, `TYR466_A`, `GLN384_A`, `MET339_A`, `TRP336_A`, `TRP525_A`, `LEU408_A`, `LEU499_A`, `VAL498_A` |
| **MD Validation** | Not performed (`md_verdict = null`) |

While docking places SSR-150106 into the canonical catalytic triad/pocket region (`ASP335`, `TYR383`, `TYR466`) with low structural similarity to known `EPHX2` ligands (`max_tanimoto = 0.1444`), there are **`0` nM `IC50`/`Ki` records** for `CHEMBL4297498` in ChEMBL (either against `CHEMBL2409` or any other target), and no MD stability verification.

---

## 3. Literature Novelty & Known Pharmacology
- **EPHX2 / Aging Novelty:** Europe PMC searches returned **0 publications** connecting `SSR150106` (or `CAS 335267-09-9`) to `EPHX2`, epoxide hydrolase, or aging/longevity.
- **Known Primary Pharmacology:** Developed by Sanofi-Aventis, SSR-150106 is documented in peer-reviewed literature as a **CCR2 chemokine receptor antagonist** (`PMID:36110847` / `PMC9470149`) and systemic anti-inflammatory agent modulating TNF-α / acute-phase signaling in rheumatoid arthritis (`PMID:27282753` / `PMC4906396`).
- **Clinical History (`NCT00545454`):** Completed Phase 2 randomized double-blind trial (*ACCORD-RA*, Oct 2007–Jun 2008, `N = 79` adults aged 18–75 with active rheumatoid arthritis). Arms tested **90 µg (`0.09 mg`) oral solution** once daily (`QD`) or every other day (`OEQD`) vs. placebo for 4 weeks, measuring CRP, SAA, IL-6, ACR response, and trough plasma levels of parent drug and its first metabolite. **No study results were ever posted (`has_results: False`)**, and clinical development was discontinued without Phase 3 advancement.

---

## 4. Pharmacokinetics, Oral Bioavailability & Exposure vs. Affinity
- **Oral Route Confirmed, Quantitative PK Missing:** Oral dosing as an aqueous/salt solution (`90 µg`) was used in `NCT00545454`, confirming oral administration, and tracking of a `"first metabolite"` indicates hepatic/first-pass metabolism. However, **human oral bioavailability (`%F`), `Cmax`, `AUC`, `t1/2`, and plasma protein binding (`fu`) are undisclosed** in public databases and peer-reviewed literature.
- **Cmax vs. Affinity Feasibility:** At `90 µg` (`0.235 µmol` total oral dose) coupled with high lipophilicity (`XLogP = 5.2`, predicting high plasma protein binding and low unbound fraction `fu`), systemic unbound `Cmax` is unknown and plausibly sub-nanomolar to low nanomolar. Because no experimental `EPHX2` `IC50` or `Ki` exists (`0` ChEMBL records), therapeutic exposure margin (`Cmax,u / IC50`) cannot be established.

---

## 5. Safety, Off-Target Promiscuity & Commercial Status
- **Severe ToxCast Polypharmacology Liability (`PMID:23611293` / `PMC3685188`):** In EPA ToxCast profiling of 976 chemicals across 331 enzymatic and receptor signaling assays, **SSR-150106 ranked #16 most promiscuous overall**, showing **62 active `AC50` values**, including **41 `AC50`s ≤ 10 µM** and **13 `AC50`s ≤ 1 µM**. Notably, it clustered with known cationic amphiphilic / membrane-active drugs with clinical organ/cardiac toxicities (**amiodarone hydrochloride**, **chlorpromazine hydrochloride**, **pentamidine isethionate**, and **didecyldimethylammonium chloride**).
- **Additional Toxicology Screening:** `SSR150106` is indexed in ToxCast panels evaluating mitochondrial respiration (`PMID:32374859`) and H295R steroidogenesis (`PMID:31676319`), and carries a tertiary amine/aryl-tetrahydropyridine-isoquinoline motif (`XLogP = 5.2`) characteristic of `hERG` and phospholipidosis risk, though explicit `hERG` `IC50` and DILI outcomes are absent from ChEMBL and `NCT00545454`.
- **Immunosuppression Risk:** Chronic CCR2 / inflammatory cytokine suppression is counterproductive or hazardous in elderly cohorts if sustained daily without clear geroprotective benefit.
- **Commercial / OTC Availability:** **Not approved and not commercially available as a medicine or OTC supplement.** Exists strictly as a discontinued investigational compound / research screening chemical (`CAS 335267-09-9`).

---

## 6. Recommended Next Steps (Before Any Advancement)
1. Run MD simulation on the `EPHX2` (`P34913`) complex (`-11.087 kcal/mol`) and test biochemical recombinant `EPHX2` `IC50`/`Ki` (`nM`) alongside `hERG` patch-clamp and mitochondrial toxicity `IC50` assays.
2. Retrieve exact ToxCast `AC50` targets (`DTXSID1047362`) to determine whether the 13 sub-µM hits (`PMID:23611293`) reflect cytotoxicity, GPCR off-targets, or CYP inhibition.
3. Without disclosed human PK (`%F`, unbound `Cmax`) and `NCT00545454` clinical safety tables, this discontinued scaffold should not be prioritized for chronic geroprotective repurposing.