<!-- task_key=pk_cmax_audit:15pgdh_OTCC_5469424 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Clinical Pharmacokinetics Audit: Demethoxycurcumin (`15pgdh_OTCC_5469424`)

**Verdict:** `PK_LOW_EXPOSURE`  
**Candidate:** Demethoxycurcumin (PubChem CID `5469424`; CAS `22608-11-3`; MW `338.4 g/mol`; XLogP `3.3`; SMILES `COc1cc(/C=C/C(=O)CC(=O)/C=C/c2ccc(O)cc2)ccc1O`)  
**Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH` / `HPGD`) | **Consensus Docking:** `-10.125 kcal/mol`  

---

## 1. Dosing Regimen & Oral Bioavailability (`%F`)
* **OTC / Clinical Dosing:** Demethoxycurcumin (DMC) is rarely dosed as an isolated single agent clinically; it is administered as ~15–20% of standardized *Curcuma longa* curcuminoid extracts (typical OTC/trial doses **500–2,000 mg/day** total curcuminoids, delivering **~75–400 mg/day DMC**) or at lower doses (**~100–570 mg/day** curcuminoids) in enhanced-delivery formulations (micellar NovaSOL, phytosome, lipid matrices, Turmipure Gold).
* **Oral Bioavailability (`%F`):** **< 1%** for unformulated parent curcuminoids (PMID `42193260`, PMID `40487425`). Systemic exposure of free DMC is severely constrained by poor aqueous solubility, instability at intestinal pH, and extensive first-pass Phase II conjugation (UGT glucuronidation and SULT sulfation in enterocytes and liver). Although DMC shows ~2.3-fold higher relative micellization/uptake than parent curcumin, absolute free oral bioavailability remains < 1%, and piperine co-administration failed to meaningfully elevate unconjugated plasma levels in controlled crossover testing (PMID `40487425`).

---

## 2. Human Plasma `Cmax`, Protein Binding (`fu`), Half-Life & BBB Penetration
| PK Parameter | Unformulated Curcuminoids (up to 2,280 mg) | Enhanced Micellar / Lipid Formulations (~570 mg) | Evidence / Basis |
| :--- | :--- | :--- | :--- |
| **Unconjugated Plasma `Cmax`** | **< 2 nM** (< 0.7 ng/mL) | **6.7 – 38 nM** (transient peak at ~30 min) | Crossover PK study (PMID `40487425`) |
| **Total Conjugated `Cmax`** | > 10 nM (glucuronides/sulfates) | ~100-fold higher conjugates | Inactive, poorly cell-permeable (PMID `40487425`) |
| **Plasma Protein Binding (`fu`)** | **PPB ≥ 95–97% (`fu` ≤ 0.03–0.05)** | **PPB ≥ 95–97% (`fu` ≤ 0.03–0.05)** | Strong binding to HSA Sites I & II (`Cur < DMC < BDMC` at Site II; PMID `24498401`) |
| **Unbound Human `Cmax`** | **< 0.1 nM** (~0.06–0.1 nM) | **~0.2 – 1.9 nM** (rapidly cleared) | Calculated as `Unconjugated Cmax × fu` |
| **Half-Life (`t1/2`)** | Rapid decline (short free parent `t1/2`, ~1–2 h; conjugates ~6–8 h) | Rapidly cleared post-30 min peak | PMID `40487425`, `42836892` |
| **BBB Penetration** | **Negligible (< 0.1%)** | Minimal free brain exposure | In silico logBB ~ -0.3 to -0.5; <0.1% BBB penetration clinically (PMID `42193260`) |

---

## 3. Target Potency Comparison (`15-PGDH`) & Mechanistic Caveat
* **Exposure vs. Potency Gap:** Even with aggressive micellar formulation, the transient unbound plasma `Cmax` (**0.2–1.9 nM**) and standard OTC unbound `Cmax` (**< 0.1 nM**) are **1,000- to 100,000-fold lower** than the micromolar concentrations (**1–20 µM**, e.g., DMC cellular EC50 < 10 µM in PMID `40596019`) typically required for biological activity of curcuminoids *in vitro* (PMID `40487425`). No validated sub-nanomolar biochemical `IC50` exists for DMC inhibition of `15-PGDH`.
* **Mechanistic Directionality Conflict:** Literature demonstrates that curcuminoids (requiring the electrophilic α,β-unsaturated carbonyl shared by DMC) **induce** `15-PGDH` expression transcriptionally and translationally via ERK1/2, JNK, and AP-1 (c-Jun/c-Fos) signaling (PMID `32735936`) rather than inhibiting `15-PGDH` catalytic activity. Additionally, the β-diketone / α,β-unsaturated Michael acceptor motif carries classic polypharmacology/PAINS reactivity risks despite the `-10.125 kcal/mol` docking score.

---

## 4. ClinicalTrials.gov Aging, Bioavailability & Safety Landscape
* **Bioavailability & Non-Aging Trials (Pre-fetched):** `NCT06300021` (Turmipure Gold bioavailability, Completed), `NCT01982734` (micellar curcumin Early Phase 1, Completed), `NCT06063486` (curcumin in CCUS/low-risk MDS inflammation, Phase 2 Recruiting), `NCT02556632` (topical radiation dermatitis, Phase 2 Completed), `NCT04890704` (contrast-induced AKI, Early Phase 1 Completed).
* **Aging / Neurodegeneration / Musculoskeletal Trials:** Curcuminoid mixtures containing DMC have been tested in Alzheimer's disease and cognitive aging (`NCT00099710` Curcumin C3 Complex Phase 2; `NCT01383161` 18-month bioavailable curcumin; `NCT01811381` curcumin + exercise/yoga in MCI/AD risk) and musculoskeletal inflammation (`NCT06757452`), without establishing consistent CNS disease modification (PMID `42193260`).
* **Safety Note:** Generally well tolerated OTC, though rare idiosyncratic hepatotoxicity cases linked to high-absorption turmeric/curcuminoid supplements have been flagged by USP (PMID `42364655`).

---

## 5. Conclusion
**Verdict: `PK_LOW_EXPOSURE`.** Unformulated oral dosing yields negligible unbound parent DMC (`< 0.1 nM`), and even top-tier micellar formulations achieve only transient `0.2–1.9 nM` unbound `Cmax` with `< 0.1%` BBB penetration, failing to reach pharmacologically relevant target engagement at `15-PGDH`.