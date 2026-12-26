<!-- task_key=deep_red_team:ephx2_CHEMBL2107826:r1 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

# Deep Red-Team Review: Vibegron (`CHEMBL2107826`) on Soluble Epoxide Hydrolase (`EPHX2` / `CHEMBL2409`)

**Verdict:** `DOWNGRADE_RISK`  
**Candidate:** Vibegron (`CAS 1190389-15-1`, `PubChem CID 44472635`, MW `444.5`, XLogP `1.8`, Rotatable Bonds `6`)  
**Computational Baseline:** Consensus docking `-11.621 kcal/mol`, MD `STABLE_EXPLICIT`  
**Regimen & Safety Classification:** `CHRONIC_DAILY_CANDIDATE` (clinically well-tolerated at 75 mg QD for OAB, **conditional** on resolving severe $\beta_3$-AR primary-target dominance and EPHX2 experimental validation; contraindicated in severe hepatic Child-Pugh C or ESRD `eGFR < 15`)

---

## 1. Patent / Freedom-to-Operate (FTO) & Prior-Art Search

- **Target / Aging Novelty (PubMed):** High mechanistic novelty. `pubmed_novelty` returned `0` hits, and targeted PubMed search (`vibegron AND (EPHX2 OR "epoxide hydrolase")`) returned **0 records**. Literature shows no reported direct interaction between vibegron and sEH/EPHX2 (though vibegron is studied clinically in older adults for OAB, e.g., `PMID 43208931`, `PMID 43107150`, and metabolic/energy resilience trials).
- **FDA Orange Book Patent & Exclusivity Barrier (Gemtesa, Sumitomo Pharma America / formerly Urovant):**
  - **Composition of Matter (`US 8,653,260`):** Expires **April 2, 2029**.
  - **Secondary Drug Substance / Drug Product:** `US 12,180,219` (exp. **March 12, 2034**) and `US 8,247,415` (exp. **December 23, 2034**).
  - **Method-of-Use Patents (OAB / BPH):** `US 12,102,638` (exp. **March 22, 2040**) and `US 12,357,636` (exp. **July 6, 2042**).
  - **Regulatory Exclusivity:** Code `I-955` expires **December 18, 2027**.
- **FTO Takeaway:** While EPHX2 repurposing is novel in prior art (enabling potential new method-of-use IP), **active Orange Book CoM (`US 8,653,260`, 2029) and product patents (2034) currently block commercial generic FTO**, and no generic is marketed.

---

## 2. ChEMBL Potency, Selectivity & Close-Analog Audit (`>= 0.70` Tanimoto)

- **Primary-Target Dominance ($\beta_3$-Adrenergic Receptor, `CHEMBL246`):**
  - Vibegron is an ultra-potent human $\beta_3$-AR agonist: `EC50 = 1.1 nM` (`pChEMBL = 8.96`) and `1.6 nM` (`pChEMBL = 8.80`); orthologs `CHEMBL3124732` (`0.57–7.1 nM`), `CHEMBL4031` (`86–122 nM`).
  - Clean against $\beta_1$-AR (`CHEMBL213`, `IC50 > 20,000 nM`) and $\beta_2$-AR (`CHEMBL210`, `IC50 > 20,000 nM`).
- **Close-Analog Search (`>= 0.70` Tanimoto in ChEMBL):**
  - Only **1 close analog** retrieved: `CHEMBL3763934` (Tanimoto similarity `75%`).
  - **EPHX2 Activity (`CHEMBL2409`):** **0 records** for both `CHEMBL2107826` and `CHEMBL3763934` (zero experimental sEH validation across the scaffold).
  - `CHEMBL3763934` profile: potent $\beta_3$-AR agonist (`CHEMBL246` `EC50 = 0.62 nM`, `94%` max activation), selective over $\beta_1$/$\beta_2$ (`>20,000 nM`) and cardiac channels (`>30,000 nM`), with weak SERT binding (`CHEMBL228` `IC50 = 7,100 nM` vs vibegron `>10,000 nM`) and HepG2 cytotoxicity `A50 = 33.0 uM` (`CHEMBL395`).
