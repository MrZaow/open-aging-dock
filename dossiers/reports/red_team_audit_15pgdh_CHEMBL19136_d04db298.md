<!-- task_key=red_team_audit:15pgdh_CHEMBL19136 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=@MrZaow (gemini-flash) -->

## Red-Team Audit: `15pgdh_CHEMBL19136` (`CHEMBL19136` / CID `9948863`)

### Executive Critique of Prior Verdict (`PROMISING_NOVEL`)
While `CHEMBL19136` (`2-[[4-(2H-tetrazol-5-ylmethyl)phenoxy]methyl]quinoline`, InChIKey `XFZHNLAPVOHWLM-UHFFFAOYSA-N`) is clean by basic medicinal-chemistry filters (MW `317.35`, cLogP `2.92` / XLogP `3.2`, TPSA `76.58 Å²`, HBD `1`, HBA `5`, `0` Ro5 violations, QED `0.61`) and shows a tight `MD_RMSD_mean = 1.493 Å` (`-10.362 kcal/mol` onto `NAD302_A`), **two core premises of `prior_reason` fail red-team verification**:
1. **The `275 nM` CysLT1 activity is NOT benign.** It represents *in vivo* active leukotriene receptor antagonism (`PMID: 2157009`, `PMID: 2104935`), and close analogs hit 5-LOX/COX.
2. **The `phase: "Catalog"` label is unverified.** `pubchem_cas` is empty (`[]`), and none of the 13 PubChem SIDs trace to a confirmed commercial catalog supplier.

Additional GPU MD compute should be **paused** until biochemical 15-PGDH potency, NAD+ competition, and eicosanoid/SDR counter-screens are established.

---

### 1. PubMed & Target Novelty
- **15-PGDH Novelty:** Confirmed novel. Human 15-PGDH (`CHEMBL1293255`) has `26,086` activity records in ChEMBL, with **0 records** for `CHEMBL19136` or any of its `20` ChEMBL analogs at `>=60%` Tanimoto similarity. PubMed novelty/PK searches and ClinicalTrials (`0` trials) show no 15-PGDH association.
- **Historical Identity:** Not an uncharacterized scaffold. `CHEMBL19136` was published in 1990 by Wyeth/Rorer (`PMID: 2157009`, Youssefyeh et al., *J Med Chem*; `PMID: 2104935`, Musser et al., *J Med Chem*) as an orally active CysLT1/LTD4 antagonist (`CHEMBL1124743`, `CHEMBL1124940`), appearing across `18` legacy patent records (e.g., `US-4839369-A`, `US-4874769-A`, `EP-0200101-A2`, `EP-0260305-A1`, now expired).

### 2. Primary Pharmacology & Off-Target Counter-Screen Risks
- **CysLT1 Potency Overlap:** In ChEMBL (`8` total records; `2` nM-annotated), `CHEMBL19136` binds guinea pig lung CysLT1 (`CHEMBL5645`, `CHEMBL666681`) with `Ki = 275.0 nM` (`pChEMBL = 6.56`) and inhibits LTD4-induced parenchymal spasm (`CHEMBL2094254`, `CHEMBL685586`) with `IC50 = 1000.0 nM` (`pChEMBL = 6.00`). If 15-PGDH biochemical IC50 falls in the `0.1–1 µM` range, CysLT1 antagonism will confound both *in vitro* eicosanoid readouts and *in vivo* pharmacology (notably, CysLT1 blockade such as montelukast is reported to upregulate 15-PGDH expression and modulate COX/PGE2 crosstalk).
- **Eicosanoid Enzyme Spillover:** Among `>=60%` Tanimoto analogs, the meta-isomer `CHEMBL81199` inhibits **5-lipoxygenase** (`CHEMBL312`, `IC50 = 3,900–6,200 nM`) and **Cyclooxygenase** (`CHEMBL2095157`, `IC50 = 13,400 nM`) in rat PMNs. Counter-screening against human CysLT1, 5-LOX, and COX-1/2 is mandatory.
- **NAD302_A Binding Site Risk:** Docking onto `NAD302_A` rather than an allosteric/substrate-only ternary pocket creates two hazards: (a) high physiological intracellular `[NAD+]` (`~0.3–1 mM`) can severely right-shift cellular IC50 if binding is cofactor-competitive, and (b) NAD-pocket mimicry risks off-target inhibition across human SDR oxidoreductases (e.g., `CBR1`, `17β-HSDs`).

