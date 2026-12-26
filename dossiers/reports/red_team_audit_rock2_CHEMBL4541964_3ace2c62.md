<!-- task_key=red_team_audit:rock2_CHEMBL4541964 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=@MrZaow (gemini-flash) -->

## Red-Team Audit: Zatolmilast (`CHEMBL4541964`) vs. ROCK2 (`rock2`)

**Verdict:** `NEEDS_COUNTER_SCREEN` — **Halt further GPU MD compute** until an experimental biochemical **ROCK2 (and ROCK1/PKA) IC50 counter-screen** is performed. While the prior emesis concern is largely resolved by Phase 2/3 clinical data, high plasma protein binding (**99.5% to >99.8%**) and potent primary **PDE4D** engagement (**7.4–127 nM**) impose a strict sub-100 nM unbound potency requirement that an unverified, non-hinge-binding phenylacetic acid scaffold is unlikely to meet without wet-lab proof.

---

### 1. Challenge to Prior Verdict & Scaffold Plausibility
- **Prior Assessment:** `UNCERTAIN_NEEDS_DATA` (*"Phase 3 brain-penetrant PDE4D allosteric modulator... needing ROCK2 IC50 & emesis check"*; consensus `-9.963 kcal/mol`, `STABLE_BINDER` RMSD `2.078 Å`).
- **Red-Team Challenge:** Zatolmilast (`BPN14770`, `CID 90111638`, `MW 405.8`, `XLogP 5.4`) is a lipophilic phenylacetic acid (`O=C(O)Cc1ccc(Cc2cc(-c3cccc(Cl)c3)nc(C(F)(F)F)c2)cc1`) designed to bind a primate-specific N-terminal allosteric dimer interface of **PDE4D**—not a canonical ATP-competitive kinase hinge-binding motif. Computational stability in MD does not validate functional ROCK2 catalytic inhibition.

### 2. PubMed Novelty & Target Overlap
- **ROCK2 Novelty Confirmed:** `pubmed_novelty` returned `0` records, and literature checks confirm **no published direct ROCK2 inhibition** by Zatolmilast.
- **Primary Pharmacology & Downstream Overlap:** Zatolmilast is a selective **PDE4D negative allosteric modulator** (`CHEMBL288` IC50 = `127.0 nM`, `pChEMBL 6.90`; `CHEMBL612545` IC50 = `7.4–7.8 nM`, `pChEMBL 8.11–8.13`) with >200-fold selectivity over **PDE4B** (`CHEMBL275` IC50 = `2,013.0 nM`). Its reported signaling effects on PKA, CREB, and Akt occur downstream of cAMP elevation rather than direct kinase binding (`PMID: 30323277`, `37525115`).
- **ChEMBL Gap:** Across all `23` ChEMBL nM activity records, **zero ROCK2 or kinase assays** are reported.

### 3. Oral Bioavailability, PK & Free Cmax vs. Affinity Realism
- **Oral Absorption & Human PK:** Preclinical mouse oral bioavailability is **70–100%** (`PMID: 30323277`; mouse 10 mg/kg PO Cmax ~2.53 µg/mL at Tmax 2 h), with human apparent terminal half-life **~11–13 h** supporting QD/BID oral capsules (**15–50 mg**, **25 mg BID** target in `NCT03569631` / `PMID: 33927413`; serum concentration-ERP relationship tracked in `PMID: 39488698`, `38946987`). No liposomal/phytosome reformulation is required.
- **Critical Free-Drug Bottleneck (`PPB >99.5%`):** Cross-species plasma protein binding is **99.5% to >99.8%** ($f_u < 0.002–0.005$). Even relative to ChEMBL ADMET total Cmax records (`CHEMBL612558`: `377.03 nM` and `28,265.16 nM`), the **unbound human plasma Cmax** at tolerable clinical doses (25 mg BID) is severely capped (low-nM to ~140 nM range at most).
- **Selectivity Window Risk:** Because primary **PDE4D** inhibition occurs at **7.4–127 nM**, any ROCK2 repurposing effect with an IC50 > 100–200 nM would be pharmacologically unreachable at clinical doses and completely confounded by PDE4D cAMP elevation.

### 4. Regimen, Emesis & Clinical Safety Fit
- **Emesis Check (Resolved Favorably):** Unlike active-site pan-PDE4 inhibitors (rolipram, roflumilast), Zatolmilast spares PDE4B (`IC50 = 2,013 nM`) and showed good GI tolerability in Phase 2 Fragile X (`NCT03569631`, `PMID: 33927413`, adverse events 36.7% vs. 26.7% placebo, low vomiting frequency) and Phase 2b/3 EXPERIENCE studies (`NCT05358886`, `NCT05367960` open-label extension, `NCT05163808`), with no new safety signals reported (though Phase 3 missed primary cognitive endpoints). Also active in Phase 2 Jordan's Syndrome (`NCT06717438`).
- **Off-Target & DDI Profile:** Clean hERG (`CHEMBL240` IC50 > `10,000 nM`), clean CYP2D6 (`CHEMBL289` > `100,000 nM`), CYP2C9 (`CHEMBL3397` > `51,000 nM`), CYP2C19 (`CHEMBL3622` = `43,000 nM`), and modest CYP3A4 (`CHEMBL340` = `15,000 nM`). Note Phase 1 rosuvastatin DDI study (`NCT07011992`), warranting transporter/statin interaction awareness for acidic lipophilic compounds.
- **Regimen Classification:** `CHRONIC_DAILY_CANDIDATE` (pending ROCK2 confirmation; investigational clinical safety supports chronic BID dosing without hERG/DILI flags, though chronic PDE4D co-inhibition is unavoidable).

### 5. Lab & OTC Access
- **CAS:** `1606974-33-7`
- **Commercial Vendors:** Available as a high-purity research solid from **Selleckchem (`S6844`)**, **MedChemExpress (MCE)**, and **Sigma-Aldrich** (ChEMBL aqueous solubility record `CHEMBL2362975`: `95,000 nM`).
- **OTC / Generic Status:** **Neither OTC nor generic**—Zatolmilast is a proprietary Phase 3 investigational drug (Tetra Discovery Partners / Shionogi), restricting repurposing access to clinical/experimental validation.

### 6. Required Counter-Screen Before Further Compute
1. Run an in vitro biochemical **ROCK2 IC50** assay (plus **ROCK1** and **PKA** counter-screens) using commercial Zatolmilast (`CAS 1606974-33-7`).
2. **Go/No-Go Gate:** Advance to further MD/cellular assays **only if** ROCK2 IC50 is **< 100 nM** (to match unbound plasma Cmax under >99.5% PPB and compete with primary PDE4D engagement at `7.4–127 nM`). If IC50 > 500 nM, downgrade immediately to `REJECTED_PK_POTENCY_GAP`.