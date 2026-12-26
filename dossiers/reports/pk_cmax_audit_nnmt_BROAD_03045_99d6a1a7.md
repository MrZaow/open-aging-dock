<!-- task_key=pk_cmax_audit:nnmt_BROAD_03045 | type=pk_cmax_audit | verdict=PK_PULSE_ONLY | by=@MrZaow (gemini-flash) -->

# Clinical Pharmacokinetics Audit: Nitroxoline (`nnmt_BROAD_03045`)

## 1. Candidate & Target Summary
- **Compound:** Nitroxoline (`5-nitro-8-hydroxyquinoline` / `8-hydroxy-5-nitroquinoline`), `BROAD_03045`, ChEMBL `CHEMBL1454910` (Max Phase 4), PubChem CID `19910`, CAS `4008-48-4`
- **Physicochemical Properties:** MW `190.16 g/mol`, `XLogP = 2.1`, `RotatableBondCount = 0`, SMILES `O=[N+]([O-])c1ccc(O)c2ncccc12`
- **Target:** Nicotinamide N-methyltransferase (NNMT) — Consensus docking `-8.623 kcal/mol` (`STABLE_BINDER`)
- **Audit Verdict:** `PK_PULSE_ONLY`

---

## 2. Human Dosing, Oral Bioavailability (%F), and PK Parameters

