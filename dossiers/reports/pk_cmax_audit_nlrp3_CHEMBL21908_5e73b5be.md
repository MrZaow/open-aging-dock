<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL21908 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Clinical Pharmacokinetics Audit: `CHEMBL21908` (`nlrp3_CHEMBL21908`)

**Verdict:** `PK_LOW_EXPOSURE`  
**Target:** NACHT, LRR and PYD domains-containing protein 3 (`nlrp3`)  
**In Silico Screening Context:** Consensus docking score `-9.509 kcal/mol` (`STABLE_BINDER`); phase `Catalog`.

---

## 1. Identity & Regulatory / Clinical Status

- **ChEMBL ID:** `CHEMBL21908` (`max_phase: null`, `dosed_ingredient: false`, `first_approval: null`, `black_box_warning: 0`)
- **PubChem CID:** `10090114`
- **InChIKey:** `BXQNKIDKQSPDNB-UHFFFAOYSA-N`
- **Chemical Name:** `4-methyl-4-[3-(1-methyl-2-oxo-1,2-dihydroquinolin-6-ylmethoxy)phenyl]tetrahydropyran` (also `1-methyl-6-[3-(4-methyl-tetrahydro-pyran-4-yl)-phenoxymethyl]-1H-quinolin-2-one`)
- **SMILES:** `Cn1c(=O)ccc2cc(COc3cccc(C4(C)CCOCC4)c3)ccc21`
- **Formula / MW:** `C23H25NO3` / `363.46 Da`
- **FDA / EMA Regulatory Status:** **No FDA or EMA label exists.** `CHEMBL21908` is a preclinical catalog SAR compound (`23b`, the methyl-substituted tetrahydropyran analogue in the achiral tetrahydropyran 5-lipoxygenase inhibitor series reported by Lambert-van der Brempt et al., *J Med Chem* 1994;37(1):113–124, `CHEMBL1127840`, PMID `8289184`, DOI `10.1021/jm00027a014`; distinct from the clinical methoxytetrahydropyran analogue `ZD-2138` mentioned in the same publication).

---

## 2. Human Pharmacokinetic Parameters

| PK Parameter | Verified Human Value | Evidence Source / Notes |
| :--- | :--- | :--- |
| **Oral Dosing Regimen** | None / Not established | No clinical or OTC use (`dosed_ingredient: false`) |
| **Oral Bioavailability (`%F`)** | Unknown / Not reported | No human PK studies (`pubmed_pk_safety: []`) |
| **Plasma Protein Binding (`fu`)** | Unknown / Not reported | No human plasma protein binding data available |
| **Total Plasma `Cmax`** | Unknown / Unverified | No human PK measurements |
| **Unbound Plasma `Cmax`** | Unknown / Unverified | Cannot be calculated without human `Cmax` and `fu` |
| **Elimination Half-Life (`t1/2`)** | Unknown / Not reported | No human or verified preclinical PK data retrieved |
| **BBB Penetration** | Unknown / Not reported | No experimental BBB/CSF data; physicochemical properties: MW `363.46`, ALogP `4.19` (`XLogP 3.9`), PSA `40.46 Å²`, HBD `0`, HBA `4`, RTB `4`, QED `0.70`, 0 Ro5 violations |

---

## 3. Potency Comparison vs. Unbound Human `Cmax`

- **NLRP3 Experimental Potency:** **None reported** in ChEMBL for `CHEMBL21908` (`chembl_total_nM_records: 1` total).
- **Known Experimental Activity:** `IC50 = 440.0 nM` (`pChEMBL = 6.36`) for inhibition of human `Polyunsaturated fatty acid 5-lipoxygenase` (`CHEMBL215`) in a human whole blood assay (`CHEMBL618007`, `activity_id: 250733`, PMID `8289184`).
- **PK/PD Margin Assessment:** Because `CHEMBL21908` has **no established human dose, oral bioavailability (`%F`), `fu`, or plasma `Cmax`**, human unbound exposure is unverified (effectively `0 nM` clinically established) and cannot be demonstrated to achieve either its `440.0 nM` 5-LOX whole-blood `IC50` or any plausible sub-micromolar NLRP3 target inhibition threshold.

---

## 4. ClinicalTrials.gov Check (Aging & Age-Related Indications)

- **Registered Trials:** **0 trials** (`clinical_trials_count: 0` in pre-fetched evidence; confirmed `0` studies returned by ClinicalTrials.gov API v2 query for `CHEMBL21908` or `BXQNKIDKQSPDNB`).
- **Aging / Age-Related NCT IDs:** None.

---

## 5. Audit Conclusion

**Verdict: `PK_LOW_EXPOSURE`**  
`CHEMBL21908` (`CID 10090114`) is an unapproved, preclinical medicinal-chemistry SAR analogue (`1994 J Med Chem`, PMID `8289184`) with no FDA/EMA label, zero ClinicalTrials.gov entries, and no human pharmacokinetic data (`dose`, `%F`, `fu`, `Cmax`, `t1/2`, or BBB penetration). Without any demonstrated human systemic exposure or clinical development history, it fails clinical PK reachability for NLRP3 repurposing (`PK_LOW_EXPOSURE`). Advancement would require de novo preclinical ADME/PK, hERG/safety pharmacology, and IND-enabling toxicology rather than clinical repurposing.