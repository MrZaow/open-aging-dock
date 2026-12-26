<!-- task_key=red_team_audit:ephx2_CHEMBL117669 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

# Red-Team Audit: `ephx2_CHEMBL117669` (CID `44343631`)

**Verdict:** `DOWNGRADE_RISK` (Reject `PROMISING_NOVEL` prior to GPU OpenMM MD spend)

---

## 1. Challenge to `prior_verdict` & Literature Novelty Verification
* **Prior claim refuted ("0 PubMed hits"):** Direct ChEMBL API lookup confirms `CHEMBL117669` (`BDBM50148364`) is **not novel**. Activity record `1170484` links it to `CHEMBL1147467` (**PMID `15177456`**, DOI `10.1016/j.bmcl.2004.04.058`, Gopalsamy et al., *Bioorg Med Chem Lett* 2004, *"Design and synthesis of oxadiazolidinediones as inhibitors of plasminogen activator inhibitor-1"*).
* **Assay / Off-target provenance:** In `CHEMBL1147467` (19 total activity records), `CHEMBL117669` has a measured **IC50 = 5,800 nM (5.8 µM, pChEMBL 5.24)** in assay `CHEMBL812494` mapped to human **tissue-type plasminogen activator (`CHEMBL1873`)**, within a medicinal chemistry campaign targeting **PAI-1**. Thus, the compound is a **2004-era fibrinolytic screening hit** with zero documented experimental activity on `EPHX2` (sEH).
* **Docking artifact risk (`-11.181 kcal/mol`):** Human sEH hydrolase inhibitors that succeed clinically (e.g., **AR9281**, **GSK2256294**, **EC5026**) rely on a central **urea or amide** pharmacophore forming bidentate H-bonds with catalytic `Asp335`, `Tyr383`, and `Tyr466`. The `prior_reason` cites contacts with `ASP335/GLN384/SER412` via an acidic heterocycle and a hydrophobic `3-(trifluoromethyl)benzyloxy-styryl` tail (`XLogP = 4.6`, `MW = 406.4`, 29 heavy atoms)—a classic hydrophobic-driven docking score that frequently fails MD/experimental validation.

---

## 2. Structural, Chemical Stability & Stereochemical Liabilities
1. **Labile `1,2,4-oxadiazolidine-3,5-dione` N–O warhead:** This heterocycle (`n1oc(=O)[nH]c1=O`) is an acidic carboxylic acid bioisostere (`pKa` ~5.5–6.5, anionic at physiological pH 7.4) containing an endocyclic **N–O single bond** vulnerable to metabolic reduction, ring-opening, and Phase II conjugation.
2. **Allylic C–N linkage + unresolved stereocenter:** The SMILES `CC(/C=C/c1ccc(OCc2cccc(C(F)(F)F)c2)cc1)n1oc(=O)[nH]c1=O` specifies **no stereochemistry** at the chiral allylic methine (`-CH(CH3)-N<`), meaning docking/MD would either evaluate a single arbitrary enantiomer or an uncharacterized racemate. Moreover, attaching an acidic leaving-group heterocycle (`pKa` ~5.5–6.5) to a secondary **cinnamyl/allylic carbon** creates a liability for solvolytic/enzymatic C–N cleavage and CYP-mediated allylic oxidation.
3. **Styryl double bond:** The trans-alkene (`-CH=CH-`) conjugated to an electron-rich `4-benzyloxy-phenyl` ring risks CYP epoxidation/reactive metabolite formation.

---

## 3. PK Realism: Oral `%F`, Unbound Plasma `Cmax` vs `IC50`, and BBB
* **Physicochemical profile (PubChem CID `44343631`):** `C20H17F3N2O4`, `MW = 406.4`, `XLogP = 4.6`, `TPSA = 67.9 Å²`, `HBD = 1`, `HBA = 7`, `RotBonds = 6`, formal charge `0` (net **anionic `-1`** at pH 7.4 due to the oxadiazolidinedione NH).
* **Plasma protein binding & free drug exposure:** Lipophilic acids with `XLogP = 4.6` typically show **`>99%` plasma protein binding (`fu < 0.01`)**. While `TPSA = 67.9 Å²` and `MW = 406.4` allow oral absorption, achieving unbound plasma `Cmax,u` above target `IC50` in vivo requires **low-nM to sub-nM `EPHX2` potency** (like picomolar **EC5026**). An unvalidated docking hit with likely high clearance (allylic/styryl oxidation, N–O reduction, glucuronidation) and high PPB is unlikely to sustain unbound target coverage.
* **BBB penetration:** Ionized lipophilic acids (`pKa` ~5.5–6.5) typically exhibit restricted brain-to-blood unbound ratios (`Kp,uu,brain << 1`) due to electrostatic exclusion and organic anion efflux, limiting utility for CNS aging/neuroinflammation indications.

---

## 4. Safety: On-Target vs Compound-Specific Regimen Risks
* **On-target sEH biology (favorable):** Clinical trials of **AR9281**, **GSK2256294**, and **EC5026** (`EPHX2` C-terminal hydrolase domain inhibitors) demonstrated clean human safety and tolerability without severe hypotension or dose-limiting organ toxicity.
* **Compound-specific chronic dosing risks (unfavorable):**
  * **Fibrinolytic perturbation:** Known `5.8 µM` activity in the `CHEMBL1147467` PAI-1/tPA assay (`CHEMBL1873`) introduces bleeding/coagulation risk under chronic daily dosing if systemic total `Cmax` reaches low-µM levels.
  * **DILI / reactive metabolite alert:** Combination of high lipophilicity (`XLogP 4.6`), acidic moiety, styryl alkene, and reducible N–O heterocycle elevates idiosyncratic DILI/conjugation risks for chronic geroprotective dosing (pulse dosing would not rescue an unvalidated `>µM` binder).
  * **hERG:** Acidic charge at pH 7.4 generally attenuates hERG blockade relative to basic amines, though `XLogP = 4.6` warrants profiling if ever progressed.

---

## 5. CAS & Commercial Catalog Access
* **Pre-fetched & PubChem PugView verification:** `pubchem_cas = []` (no CAS number indexed in PubChem). PubChem PugView for CID `44343631` lists **zero "Chemical Vendors"** and **zero "Patents"** (only 4 PubChem SIDs including ChEMBL `CHEMBL117669` and BindingDB `BDBM50148364`). The `"phase": "Catalog"` tag is unsupported—compound acquisition would likely require custom synthesis.

---

## Recommendation
**Do not allocate OpenMM MD GPU compute to `CHEMBL117669`.** Downgrade to `DOWNGRADE_RISK` due to refuted novelty (`PMID 15177456`), absence of CAS/commercial vendors, unresolved chiral center, labile allylic `1,2,4-oxadiazolidine-3,5-dione` N–O motif, high lipophilicity/PPB (`XLogP 4.6`), and PAI-1/tPA off-target provenance. Prioritize canonical urea/amide sEH scaffolds with verified catalog/CAS access and low-nM potency potential.