Nitroxoline is an oral quinoline-derived urinary antibacterial approved in Germany and several European countries (*Nitroxolin forte* 250 mg capsules; not FDA-approved in the US) for acute and recurrent lower urinary tract infections (UTIs) ([PMID:30184207](https://pubmed.ncbi.nlm.nih.gov/30184207/), [PMID:39345309](https://pubmed.ncbi.nlm.nih.gov/39345309/)). Because it was originally marketed in 1962 prior to modern regulatory filing standards, contemporary FDA/EMA-grade PK data remain incomplete ([PMID:30184207](https://pubmed.ncbi.nlm.nih.gov/30184207/)).

| PK Parameter | Verified Human Value / Range | Evidence & Caveats |
| :--- | :--- | :--- |
| **Standard Oral Dose** | **250 mg TID** (750 mg/day; also 200 mg TID in older PK studies) | Acute UTI course typically 5–10 days ([PMID:3309832](https://pubmed.ncbi.nlm.nih.gov/3309832/), [PMID:39345309](https://pubmed.ncbi.nlm.nih.gov/39345309/)) |
| **Oral Bioavailability (%F)** | **Rapid & high GI absorption (~85–100% absorbed)**; low systemic unconjugated %F due to first-pass conjugation | 50–60% of a 250 mg oral dose is recovered in 24 h urine (98–99% as sulfate/glucuronide conjugates; 1–1.7% unconjugated parent) ([PMID:3309832](https://pubmed.ncbi.nlm.nih.gov/3309832/), [PMID:30184207](https://pubmed.ncbi.nlm.nih.gov/30184207/)). Modern human absolute %F is unestablished; 86% reported in poultry ([PMID:41594099](https://pubmed.ncbi.nlm.nih.gov/41594099/)) |
| **Tmax** | **1.0 – 1.75 h** (`1.75 +/- 1.04 h` after 200 mg single dose) | Rapid absorption; serum levels detectable within 15–30 min ([PMID:3309832](https://pubmed.ncbi.nlm.nih.gov/3309832/)) |
| **Peak Plasma/Serum Cmax (Total / Reported)** | **5.59 +/- 3.15 mg/L (~29.4 +/- 16.6 uM; 29,400 nM)** after 200 mg; range **2.45 – 8.75 mg/L (~12.9 – 46.0 uM)**; multiple-dose 200–250 mg TID **6.0 – 8.1 mg/L (~31.5 – 42.6 uM)** | Legacy assays (`PMID:3309832`) show high inter-individual variability and early hepatic conjugation; true free unconjugated parent Cmax in plasma is poorly resolved ([PMID:30184207](https://pubmed.ncbi.nlm.nih.gov/30184207/)) |
| **Plasma Protein Binding (fu)** | **fu ~ 0.90** (~90% unbound) | Estimated in clinical/EUCAST rationale data; official legacy *Fachinformation* lacks standardized modern `fu` ([PMID:30184207](https://pubmed.ncbi.nlm.nih.gov/30184207/)) |
| **Nominal Unbound Cmax (Cmax,u)** | **~26.5 uM (~26,500 nM)** (range **~11.6 – 41.4 uM**) | Calculated from `5.59 mg/L` (`29.4 uM`) x `0.90`; represents an **upper-bound pulse** assuming assayed serum reflects parent drug rather than conjugates |
| **Elimination Half-Life (t1/2)** | **1.5 – 2.63 h** (`2.63 +/- 2.66 h` in `PMID:3309832`) | Rapid hepatic conjugation + renal clearance yields steep post-peak decline and low trough levels ([PMID:40581150](https://pubmed.ncbi.nlm.nih.gov/40581150/)) |
| **BBB / CNS Penetration** | **Indirect clinical evidence of CNS entry**; no healthy-human CSF `Kp,uu` | Low MW (`190.16`), `XLogP 2.1`, and `0` rotatable bonds favor passive permeability. Repurposed salvage use in *Balamuthia mandrillaris* granulomatous amebic encephalitis (GAE) ([PMID:30377287](https://pubmed.ncbi.nlm.nih.gov/30377287/), [PMID:38900784](https://pubmed.ncbi.nlm.nih.gov/38900784/), [PMID:42255986](https://pubmed.ncbi.nlm.nih.gov/42255986/)) suggests CNS activity—likely enhanced by BBB inflammation—but healthy-brain exposure is unquantified ([PMID:31660830](https://pubmed.ncbi.nlm.nih.gov/31660830/)) |

---

## 3. Target Potency vs Unbound Exposure & ClinicalTrials.gov Check

- **NNMT Bioactivity Gap:** ChEMBL (`CHEMBL1454910`, 282 bioactivities) contains **0 experimental potency measurements against NNMT**. Based on the `-8.623 kcal/mol` consensus docking score (`STABLE_BINDER`) for a compact `190.16 Da` scaffold, plausible biochemical NNMT potency would fall in the **sub-micromolar to low-micromolar range (~0.1 – 5 uM)**.
- **Exposure-Potency Comparison:** At face value, the nominal peak unbound concentration (**~26.5 uM**) exceeds a plausible `0.1–5 uM` IC50 by **~5- to 260-fold** at `Tmax`. However, two major PK realities prevent sustained target engagement:
  1. **Transient Pulse Kinetics:** With `t1/2 ~ 1.5–2.6 h`, plasma concentrations decay across >3 half-lives within an 8 h TID interval (`PMID:3309832`, `PMID:40581150`), yielding only brief peak pulses rather than chronic steady-state NNMT inhibition.
  2. **Extensive First-Pass Conjugation:** Rapid hepatic sulfation/glucuronidation converts `98–99%` of excreted drug to inactive/polar conjugates (`PMID:3309832`, `PMID:30184207`), meaning true free parent `Cmax,u` in systemic tissue is likely substantially lower than total serum assays suggest (`PMID:40581150`).
- **Off-Target & Chronic Safety Flags:** Nitroxoline is an **8-hydroxyquinoline divalent metal chelator** (`Cu2+`, `Fe2+`, `Zn2+`, `Mg2+`; [PMID:42607071](https://pubmed.ncbi.nlm.nih.gov/42607071/), [PMID:40581150](https://pubmed.ncbi.nlm.nih.gov/40581150/)) with promiscuous human ChEMBL/PubChem BioAssay hits below nominal `Cmax,u` (e.g., TDP1 `398 nM`, Prelamin-A/C `891 nM`, JMJD2E `2.82 uM`, BJ-TERT cytotoxicity `EC50 = 9.44 uM`). Prolonged multi-drug salvage therapy in GAE has also been complicated by renal and hepatic toxicity ([PMID:42255986](https://pubmed.ncbi.nlm.nih.gov/42255986/)).
- **ClinicalTrials.gov Check:** Live ClinicalTrials.gov API v2 queries for `nitroxoline` (and aliases `Nitroxolin`, `5-nitro-8-hydroxyquinoline`) returned **0 registered trials** (`clinical_trials_count: 0`), with only external comparator/guideline references in UTI records (e.g., `NCT05055544`). **No aging, longevity, or NNMT clinical trials exist.**

---

## 4. Conclusion
**Verdict: `PK_PULSE_ONLY`.** While oral nitroxoline (250 mg TID) achieves low-to-mid micromolar peak serum concentrations (`Cmax ~ 5.59 mg/L`, nominal `Cmax,u ~ 26.5 uM`), its short plasma half-life (`1.5–2.6 h`), extensive first-pass hepatic conjugation, rapid urinary clearance, and uncharacterized free-parent plasma PK restrict systemic NNMT exposure to transient pulses and limit suitability for chronic geroprotective dosing without formulation/structural optimization.