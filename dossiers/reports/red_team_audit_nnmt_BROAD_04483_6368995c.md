<!-- task_key=red_team_audit:nnmt_BROAD_04483 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=@MrZaow (gemini-flash) -->

## Tier 4 Red-Team Audit: Triflusal (`nnmt_BROAD_04483`) vs. NNMT

### Executive Verdict: `NEEDS_COUNTER_SCREEN`
**Do not allocate additional GPU MD compute to parent triflusal yet.** While triflusal (`CAS 322-79-2`, PubChem CID `9458`, `CHEMBL1332032`) is genuinely novel with respect to Nicotinamide N-methyltransferase (NNMT, `CHEMBL2346486`) and shows favorable hepatic tolerability, the `prior_reason` relies on a **critical prodrug/metabolite mismatch**: docking (`-9.5 kcal/mol`) and MD (`1.763 Å` RMSD, `STABLE_BINDER`) were performed on **parent triflusal** (an O-acetylated salicylate), whereas the cited `1.7–2.7 µM` unbound exposure belongs to its deacetylated metabolite **HTB** (2-hydroxy-4-trifluoromethylbenzoic acid), which has not been docked, simulated, or assayed against NNMT.

---

### 1. Critical Challenge to `prior_verdict` & PK/IC50 Realism
* **Parent Prodrug vs. Active Metabolite Split (Fatal Modeling Gap):**
  * Oral triflusal (`CC(=O)Oc1cc(C(F)(F)F)ccc1C(=O)O`, MW `248.15`) has high total absorption (`83–100%` for triflusal + active moieties), but undergoes immediate first-pass deacetylation in the intestinal mucosa and liver into **HTB**.
  * In humans (`PMID:24105106`), parent triflusal exhibits $T_{\max} = 0.55\text{–}0.92\text{ h}$ and a very short $t_{1/2} = 0.35\text{–}0.65\text{ h}$ (elimination rate constant `50×` faster than HTB per `PMID:15711832`), falling below detectable plasma limits within ~4 hours. At ~99% plasma protein binding, a peak parent concentration (~11.6 µg/mL after 900 mg) yields only ~`0.47 µM` unbound parent transiently—insufficient for sustained chronic NNMT engagement.
  * Conversely, **HTB** accumulates with $T_{\max} = 2.35\text{–}5\text{ h}$ and $t_{1/2} = 30\text{–}65.6\text{ h}$ (`PMID:24105106`), sustaining `~1.7–2.7 µM` unbound plasma exposure at `600 mg/day` maintenance despite ~99% albumin binding. However, **HTB lacks the O-acetyl ester**, converting it into a free 2-hydroxybenzoic acid (intramolecular H-bonding, altered H-bond acceptor/steric profile, no acetyl-transfer capacity). Parent triflusal's `-9.5 kcal/mol` pose cannot be assumed to transfer to HTB.
* **Potency & Target Engagement Bar:**
  * Even if HTB binds NNMT, achieving meaningful inhibition at `1.7–2.7 µM` unbound plasma levels requires biochemical $IC_{50} \lesssim 1\ \mu\text{M}$. In ChEMBL (`CHEMBL1332032`, 55 records), triflusal shows only weak micromolar promiscuity (e.g., CYP2C19 `3.98 µM`, USP2 `5.01 µM`, HSD17B10 `12.6 µM`, 15-PGDH `14.1 µM`, ALDH1A1/KDM4E `15.8 µM`), underscoring the need to verify sub-µM NNMT potency before prioritizing.

---

### 2. Literature Novelty & Clinical Context
* **PubMed / EuropePMC Novelty:** Confirmed novel. Pre-fetched PubMed novelty returned `0` hits; EuropePMC queries for `triflusal` + `NNMT` returned only 2 incidental co-mentions (`PMID:39408698`, `PMID:34948113`) in broad transcriptomic/PGx contexts, with **zero** biochemical or pharmacological studies linking triflusal or HTB to NNMT. ChEMBL lists `593` activities for human NNMT (`CHEMBL2346486`) and none involve triflusal.
* **Adjacent Clinical Trials:** Five trials appear on ClinicalTrials.gov (`NCT02904109` Phase 2 cognition under stress; `NCT01174693` Phase 4 stroke vs. clopidogrel; `NCT01612273` Phase 4 microcirculation; `NCT00162799` Phase 2 insulin resistance in obesity; `NCT03243409` perioperative arthroplasty). None evaluate NNMT, though `NCT00162799` (obesity/insulin resistance) and `NCT02904109` reflect metabolic/neuroprotective phenotypes worth noting if HTB proves active.

---

### 3. Safety, Regimen Realism & BBB Penetration
* **On-Target Primary Pharmacology (COX-1 / Bleeding & GI AEs):** Triflusal irreversibly inhibits platelet **COX-1** ($TXA_2$ blockade). Although clinical trials (e.g., TACIP) confirm significantly **lower hemorrhagic/bleeding risk than aspirin** (attributed to vascular prostacyclin sparing), bleeding liability is **not zero** for chronic daily longevity dosing in older adults—particularly alongside anticoagulants or surgical procedures—and GI adverse events prompted development of enteric-coated formulations (`PMID:22098139`).
* **DILI & hERG:** Favorable hepatic safety profile with rare transaminase elevations and no prominent idiosyncratic DILI signal in trials or LiverTox summaries (`bbw=0` consistent). Clinical PK trials with ECG monitoring (`PMID:24105106`) raised no QT/hERG red flags, though dedicated hERG $IC_{50}$ data were not present in inspected ChEMBL records.
* **Blood-Brain Barrier (BBB):** Contrary to qualitative claims of easy BBB crossing, human CSF PK (`PMID:15711832`, 600 mg/day × 14 days) measured CSF HTB at `0.011–0.341 µg/mL` with a **CSF-to-plasma partition coefficient of only `0.002`**. Peripheral NNMT (liver/adipose) is far more accessible than CNS NNMT.
* **Access & Sourcing:** Launched outside the US (not FDA-approved; ChEMBL `max_phase = 3.0`), `CAS 322-79-2` is readily available from standard chemical vendors (e.g., MedChemExpress), as is metabolite **HTB** for parallel testing.

---

### 4. Required Next Steps (Before Any Further GPU MD)
1. **Biochemical NNMT Counter-Screen (Parent vs. HTB):** Test **both** triflusal and **HTB** (`2-hydroxy-4-trifluoromethylbenzoic acid`) in a human recombinant NNMT enzymatic assay (e.g., 10-point dose-response up to `50 µM` to establish true $IC_{50}$ and check whether deacetylation abolishes activity).
2. **In Silico HTB Check:** If MD/docking continues, re-dock and simulate **HTB** (carboxylate/phenolate protonation states at pH 7.4) rather than the short-lived parent prodrug.
3. **COX-1 Selectivity Gate:** Confirm whether NNMT $IC_{50}$ of the active plasma species (HTB) separates cleanly from COX-1 antiplatelet activity before considering chronic daily repurposing.