### 3. Oral %F, Unbound Cmax vs. IC50, and PK Realism
- **In Vivo Oral Dose-Response:** In `PMID: 2104935` (`CHEMBL1124940`), intragastric dosing in guinea pigs achieved **90%** inhibition of LTD4-induced bronchoconstriction and **76%** inhibition of ovalbumin-induced bronchoconstriction at **25 mg/kg**, but dropped to **4%** (LTD4) and **6%** (ovalbumin) at **3–10 mg/kg** (intraduodenal: `88%` at 25 mg/kg vs `-15%` at 3 mg/kg). This steep threshold suggests modest oral bioavailability (`%F`), rapid clearance (cf. propoxy-tetrazole analog `CHEMBL97287` with `T1/2 = 4.0 hr` in `CHEMBL612558`), or steep plasma protein binding.
- **Unbound Exposure vs. Potency:** A 5-substituted aryl-tetrazole (`pKa ~4.5–5.0`, anionic at pH 7.4) with `XLogP 3.2` and `4` aromatic rings typically exhibits high plasma protein binding (`fu < 0.02`), capping unbound `Cmax,u` in the low-to-mid nanomolar range (`~10–100 nM`) at tolerable oral doses. Consequently, human 15-PGDH biochemical `IC50` must be `<50–100 nM` (without major NAD+ shift) to achieve realistic *in vivo* target engagement.

### 4. Chronic vs. Pulse Regimen Safety (DILI, hERG, BBB, On-Target)
- **On-Target (Pulse Mandatory):** 15-PGDH functions as a tumor suppressor; chronic systemic elevation of PGE2 carries epithelial/colorectal proliferative and oncogenic risk. Only **intermittent/pulse regimens** for acute regeneration are defensible.
- **DILI & Transporter Class Risk:** Quinoline-phenoxy-tetrazole/acid CysLT1 antagonists carry class liabilities for **idiosyncratic/cholestatic DILI**, **CYP2C8/2C9 & UGT inhibition**, and **OATP1B1/1B3** hepatic transporter inhibition (plus potential PPAR cross-reactivity reported in legacy LTD4 series).
- **hERG & BBB:** Anionic charge at pH 7.4 typically mitigates basic-amine hERG potency (though `4` aromatic rings + quinoline still warrant a single-point/IC50 hERG check). Passive **BBB penetration is expected to be low** (`TPSA 76.6 Å²` + ionized tetrazole), favoring peripheral-only indications.

### 5. CAS & Vendor Access
- `pubchem_cas: []` (no CAS RN listed in PubChem).
- PubChem lists `13` SIDs (ChEMBL, BindingDB, Thomson Pharma, NextBio, Nikkaji `J271.771I`, PATENTSCOPE), with **no confirmed commercial screening vendor**. Synthetic route is straightforward (2 steps from 2-(chloromethyl)quinoline and 4-(1H-tetrazol-5-ylmethyl)phenol per expired `US-4839369-A` / `PMID: 2157009`), but `Catalog` procurement cannot be assumed without supplier verification.

---

### Required Gate Before Further Compute
1. Verify vendor quote / custom synthesis cost (no CAS/vendor confirmed).
2. Run **human 15-PGDH biochemical IC50** ± saturating `NAD+` (`0.5–1 mM`) to test `NAD302_A` competition.
3. Run counter-screens: **human CysLT1**, **5-LOX**, **COX-1/2**, **CBR1** (representative SDR), **hERG**, and **human hepatocyte/PPB + OATP1B1/CYP2C8/2C9**.