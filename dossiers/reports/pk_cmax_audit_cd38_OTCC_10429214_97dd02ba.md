<!-- task_key=pk_cmax_audit:cd38_OTCC_10429214 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Tier 10 PK Cmax Audit: Dioxinodehydroeckol (`cd38_OTCC_10429214`)

## 1. Candidate & Physicochemical Profile
- **Compound:** Dioxinodehydroeckol (`OTCC_10429214`)
- **Identifiers:** PubChem `CID 10429214` | CAS `639514-05-9` | ChEMBL `CHEMBL559870`
- **Target:** ADP-ribosyl cyclase/cyclic ADP-ribose hydrolase 1 (**CD38**) — consensus docking `-10.599 kcal/mol` (`STABLE_BINDER`)
- **Properties:** MW `370.3 g/mol`, `XLogP 2.4`, `0` rotatable bonds; polyhydroxylated dibenzo-*p*-dioxin phlorotannin (minor constituent of brown algae *Ecklonia cava*, *Ecklonia stolonifera*, and *Eisenia bicyclis*).

## 2. Human Dosing Regimen & Regulatory / OTC Status
- **FDA/EMA Drug Label:** None. Dioxinodehydroeckol is an unapproved marine natural product / OTC botanical constituent with no pure-compound human PK or efficacy trials.
- **OTC / Nutraceutical Extract Dosing:** Evaluated clinically and regulatorily only as part of complex *Ecklonia cava* phlorotannin extracts (e.g., **SeaPolynol™**, **PH100**):
  - **EFSA Novel Food Assessment (SeaPolynol™):** Rodent subchronic oral `NOAEL = 750 mg/kg/day`; applying a 200-fold uncertainty factor gives a safe human intake of `3.75 mg/kg/day`, capping adult food-supplement intake at **`263 mg/day`** (`230 mg/day` for >14 yrs; `163 mg/day` for 12–14 yrs).
  - **Clinical Trial Dosing:** Single ascending oral doses of `100–1,600 mg` purified *Ecklonia cava* phlorotannins (`PH100`) were tested in healthy adults (`NCT04335045`).
  - Because dioxinodehydroeckol is a minor phlorotannin component relative to major markers (`dieckol`, `8,8'-bieckol`, `phlorofucofuroeckol-A [PFF-A]`), a `263 mg/day` OTC extract delivers only a minor (low-mg or sub-mg) fraction of dioxinodehydroeckol.

## 3. Pharmacokinetics (%F, Cmax, fu, t1/2, BBB Penetration)
- **Human PK Data:** **Not established** for pure dioxinodehydroeckol. No human oral `%F`, total/unbound `Cmax`, plasma protein binding (`fu`), or `t1/2` values are published in FDA/EMA labels or PubMed. In `NCT04335045` (`PH100` Phase I, `HasResults: False`), HPLC-MS bioanalysis tracked `8,8'-bieckol`, `dieckol`, and `PFF-A` rather than dioxinodehydroeckol, and quantitative `Cmax` results remain unpublished.
- **Preclinical & Class Bioavailability (`%F`) and Exposure:**
  - In Sprague-Dawley rats (`PMID: 39590780` / `PMC11595589`, 2024), oral administration of *Ecklonia cava* phlorotannins at `100` and `1,000 mg/kg` yielded **very limited plasma detectability, low oral bioavailability (`%F`), rapid clearance, and non-linear `Cmax`/AUC scaling** (whereas `10 mg/kg` IV remained detectable for up to `36 h` for dieckol/8,8'-bieckol and `2 h` for PFF-A).
  - Phlorotannin ADME reviews (`PMID: 41471758`, `PMID: 42646459`) confirm poor aqueous solubility, physicochemical instability, low upper-GI absorption, extensive first-pass Phase II conjugation (glucuronidation/sulfation), and delayed colonic microbial ring-fission uptake (`6–24 h`), with intact parent species generally near/below trace LLOQ (`<1 ng/mL`, `<2.7 nM` at MW `370.3`) in human biofluids. Unbound parent human `Cmax` is unmeasured and expected to be **sub-nanomolar to low single-digit nanomolar** at OTC extract doses.
- **BBB Penetration:** No experimental human or animal brain/CSF PK data exist. `PMID: 36513873` (2024) reported *in silico* ADMET and docking/MD predictions for brain targets, but without nanodelivery (`PMID: 41471758`), meaningful unbound CNS penetration after oral intake is not supported.

## 4. Target Potency vs. Human Exposure & ClinicalTrials.gov
- **CD38 Potency:** No experimental human CD38 `IC50` or `Ki` for dioxinodehydroeckol exists in ChEMBL (`CHEMBL559870`, 19 records) or PubMed. Documented ChEMBL biochemical potencies on other targets are in the **micromolar** range (`Beta-secretase 1` `IC50 = 5,350 nM` / `Ki = 8,000 nM`; `SARS-CoV replicase polyprotein 1ab` `IC50 = 146,500–158,300 nM`; Vero `CC50 > 200,000 nM`). Against a plausible micromolar-to-high-nanomolar CD38 inhibition threshold (`~0.1–10 µM`), estimated sub-nM to low-nM unbound oral plasma levels fall short by **2–4+ orders of magnitude**.
- **ClinicalTrials.gov Check:** `0` trials exist for pure dioxinodehydroeckol. Six trials exist for *Ecklonia cava* / phlorotannins (`NCT04335045` Phase I SAD `PH100` Completed; `NCT04141241` Phase IIa `PH100` in T2DM/CV Completed; `NCT02091024` hyperlipidemia Completed; `NCT04864860` pre-diabetes Unknown; `NCT07611877` cycling Completed; `NCT06930326` unrelated exosome trial), none with CD38, NAD+, or aging endpoints or posted PK results.

## 5. Verdict: `PK_LOW_EXPOSURE`
Despite strong computational CD38 docking (`-10.599 kcal/mol`), dioxinodehydroeckol lacks human PK validation, occurs only as a minor constituent in OTC *Ecklonia cava* extracts capped at `263 mg/day`, suffers from very low oral bioavailability and heavy first-pass conjugation, and is unlikely to reach micromolar or high-nanomolar unbound systemic/tissue concentrations required for direct CD38 engagement without specialized parenteral or nano-formulated delivery.