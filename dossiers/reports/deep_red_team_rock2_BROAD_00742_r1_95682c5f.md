<!-- task_key=deep_red_team:rock2_BROAD_00742:r1 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

# Tier 6 Deep Red-Team Review: BMS-626529 (Temsavir) → ROCK2 (`CHEMBL2973`)

**Candidate:** `rock2_BROAD_00742` | **Name:** BMS-626529 (Temsavir; active moiety of Fostemsavir / *Rukobia*)  
**Identifiers:** PubChem CID `11317439` | ChEMBL `CHEMBL3301620` | CAS `701213-36-7` (also `959977-21-0`; prodrug Fostemsavir CAS `864953-29-7`)  
**Physicochemical:** MW `473.5` | XLogP `1.7` | Rotatable Bonds `5`  
**Computational Score:** Consensus `-10.004 kcal/mol` (predicted $K_d \approx 46\text{ nM}$ at 298.15 K) | MD Verdict: `STABLE_BINDER`

---

## 1. Executive Assessment & Verdict: `DOWNGRADE_RISK`

**BMS-626529 (temsavir)** is a Phase 3 / FDA-approved HIV-1 gp120 attachment inhibitor dosed clinically only via its phosphonooxymethyl prodrug **fostemsavir tromethamine** (`BMS-663068`, *Rukobia*, 600 mg ER BID). Although temsavir is negative for Ames mutagenicity/genotoxicity and has a clean chronic-use cytotoxicity window (`CC50 = 192–300 µM` across 10 cell lines), advancing it as a ROCK2 aging candidate carries **high translational, selectivity, and FTO risks**:
1. **Zero experimental ROCK2/kinase evidence** across temsavir and all 36 ChEMBL close analogs (`>= 0.70` Tanimoto).
2. **Primary-target dominance:** Temsavir binds HIV-1 gp120 (`CHEMBL1293311`) with $K_d = 0.83\text{ nM}$ (~55-fold tighter than the purely *in silico* ROCK2 prediction).
3. **Poor intrinsic solubility (`22.0 µg/mL`) & prodrug FTO lock:** Free BMS-626529 requires the prodrug fostemsavir for reliable oral delivery, and *Rukobia* remains protected by Orange Book patents until **July 13, 2029** (`US 8,168,615`), precluding cheap generic/OTC access.
4. **Concentration-dependent QTc & CYP3A4 DDI liabilities** at elevated exposures.

---

## 2. Patent / Freedom-to-Operate (FTO) & Prior-Art Analysis

* **Parent Compound (`BMS-626529` / Temsavir):** Covered by **US 7,354,924** (filed Oct 20, 2004; earliest priority Jan 2, 2002). Its 20-year statutory term expired around **October 2024**, so free-base BMS-626529 itself is post-composition-patent (subject to any local/formulation patents) for *in vitro* tool use or novel non-fostemsavir delivery systems.
* **Clinical Prodrug & Oral Drug Product (`Fostemsavir` / *Rukobia*, NDA 212950):** **Blocked in the US until 2029.** All 5 pre-fetched clinical trials (`NCT02674581`, `NCT02277600`, `NCT02859259`, `NCT02138084`, `NCT02467335`) administer BMS-626529 via `BMS-663068` (fostemsavir). FDA Orange Book listings include:
  * **US 7,745,625** (Drug Substance — piperazine/piperidine prodrugs): expires **November 19, 2027**.
  * **US 8,168,615** (Drug Product / composition, with 1,599-day PTE under 35 U.S.C. § 156): expires **July 13, 2029**.
  * **NCE Exclusivity:** Expired July 2, 2025; earliest US generic entry is **July 2029**.
* **PubMed Novelty (ROCK2):** A targeted PubMed search `(temsavir OR BMS-626529) AND (ROCK2 OR "Rho-associated" OR kinase)` returned **1 hit** (`PMID: 26116177`, *Bioorg Med Chem* 2015), a broad HIV fusion/RT/integrase review. No published experimental study reports BMS-626529 as a ROCK2 or kinase inhibitor; ROCK2 linkage appears novel (unvalidated *in silico* repurposing hit).

---

## 3. ChEMBL Potency & Close-Analog Selectivity (`>= 0.70` Tanimoto)

* **Primary Target (`CHEMBL3301620`):** Potent HIV-1 entry inhibitor (`CHEMBL1293311` gp160 $K_d = 0.83\text{ nM}$, dissociation $t_{1/2} = 7.633\text{ h}$; `CHEMBL378` HIV-1 $\text{EC}_{50} = 0.4\text{–}16.2\text{ nM}$).
* **Close-Analog Screen (`>= 70%` Tanimoto):** **36 analogs** identified in ChEMBL (up to 84.6% similarity: e.g., `CHEMBL4159942` 84.6%, `CHEMBL3746691` 84.1%, `CHEMBL3353051` 83.6%, `CHEMBL4160380` 80.9%, `CHEMBL4167684` 80.9%, `CHEMBL4173232` 80.3%).
  * **ROCK2 (`CHEMBL2973`) Overlap:** **0 / 36** analogs have any recorded ROCK2 or human kinase bioactivity in ChEMBL; all active annotations are HIV-1 gp120 inhibition (`EC50/IC50 = 0.03–36,000 nM`) and ADMET/rat PK endpoints.