- **Structural Red-Team Critique:** Classic sEH inhibitors require a central urea/amide/carbamate transition-state mimic engaging the EPHX2 catalytic triad. Vibegron's pyrrolopyrimidinone carboxamide and secondary amino-alcohol form a canonical $\beta_3$-AR pharmacophore; `-11.621 kcal/mol` docking likely overestimates nonspecific hydrophobic/H-bond contacts and faces an enormous selectivity barrier against `1.1 nM` $\beta_3$-AR agonism.

---

## 3. Clinical PK, Bioavailability, Dose Realism & Safety Flags

- **Oral Absorption & Metabolism (FDA Gemtesa 75 mg QD Label):**
  - Absolute human `%F` has not been formally determined, though systemic exposure is robust and unaffected by high-fat meals or tablet crushing; median `Tmax = 1–3 h`.
  - **Minimal First-Pass / CYP Liability:** Excreted predominantly unchanged (~59% feces [54% parent], ~20% urine [19% parent]); minor oxidation/glucuronidation. Clean CYP panel: `CYP2C9` (`CHEMBL3397`), `CYP2D6` (`CHEMBL289`), `CYP3A4` (`CHEMBL340`) all `IC50 > 100,000 nM`. No specialized delivery (liposomal/phytosome) required.
  - **Half-Life & Accumulation:** Effective `t1/2 = 30.8 h` (terminal `~60–70 h`); steady state reached in `7 days` (`Rac = 1.7`).
- **Clinical `Cmax,u` vs. Affinity Realism:**
  - At **75 mg QD**, steady-state total `Cmax = 150 ± 103 ng/mL` (~`337 nM`; 24 h trough ~`20 ng/mL` ≈ `45 nM`).
  - Human plasma protein binding is `~50%` (`fu ≈ 0.50`), yielding **unbound `Cmax,u ≈ 169 nM`** (trough `Cmin,u ≈ 22.5 nM`).
  - **Critical Mismatch:** Unbound clinical exposure exceeds human $\beta_3$-AR `EC50` (`1.1 nM`) by **~150-fold at peak** (~20-fold at trough). Achieving micromolar EPHX2 inhibition would require supratherapeutic exposures with complete $\beta_3$-AR saturation.
- **AMES / hERG / QT / DILI / Clinical Safety:**
  - **Cardiac / Genotoxicity:** `hERG` (`CHEMBL240`), `Cav1.2` (`CHEMBL1940`), and `Nav1.5` (`CHEMBL1980`) all `IC50 > 30,000 nM` (>175x margin over `Cmax,u`). Thorough QT negative up to `5.3x` therapeutic dose; negative AMES/genotoxicity per FDA NDA approval.
  - **Label Warnings & Hepatic/Renal Limits:** Not studied/not recommended in severe hepatic impairment (Child-Pugh C) or ESRD (`eGFR < 15 mL/min/1.73 m^2`); no adjustment needed for mild-moderate hepatic or non-ESRD renal impairment (`NCT01628042`). Monitor for **urinary retention** (especially with bladder outlet obstruction or antimuscarinics) and rare **angioedema**.

---

## 4. Lab & OTC Access

- **Commercial Availability:** Branded prescription-only drug (**Gemtesa / Obgemsa**); **not OTC** and **no cheap generic** available due to Orange Book patents through 2029–2042.
- **Research Access:** Readily purchasable as a research chemical (`CAS 1190389-15-1`) from standard biochemical vendors (e.g., MedChemExpress) for *in vitro* counter-screening.

---

## 5. Required Validation Gates

1. **Biochemical EPHX2 IC50 Assay (`CHEMBL2409`):** Measure recombinant human sEH hydrolase inhibition (e.g., PHOME/CMNPC substrate) up to `30 uM`. Discard immediately if `IC50 > 100 nM` (cannot separate from `1.1 nM` $\beta_3$-AR agonism).
2. **Primary-Target Counter-Screen (`CHEMBL246`):** Confirm selectivity ratio (`EPHX2 IC50 / beta3-AR EC50`); medicinal chemistry scaffold-hopping to abolish $\beta_3$-AR activity would be mandatory before any *in vivo* aging use.