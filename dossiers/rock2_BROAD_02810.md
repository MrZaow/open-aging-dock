# Tier 1 Primary Audit: MK-2295 (`rock2_BROAD_02810`)

## Executive Summary & Verdict
- **Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit Classification:** `REJECTED_CLINICAL_SAFETY` *(unsuitable for `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY`)*
- **Target:** Rho-associated protein kinase 2 (`ROCK2`, `CHEMBL2973`, UniProt `O75116` / `ROCK2_HUMAN`)
- **Docking Candidate (`BROAD_02810`):** `CHEMBL214796` / `NGD-8243` (PubChem CID `11247522`, CAS `573678-04-3`), discontinued Phase 2 TRPV1 (`CHEMBL4794`) antagonist.

MK-2295 is a high-potency TRPV1 ion-channel antagonist (`IC50 = 0.8–1.4 nM`) whose clinical development was discontinued following Phase 2 pain trials (`NCT00387140`) due to class-wide, on-target thermoregulatory and sensory adverse effects—specifically **core body hyperthermia** (`EC50 = 69.9 nM`) and **blunted noxious heat perception** (`EC50 = 267–292 nM`). Because TRPV1 antagonism saturates at low-nanomolar plasma exposure with virtually no safety margin above target engagement (`CIDV EC50 = 57.9 nM`), any systemic dosing aimed at an unvalidated ROCK2 off-target exposes subjects to unacceptable thermal injury and pyrexia risks.

---

## 1. Chemical Identity & Metadata Audit
A structural mismatch was identified between the docked task SMILES and the pre-fetched PubChem name-lookup record:
- **Docked Structure (`BROAD_02810`):** `FC(F)(F)c1ccc(Nc2ncnc3cc(-c4ncccc4C(F)(F)F)ccc23)cc1`
  - **Verified Identifiers:** `CHEMBL214796`, PubChem CID `11247522`, CAS `573678-04-3`, UNII `K3S4K8ACHE`, `BRD-K43316319-001-01-8`, synonyms `NGD-8243`, `MK-2295-005`.
  - **Physicochemical Profile (`CHEMBL214796`):** Formula `C21H12F6N4`, MW `434.34 g/mol`, `alogp = 6.47`, `PSA = 50.70 Å²`, `HBA = 4`, `HBD = 1`, `RTB = 3`, `QED = 0.3755` (`0.38` in ChEMBL), 1 Lipinski violation (`alogp > 5`), aqueous solubility `0.0–16.0 µg/mL`.
- **Pre-fetched PubChem Metadata Discrepancy:** Name lookup for `"MK-2295"` returned PubChem CID `126961388` (CAS `1855897-95-8`, mesylate salt, MW `586.7 g/mol`; free base CAS `878811-00-8`, MW `490.58 g/mol`, `6-((R)-4-(6-(4-fluorophenyl)-2-((R)-2-methylpyrrolidin-1-yl)pyrimidin-4-yl)-3-methylpiperazin-1-yl)-5-methylnicotinic acid`), a distinct chemotype also indexed as MK-2295 in chemical vendor catalogs.
- **Commercial / OTC Status:** Neither entity is FDA-approved or available OTC; both are discontinued investigational compounds sold solely as research reagents.

---

## 2. Target Novelty & Structural Docking Assessment (`ROCK2`, `CHEMBL2973`)
- **PubMed Novelty:** **High structural/target novelty, zero experimental validation.** PubMed searches for `MK-2295` / `NGD-8243` return only TRPV1 analgesia literature (`PMID:19481638`, `PMID:21804597`, `PMID:22520471`) with **0 publications** linking MK-2295 to `ROCK2` (`O75116`), cellular senescence, or lifespan extension (whereas `ROCK2` itself has 66 PubMed hits for aging/senescence/longevity).
- **Docking & Similarity:** Consensus Vina affinity `-9.959 kcal/mol` (`conf1: -9.617 kcal/mol`, `conf2: -10.3 kcal/mol`), `12` total contacts (`3` polar) involving `ALA102_A`, `ALA119_A`, `ARG100_A`, `ASP232_A`, `GLU105_A`, `GLU170_A`, `GLY101_A`, `GLY104_A`, `ILE98_A`, `LEU122_A`. Tanimoto similarity to known ROCK2 ligands is low (`max_tanimoto = 0.1622`), and no MD validation (`md_verdict: null`) or biochemical `ROCK2` `IC50`/`Ki` assay exists.

