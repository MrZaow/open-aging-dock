<!-- task_key=pk_cmax_audit:nnmt_BROAD_04483 | type=pk_cmax_audit | verdict=PK_PULSE_ONLY | by=@MrZaow (gemini-flash) -->

# Tier 10 Clinical Pharmacokinetics Audit: Triflusal (`BROAD_04483`) vs. NNMT

## 1. Candidate & Target Summary
- **Candidate:** Triflusal (`BROAD_04483`, CAS `322-79-2`, PubChem CID `9458`, ChEMBL `CHEMBL1332032`, MW `248.15 g/mol`, XLogP `2.1`, SMILES `CC(=O)Oc1cc(C(F)(F)F)ccc1C(=O)O`)
- **Regulatory / Clinical Status:** Launched antiplatelet agent (approved in Europe, Asia, and Latin America as Disgren/Aflen/Tecnosal/Triflux; not FDA-approved in the US; PMID `16620146`, ChEMBL max phase `3.0`).
- **Target & Computational Prior:** Nicotinamide N-methyltransferase (`NNMT`), consensus docking `-9.5 kcal/mol` (`STABLE_BINDER`).
- **Verdict:** **`PK_PULSE_ONLY`**

---

## 2. Human Dosing, Bioavailability (`%F`), and Metabolism
- **Typical Clinical Oral Regimen:** `300–900 mg/day` orally, most commonly `600 mg/day` (e.g., `600 mg QD` or `300 mg BID`) for secondary stroke/cardiovascular prevention, with loading/ascending doses up to `900 mg` (PMIDs `24105106`, `22098139`, `20184225`, `15711832`).
- **Oral Bioavailability (`%F`):** **`83%–100%`** absorbed in the small intestine, with bioequivalent systemic HTB exposure between capsule and oral solution formulations (PubChem CID `9458`; PMID `20184225`).
- **Prodrug Biotransformation:** Triflusal is rapidly deacetylated in vivo (first-pass/plasma esterases) into its major active metabolite **HTB** (`2-hydroxy-4-trifluoromethylbenzoic acid`, MW `206.12 g/mol`). Parent triflusal is cleared rapidly (`t1/2 = 0.5 ± 0.1 h`, PubChem; `0.35–0.65 h`, PMID `24105106`) and is depleted from plasma within hours with minimal repeated-dose accumulation, whereas HTB has a long half-life (`t1/2 = 34.3 ± 5.3 h`, PubChem; `52.5–65.57 h`, PMID `24105106`) and accumulates to steady state.
- **Plasma Protein Binding:** **`99%`** (`fu = 0.01`) for both triflusal and HTB (primarily to human serum albumin site I; PubChem CID `9458`, PMID `27621705`, `19462393`).

---

## 3. Human Peak Plasma `Cmax` (Total & Unbound) and BBB Penetration

| Species (MW) | Oral Regimen & Condition | Total `Cmax` | Unbound `Cmax` (`fu = 0.01`) | `Tmax` / `t1/2` | Source |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Triflusal** (`248.15`) | `900 mg` single dose, fasted | `13.96 µg/mL` (`56.26 µM`) | **`0.563 µM` (`563 nM`)** | `Tmax ~0.55–0.92 h`; `t1/2 ~0.5 h` | PMID `25546165`, `24105106` |
| **Triflusal** (`248.15`) | `900 mg` single dose, fed (high-fat) | `9.546 µg/mL` (`38.47 µM`) | **`0.385 µM` (`385 nM`)** | Delayed/lower `Cmax` with food | PMID `25546165` |
| **Triflusal** (`248.15`) | `900 mg` reference | `11.6 µg/mL` (`46.75 µM`) | **`0.468 µM` (`468 nM`)** | `Tmax 0.88 h`; `Vd 34 L` | PubChem CID `9458` |
| **Triflusal** (`248.15`) | `300–600 mg` single dose | ~dose-proportional (`~13–43 µM`) | **`~130–430 nM`** *(proportional)* | `t1/2 0.35–0.65 h` | PMID `24105106` |
| **HTB** (`206.12`) | `600 mg` single dose (capsules/sol.) | `88.61–91.24 µg/mL` (`429.9–442.7 µM`) | **`4.30–4.43 µM` (`4,299–4,427 nM`)** | `t1/2 ~34–66 h` | PMID `20184225`, `24105106` |
| **HTB** (`206.12`) | `900 mg` single dose, fasted | `110.2 µg/mL` (`534.6 µM`) | **`5.35 µM` (`5,346 nM`)** | `Tmax ~2.4–5.0 h`; `t1/2 ~34–66 h` | PMID `25546165`, `24105106` |