* **Counter-Screen Requirements:** Because temsavir has no kinome profiling in ChEMBL, biochemical enzymatic validation against **ROCK2**, **ROCK1** (isoform selectivity; hypotension risk), **PKA/PKC/PKG** (AGC kinase family), and a pan-kinome panel is mandatory before any further advancement.

---

## 4. Clinical PK, Oral Bioavailability & Dose Realism

* **Oral Absorption & Prodrug Requirement:** Unformulated BMS-626529 has poor aqueous solubility (`22.0 µg/mL` in ChEMBL; practically insoluble in water/ethanol). Clinical oral administration requires the phosphonooxymethyl prodrug **fostemsavir** (`BMS-663068`), cleaved by gut alkaline phosphatase to temsavir prior to absorption (`F ~ 26.9%` in humans for fostemsavir ER; $T_{max} \approx 2\text{ h}$; $t_{1/2} \approx 11\text{ h}$; $\text{CL/F} = 66.6\text{ L/h}$; $V_{ss} = 29.5\text{ L}$). Non-prodrug repurposing of free BMS-626529 would require specialized solubilizing delivery (e.g., lipid nanoparticle/phytosome; cf. `PMID: 39080401`).
* **Metabolism & DDI:** Eliminated via esterase hydrolysis (`~36.1%`) and **CYP3A4 oxidation (`~21.2%`)** (`UGT < 1%`), making exposures sensitive to strong CYP3A4 inducers (rifampin, carbamazepine, St. John's wort). ChEMBL also flags **PXR activation (`CHEMBL3401`)**, while direct CYP inhibition is weak in human liver microsomes (`IC50 >= 25 µM` for CYP3A4, 2C19, 2D6, 2C9, 1A2; one `>= 1,000 nM` CYP3A4 entry).
* **Human $C_{max}$ vs. Predicted Affinity:** At the approved *Rukobia* dose (**600 mg BID**), geometric mean total $C_{max} = 1,770\text{ ng/mL}$ (**$3.74\text{ }\mu\text{M}$**, CV 39.9%) and $C_{12} = 478\text{ ng/mL}$ (**$1.01\text{ }\mu\text{M}$**). With **88.4% human plasma protein binding** (FDA label; 81.5%–85% in ChEMBL), unbound **$C_{max,u} \approx 434\text{ nM}$** (`0.43 µM`) and unbound $C_{12,u} \approx 117\text{ nM}$. While $C_{max,u}$ exceeds the *in silico* ROCK2 $K_d$ (`~46 nM`) by ~9-fold, there is zero experimental ROCK2 $IC_{50}$ confirming target engagement at sub-micromolar free concentrations.

---

## 5. Safety, Toxicity & Regimen Classification

* **AMES / Genotoxicity / Carcinogenicity:** **Negative** in Ames bacterial reverse mutation assays, human lymphocyte chromosomal aberration, rat bone marrow micronucleus, and long-term mouse/rat carcinogenicity studies.
* **hERG / QT Liability:** ChEMBL `CHEMBL240` reports hERG `IC50 = 21.9 µM` (HEK293 patch clamp) and `17.4%` inhibition (CHO). The FDA label confirms hERG `IC50` is ~64× free therapeutic $C_{max}$ and no clinically relevant QTc prolongation occurs at 600 mg BID; **however**, supratherapeutic dosing (**2,400 mg BID**, ~4.2× $C_{max}$) produces significant concentration-dependent QTcF prolongation (mean $\Delta\Delta\text{QTcF} = 11.2\text{ ms}$, upper 90% CI `13.3 ms`), warranting cardiac/QT caution.
* **DILI / Hepatic:** No established idiosyncratic DILI with jaundice, but mild-to-moderate transient ALT/AST elevations occur (more frequent in HBV/HCV co-infected patients).
* **Cytotoxicity:** Low non-specific cytotoxicity (`CC50 = 192–300 µM` across MT2, HeLa, HEK293, HepG2, PBMC, HCT-116, MCF7, SK-N-MC, HOS, NCI-H292).
* **Regimen Classification:** **`CHRONIC_DAILY_CANDIDATE`** (clinically approved for chronic BID oral dosing as fostemsavir, subject to QT/CYP3A4 DDI/transaminase monitoring; *not* `REJECTED_CLINICAL_SAFETY`), **but practically gated** until **ROCK2 biochemical activity is confirmed** and **non-infringing oral delivery** is solved.
* **Lab & OTC Access:** BMS-626529 (`CAS 701213-36-7`) is readily purchasable for *in vitro* research (Selleckchem, MedChemExpress, Ambeed, Sigma-Aldrich), but is **not OTC** and **not available as a cheap generic** (Rx *Rukobia* generic entry blocked until July 2029).

---

## 6. Recommended Go/No-Go Gate

1. **Biochemical Assay:** Run recombinant **ROCK2 vs. ROCK1** enzymatic $IC_{50}$ (and kinome counter-screen) using BMS-626529 (`CAS 701213-36-7`) up to `10 µM`.
2. **Stop Criterion:** If ROCK2 $IC_{50} > 500\text{ nM}$ (exceeding human unbound $C_{max,u} \approx 434\text{ nM}$) or ROCK1/kinome off-target selectivity is poor, **terminate immediately** given the 2029 fostemsavir patent wall and supratherapeutic QTc risk.