---

## 3. ChEMBL Pharmacology & Off-Target Profile (`CHEMBL214796`)
- **Primary On-Target Activity:** Potent `TRPV1` antagonist across human (`CHEMBL4794`, `IC50 = 0.8–1.1 nM`) and rat (`CHEMBL5102`, `IC50 = 1.4 nM`) orthologs (`PMID:21804597`).
- **Preclinical Off-Target & Cytotoxicity Screens:**
  - `hERG` / `KCNH2` (`CHEMBL240`): `8.0%` inhibition (low acute hERG channel block at screening concentration).
  - `HDAC6` (`CHEMBL1865`): inactive (`-21.46%` to `6.46%` inhibition).
  - Cell viability: minimal growth inhibition in `HEK-293T` (`CHEMBL3706568`, growth rate `0.88–0.92`) and `U2OS` (`CHEMBL615023`, growth rate `0.82–0.94`).

---

## 4. Pharmacokinetics, Unbound Exposure vs. Affinity & Clinical Safety
- **Preclinical PK (`CHEMBL376`, rat):** `T1/2 = 8.0–8.1 hr`, `CL = 23.0 mL/min/kg`, `Vdss = 12.5–13.0 L/kg`, `Tmax = 0.67–3.0 hr`, `MED = 0.1 mg/kg`. Oral bioavailability `%F` is highly formulation-dependent due to poor aqueous solubility (`0.0–16.0 µg/mL`): `%F = 99.0%` (`Cmax = 232.54 nM`) in solution vs. `%F = 8.0%` (`Cmax = 29.93 nM`) in solid/suspension dosing. `LLC-PK1` (`CHEMBL614577`) permeability is `Papp = 11.0 × 10^-6 cm/s` (efflux ratio `1.1`).
- **Human PK/PD & Unbound Cmax vs. Affinity:** Exact human oral `%F`, clinical mg dose, and unbound fraction (`fu`) are unpublished following trial discontinuation, though a 2-compartment population PK/PD model across `n = 182` clinical subjects established human plasma `EC50` values:
  - Capsaicin-induced dermal vasodilation (CIDV, target engagement): `EC50 = 57.9 nM`
  - Core body temperature elevation (CBT / hyperthermia): `EC50 = 69.9 nM`
  - Warmth sensation threshold (WS): `EC50 = 267 nM`
  - Hot water bath hand withdrawal time (HWT): `EC50 = 292 nM`
  - Given `alogp = 6.47`, high plasma protein binding (`fu` typically `<1–5%`) is expected, implying unbound human `Cmax` at tolerated exposures is low-nanomolar (`~1–15 nM`), far exceeding TRPV1 `IC50` (`0.8–1.4 nM`) while likely insufficient to engage an unverified ROCK2 site (`-9.959 kcal/mol`, nominal ~45 nM) without triggering severe TRPV1-mediated toxicity.
- **Clinical Safety Discontinuation (`NCT00387140`, `PMID:19481638`, `PMID:22520471`):** Phase 2 postoperative dental pain trial (`n = 89`, completed) and clinical PK/PD evaluation revealed an untenable therapeutic index: the `EC50` for **hyperthermia (`69.9 nM`)** overlaps directly with analgesic/vasodilatory target engagement (`57.9 nM`), accompanied by prolonged elevation of heat pain thresholds (`267–292 nM`) that increases the risk of accidental thermal burns/scalding. First-generation TRPV1 antagonists including MK-2295 were discontinued for this reason.

---

## 5. Final Recommendation
**Reject (`REJECTED_CLINICAL_SAFETY`).** Even if ROCK2 binding were confirmed biochemically, `MK-2295` (`CHEMBL214796` / CAS `573678-04-3`) cannot be safely dosed chronically or intermittently in humans without inducing TRPV1-mediated hyperthermia and impaired noxious heat sensation. No further wet-lab or MD resources should be allocated to this compound.