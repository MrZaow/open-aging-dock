# Tier 1 Primary Audit: Zaldaride (`CHEMBL1474352`) vs. ROCK2 (`CHEMBL2973`)

## 1. Executive Summary & Regimen Classification
- **Audit Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit:** **`INTERMITTENT_PULSE_ONLY`** *(unsuitable for `CHRONIC_DAILY_CANDIDATE` without resolving human systemic PK, chronic safety, and sub-micromolar vascular Kv channel inhibition)*
- **Compound Identity:** Zaldaride (`CHEMBL1474352`; PubChem `CID: 65909`; **CAS `109826-26-8`**; developmental codes `CGS 9343B`, `KW-5617`, clinical salt zaldaride maleate). MW `428.5` g/mol, `XLogP = 2.9`, `RotatableBondCount = 3`, `QED = 0.5321`.
- **Commercial / Regulatory Status:** Discontinued Phase 2 clinical candidate (`max_phase = 2.0`, `first_approval = null`, `withdrawn_flag = false`, `black_box_warning = 0` in ChEMBL; `0` trials on ClinicalTrials.gov). **Not** an approved prescription or OTC drug; available only as a laboratory research reagent.

---

## 2. Target Hypothesis & PubMed Novelty
- **Target:** Rho-associated protein kinase 2 (**ROCK2**, `CHEMBL2973`, **UniProt `O75116`**).
- **Docking & Structural Novelty:** Strong consensus binding score (`-10.078 kcal/mol`; `conf1 = -9.601`, `conf2 = -10.554 kcal/mol`) with `15` contacts (`2` polar) across `ALA119_A, ALA231_A, ARG100_A, ASP232_A, GLU170_A, GLY101_A, ILE98_A, LEU123_A, LEU221_A, LYS121_A`. Structural similarity to known ROCK2 ligands is low (`max_tanimoto = 0.1702`), and MD validation is pending (`md_verdict = null`).
- **Literature Novelty:** PubMed/EuropePMC searches confirm **zero published evidence** linking zaldaride (`CGS 9343B`) to direct ROCK2 (`O75116`) inhibition. Three EuropePMC co-occurrence hits (`PMID:26731108`, `PMID:35624145`, `PMID:21685341`) mention both calmodulin/CGS-9343B and Rho/ROCK pathways separately in unrelated signaling studies, leaving the direct Zaldaride–ROCK2 repurposing hypothesis **novel** but entirely unvalidated biochemically (`0` ROCK2 `IC50`/`Ki` records in ChEMBL).

---

## 3. Known Pharmacology & ChEMBL Off-Target Profile
- **Primary Mechanism:** Zaldaride is a selective **calmodulin antagonist** developed for acute secretory/traveler's diarrhea (`PMID:9541283`), inhibiting acetylcholine-stimulated colonic ion transport with an `IC50` of `3–4 uM` (`3,000–4,000 nM`, `PMID:10784416`).
- **ChEMBL Bioactivity (`33` nM records):** Most entries are weak micromolar PubChem qHTS hits (`10,000–63,096 nM`), including `CHEMBL1075138` TDP1 (`Potency = 63,095.7 nM`), `CHEMBL6032` EHMT2 (`28,183.8 nM`), `CHEMBL2457` ALOX15B (`31,622.8 nM`), `CHEMBL1795087` USP1 (`44,668.4 nM`), `CHEMBL1781865` BiP (`14,125.4 nM`), `CHEMBL2007624` PMP22 (`12,579.7–28,695.4 nM`), and `CHEMBL3879801` NFkB cytotoxicity counterscreen (`37,221.2 nM`). Two unverified `CHEMBL612545` ("Unchecked") qHTS records report sub-micromolar readouts (`1.7 nM` hMSC proliferation; `794.3 nM` Ebola entry `AC50`).
- **Cardiovascular Ion-Channel Off-Target (`PMID:25796172`):** CGS 9343B inhibits voltage-dependent K+ (`Kv`) channels in rabbit coronary arterial smooth muscle cells in a state-, time-, and use-dependent manner—**independent of calmodulin inhibition**—with **`IC50 = 0.81 uM` (`810 nM`)**.

---

## 4. Human Pharmacokinetics (%F, Cmax) vs. Predicted Exposure
- **Unpublished Human PK:** Absolute human oral bioavailability (`%F`), human plasma `Cmax`, clearance, and half-life are not published in open literature (ChEMBL `oral = false`).
- **Gut-Local Action vs. Systemic Exposure (`PMID:10669047`):** In rats, oral zaldaride inhibited diarrhea whereas intravenous and subcutaneous administration were ineffective despite higher plasma AUC, demonstrating that antidiarrheal efficacy is driven locally in the intestinal tract rather than via systemic exposure.
- **Preclinical Cmax Benchmark (`PMID:10784416`):** Following a high oral dose of `30 mg/kg` in rats, racemic plasma `Cmax` reached `378 ng/mL` (`~0.88 uM` total at MW `428.5`; `S(+)`-isomer `565 ng/mL` / `~1.32 uM`; `R(-)`-isomer `271 ng/mL` / `~0.63 uM`).
- **Clinical Dosing (`PMID:8574720`, `PMID:8562742`):** Human Phase 2 trials in traveler's diarrhea (`n = 436` and `n = 179`) dosed oral zaldaride maleate at `20 mg QID` (`80 mg/day`, with or without a `40 mg` loading dose) for **48 hours** (`~0.29 mg/kg` per dose in a 70 kg adult, ~100-fold lower per-kg than the rat PK dose). Consequently, unbound human plasma `Cmax` at clinical doses is unknown and likely sub-micromolar—creating an unresolved tension between reaching systemic ROCK2 engagement and avoiding the `0.81 uM` coronary `Kv` channel block.

---

## 5. Clinical Safety Assessment
- **Acute Human Safety:** Short-term 48-hour oral regimens (`20 mg QID`) were well tolerated in traveler's diarrhea trials (`PMID:8574720`, `PMID:8562742`) without major acute adverse event signals or antipropulsive constipation (`PMID:9541283`).
- **Chronic Repurposing Risks:**
  1. **Direct Vascular/Cardiac Ion-Channel Liability:** Use-dependent coronary arterial `Kv` inhibition at `IC50 = 0.81 uM` (`PMID:25796172`), with no published hERG (`CHEMBL240`) patch-clamp margin.
  2. **Pleiotropic Calmodulin Toxicity:** Systemic calmodulin antagonism disrupts insulin-mediated glycogen synthase signaling in skeletal muscle (`PMID:7592735`) and estrogen receptor stability/transcription (`PMID:12419798`, `PMID:16314411`), making chronic daily systemic dosing unsafe without dedicated toxicology.
  3. **No Chronic Human Data:** Never evaluated beyond acute 2-day GI use.

## 6. Recommended Next Gates
1. **Biochemical Assay:** Measure experimental `IC50`/`Ki` against human ROCK2 (`O75116`) and ROCK1 selectivity.
2. **Safety & MD:** Run MD stability checks plus hERG (`CHEMBL240`) and human `Kv` counterscreens (`PMID:25796172`).
3. **PK Profiling:** Determine human microsomal stability, PPB, and Caco-2 permeability to quantify systemic unbound `Cmax` vs. ROCK2 `IC50`.