- **BBB / CNS Penetration:** In healthy volunteers receiving `600 mg QD` for 14 days (PMID `15711832`), population PK modeling demonstrated CSF penetration of **HTB** with a **CSF-to-plasma partition coefficient of `0.002`** and slow equilibration (`ke0 = 0.059 h^-1`). Measured CSF HTB concentrations were **`0.011–0.341 µg/mL` (`53–1,654 nM` total CSF)**, consistent with passive equilibration of the ~`1%` unbound plasma fraction across the blood-CSF barrier into low-protein CSF. Intact parent triflusal CSF exposure is uncharacterized due to rapid systemic hydrolysis.

---

## 4. Target Potency Comparison, Clinical Trials & Safety
- **Exposure vs. Predicted Potency:** No experimental NNMT enzymatic `IC50` exists for triflusal or HTB in PubMed or ChEMBL (`CHEMBL1332032`). Against a plausible screening potency window for a `-9.5 kcal/mol` small-molecule docking hit (`~0.1–5 µM`), **parent triflusal** reaches **`0.38–0.56 µM` unbound `Cmax`** at `900 mg` (`~0.13–0.43 µM` at `300–600 mg`), which overlaps the sub-micromolar boundary **only transiently** (`t1/2 ≈ 0.5 h`, cleared within ~4 h). Conversely, **HTB** achieves sustained **`4.3–5.3 µM` unbound plasma `Cmax`** and **`53–1,654 nM` CSF exposure** with chronic accumulation, but lacks the acetyl ester moiety present in the docked/MD-validated triflusal structure.
- **Aging / Metabolic / CNS Clinical Trials (ClinicalTrials.gov, `5` trials):**
  - `NCT00162799` (Phase 2, Completed): *Efficacy Pilot Study of Triflusal in the Attenuation of Insulin Resistance in Human Obesity* — directly relevant to NNMT's metabolic/adipose insulin-sensitivity biology.
  - `NCT02904109` (Phase 2, Completed): *Influence of Triflusal on Cognitive Functions in Subjects Under Chronic Stress*.
  - `NCT01174693` & `NCT01612273` (Phase 4, Completed): secondary stroke prevention and peripheral microcirculation dysfunction; `NCT03243409` (Unknown): perioperative shoulder arthroplasty complications.
  - Preclinical CNS support: reduced ischemia-induced neuroinflammation in `APP23` Alzheimer's mice (PMID `20934412`).
- **Safety Profile:** Better hemorrhagic tolerability than aspirin (PMIDs `16620146`, `9617597`, `33756460`), with mild-to-moderate GI/headache AEs (PMID `20184225`) and known risk of **HTB-mediated photoallergy** via UV-induced covalent lysine adduct formation (PMIDs `27621705`, `19462393`, `11367565`), plus baseline antiplatelet bleeding precautions in chronic non-vascular use.

---

## 5. Final Verdict: `PK_PULSE_ONLY`
Parent **triflusal** achieves high oral bioavailability (`83%–100%`) and reaches **`385–563 nM` unbound plasma `Cmax`** at `900 mg`, but its **`~0.5 h` half-life** prevents sustained 24-hour target coverage of the parent ester (**`PK_PULSE_ONLY`**). Chronic low-micromolar systemic (`4.3–5.3 µM` unbound) and CNS (`53–1,654 nM` CSF) exposure is driven entirely by the deacetylated metabolite **HTB**. **Next experimental gate:** test both **parent triflusal** and **HTB** side-by-side in an in vitro human NNMT enzymatic `IC50` assay to determine whether HTB retains sub-micromolar NNMT inhibition (which would upgrade translational reachability to `PK_REACHABLE_CHRONIC`).