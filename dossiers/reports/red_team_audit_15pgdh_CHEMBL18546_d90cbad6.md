<!-- task_key=red_team_audit:15pgdh_CHEMBL18546 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

## Executive Audit Summary

**Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`, `CHEMBL1293255` / `CHEMBL5586`)  
**Candidate:** `15pgdh_CHEMBL18546` (`CHEMBL18546`, PubChem CID `13163170`, InChIKey `DZOOMZBMCVCDDF-UHFFFAOYSA-N`)  
**Prior Assessment:** `PROMISING_NOVEL` (`-9.872 kcal/mol`, `STABLE_BINDER`, RMSD `1.261 Å` on `NAD302_A`)  
**Red-Team Verdict:** `DOWNGRADE_RISK` — **Do not allocate additional GPU MD compute** until tautomer-corrected re-docking and wet-lab biochemical/endothelial counter-screens resolve four major liabilities omitted by the prior rationale.

---

## 1. Challenge to `prior_reason`: Incomplete Tox Claim & Anti-Angiogenic Heritage

The `prior_reason` cites `PC-3 IC50 > 100 uM` (`CHEMBL764512`) as evidence of "weak/clean cell tox." Inspection of the full ChEMBL record (`CHEMBL1136663`, **PMID 12643940**, *Bioorg Med Chem Lett* 2003, doi:`10.1016/s0960-894x(03)00047-7`, *"Structure-activity relationships studies of the anti-angiogenic activities of linomide"*) exposes two critical omissions:

1. **Unreported Endothelial Toxicity (`22.26 µM`):** In the exact same publication, `CHEMBL18546` inhibits **HUVEC proliferation** with **`IC50 = 22,260 nM` (`22.26 µM`, `pChEMBL = 4.65`, `CHEMBL691555`)** (with CAM angiogenesis `ED50 > 100 ug embryo-1`, `CHEMBL661573`). Inhibiting endothelial proliferation is **pharmacologically antagonistic** to 15-PGDH inhibition, where elevating local PGE2 is intended to promote vascular/tissue regeneration and stem-cell recovery.
2. **Linomide Analog Provenance:** `CHEMBL18546` is the unsubstituted des-methyl / des-4-hydroxy core of **linomide (roquinimex)**—an immunomodulatory/anti-angiogenic quinoline-3-carboxamide class whose clinical development was historically burdened by serious pro-inflammatory and cardiovascular toxicities.

---

## 2. Structural & Binding-Site Red Flags (`NAD302_A` & Tautomerism)

* **Tautomer Mismatch in Docking/MD:** The ChEMBL structure (`O=C(Nc1ccccc1)c1cc2ccccc2nc1O`) represents the minor **2-hydroxyquinoline (lactim)** tautomer, whereas PubChem CID `13163170` (`C1=CC=C(C=C1)NC(=O)C2=CC3=CC=CC=C3NC2=O`) represents the predominant aqueous **2-oxo-1,2-dihydroquinoline (lactam)** tautomer. Flipping the ring `NH` donor vs `C=O` acceptor alters H-bond networks in `NAD302_A`, making the `1.261 Å` MD stability score unreliable without explicit lactam-tautomer simulation.
* **NAD⁺ Cofactor Competition & Promiscuity:** `NAD302_A` is the Rossmann-fold NAD⁺ cofactor pocket. Intracellular NAD⁺/NADH sits at high micromolar-to-millimolar concentrations, creating steep competitive displacement barriers for a 20-heavy-atom (`MW 264.28`) fragment-like quinolone unless an uncompetitive/induced-fit mechanism operates (compare validated nanomolar 15-PGDH inhibitors such as `CHEMBL590265` [`IC50 = 31 nM`], `CHEMBL599406` [`IC50 = 51 nM`], and quinoxalines in **PMID 36322935** / **PMID 36774348**). Moreover, nicotinamide/adenine-pocket mimetics carry substantial off-target risk across SDRs, dehydrogenases, and PARPs.

---

## 3. Novelty, PK / Exposure Realism & Regimen Safety

* **PubMed & Clinical Novelty:** **Target novelty is confirmed** (0 hits in pre-fetched PubMed and EuropePMC linking `CHEMBL18546` / `DZOOMZBMCVCDDF-UHFFFAOYSA-N` to `15-PGDH`; `clinical_trials_count = 0`). Chemical novelty is **low** (well-known linomide SAR compound, **PMID 12643940**).
* **Oral %F & Unbound $C_{\text{max}}$ vs $\text{IC}_{50}$ Realism:** Physicochemical properties (`MW 264.28`, `ALogP 3.19`, `XLogP 2.4`, `PSA 62.22 Å²`, `HBD 2`, `HBA 3`, `2` rotatable bonds, `0` Ro5 violations) favor passive gut permeability, but planar tricyclic-like/bicyclic quinolone-carboxanilides frequently show poor aqueous solubility. With **zero measured 15-PGDH enzymatic potency**, and given typical overestimation of small-fragment docking (`-9.872 kcal/mol`), achieving unbound plasma $C_{\text{max},u} > \text{IC}_{50}$ while remaining well below the **22.26 µM HUVEC anti-proliferative threshold** is unrealistic without multi-log potency optimization.
* **Chronic vs. Pulse Regimen Safety:**
  * *On-target 15-PGDH liability:* Chronic systemic 15-PGDH inhibition elevates PGE2, risking vasodilation/hypotension, GI irritation, and **epithelial/colorectal tumor promotion** (15-PGDH functions as a tumor suppressor). Any viable indication requires **short pulse/acute regenerative dosing**, not chronic geroprotection.
  * *DILI, hERG & BBB:* Contains an **unsubstituted aniline carboxamide** (`-C(=O)NH-Ph`) susceptible to amidase hydrolysis releasing free aniline / reactive CYP metabolites (**DILI** / methemoglobinemia risk). Lipophilicity (`ALogP 3.19`) and low `PSA` (`62.22 Å²`) predict **BBB penetration** (unwanted CNS exposure for a peripheral tissue-repair target) and require **hERG** screening.

---

## 4. CAS / Vendor Access & Required Gating Checks

* **CAS / Sourcing:** No CAS registry number was verified in PubChem (`pubchem_cas: []`; UniChem lookup timed out). As a simple 1-step amide of 2-oxo-1,2-dihydroquinoline-3-carboxylic acid and aniline, synthesis is straightforward if pursued.
* **Recommended Go/No-Go Gates (Before Any Additional GPU MD):**
  1. Re-dock and run MD strictly using the predominant **2-quinolone lactam tautomer** (`CID 13163170`).
  2. Measure **biochemical human 15-PGDH $\text{IC}_{50}$** (± saturating NAD⁺) to test cofactor competition vs real inhibition (`< 1 µM` bar).
  3. Run **HUVEC viability/tube-formation** and **hepatocyte DILI / hERG** counter-screens to verify a $> 50\times$ margin over the `22.26 µM` endothelial toxicity signal.