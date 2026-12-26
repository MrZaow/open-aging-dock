<!-- task_key=synthesis_dossier:rock2_CHEMBL6068426 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=@MrZaow (gemini-flash) -->

# Translational Wet-Lab Synthesis Dossier: Delocamten (`CHEMBL6068426`) for ROCK2

## 1. Compound Identity & Commercial Sourcing (<= 1 Week Delivery)
- **Candidate:** **Delocamten** (development codes: **MYK-224**, **BMS-986435**; Sponsor: MyoKardia / Bristol Myers Squibb)
- **Verified Identifiers:**
  - **CAS:** `2417411-02-8`
  - **PubChem CID:** `146586175` | **ChEMBL:** `CHEMBL6068426`
  - **SMILES:** `CC1=CC(=C(C=C1)F)[C@H]2[C@H](CC3=C(N2)NC(=O)N(C3=O)C4CCOCC4)F`
  - **Physicochemical Properties:** MW `377.4 g/mol`, `XLogP = 2.3`, Rotatable Bonds `2`
- **Primary Mechanism (On-Label):** Oral, selective **cardiac myosin inhibitor** (modulates cardiac sarcomeric myosin to reduce hypercontractility).
- **Vendor Sourcing:**
  - **MedChemExpress (MCE):** Catalog **`HY-172424`**, Purity `>99%` (batch spec `99.93%`). Listed **In-Stock** for prompt dispatch (<= 1 week delivery from regional US/EU hubs depending on local stock). Reference pricing: **5 mg (~$870 USD)**, **10 mg (~$1,400 USD)**. Storage: `-20°C` (3 years) or `4°C` (2 years).
  - **Other Major Catalogs (Selleckchem, Cayman, TargetMol, Sigma-Aldrich):** Not confirmed as routine off-the-shelf catalog inventory; MCE `HY-172424` is the primary verified rapid-delivery source.

---

## 2. Clinical PK/Dose & Unbound Cmax vs. Target IC50 Feasibility
- **Clinical Trial Footprint (9 verified ClinicalTrials.gov entries; 0 ChEMBL ROCK2 records):**
  - **Phase 2 (`NCT06122779`, Active, Not Recruiting):** BMS-986435/MYK-224 vs. placebo in **HFpEF**.
  - **Phase 2 (`NCT05556343`, Terminated — `"Business objectives have changed"`, not safety/toxicity):** MYK-224 in symptomatic **obstructive HCM (oHCM)** with posted clinical PK/PD results.
  - **Phase 1 Studies (`NCT05304533`, `NCT05405543`, `NCT05686096`, `NCT06476821`, `NCT06577259`, `NCT07226817`, `NCT07248839`):** SAD/MAD, DDI (itraconazole, verapamil), ADME, food effect, relative BA, hepatic impairment.
- **Verified Dosing & Plasma Exposure (`NCT05556343`):**
  - **Regimen:** Oral tablets starting at **5 mg QD**, TTE-guided titration across **2.5–50 mg QD** (Part B open-label extension median duration `51.90` weeks, max `64.1` weeks).
  - **Steady-State Plasma Concentrations (Part A end, MW `377.4 g/mol`):**
    - *Monotherapy Pre-dose:* `189.113 ± 65.6285 ng/mL` (**~501 nM** total)
    - *Monotherapy 1 h Post-dose (near Cmax):* `280.621 ± 49.9295 ng/mL` (**~744 nM** total)
    - *+ Beta-Blocker Pre-dose:* `136.926 ± 111.1556 ng/mL` (**~363 nM** total)
    - *+ Beta-Blocker 1 h Post-dose:* `199.685 ± 92.7083 ng/mL` (**~529 nM** total)
- **Unbound Cmax & Chronic vs. Pulse Feasibility:**
  - Human plasma protein binding (`fu,plasma`) is not publicly disclosed in ChEMBL or ClinicalTrials.gov. With `XLogP = 2.3`, an illustrative `fu` range of `0.05–0.20` would correspond to **~37–150 nM unbound** at the mean monotherapy 1 h post-dose level (`~744 nM` total), whereas `fu < 0.02` would yield `< 15 nM` unbound.
  - **Critical Translational Liability:** Because Delocamten potently inhibits **cardiac myosin** at clinical exposures (`2.5–50 mg` QD, lowering LVOT gradient and risking excessive LVEF suppression), **chronic systemic repurposing for ROCK2 is only viable if Delocamten inhibits ROCK2 at `IC50 <= 50–100 nM`** (providing a therapeutic window below cardiac myosin suppression). Otherwise, **pulse/intermittent or localized dosing** would be required to avoid chronic negative inotropy.
  - **Computational Signal Caution:** Consensus docking is strong (`-9.955 kcal/mol`), but MD stability is `MARGINAL_BINDER` (`md_rmsd_mean_A = 3.179 Å`), making direct enzymatic confirmation mandatory before any cellular or in vivo investment.

---

## 3. Biochemical IC50 / Ki Assay Protocol & Wet-Lab Validation Pitch
- **Primary Assay Format (Human ROCK2):**
  - **Enzyme:** Recombinant human ROCK2 catalytic domain (`2–5 nM`), cell-free kinase reaction.
  - **Buffer:** `50 mM HEPES (pH 7.5)`, `10 mM MgCl2`, `1 mM EGTA`, `0.01% Brij-35`, `2 mM DTT`.
  - **Substrate & ATP:** Synthetic MYPT1/S6K peptide substrate (`1–2 µM`) with `[ATP] = Km` (`~10–30 µM`) so `IC50` converts cleanly to `Ki` via Cheng-Prusoff (`Ki = IC50 / (1 + [ATP]/Km) = IC50 / 2`).
  - **Detection:** Microfluidic mobility shift (Caliper/LabChip), TR-FRET (HTRF KinEASE), or radiometric `33P-ATP` filter-binding.
- **Dose-Response & Controls:**
  - **Test Compound:** Delocamten (`HY-172424`), 10-point 3-fold serial dilution (`10 µM` top down to `0.51 nM`, final `1% DMSO`, duplicate or triplicate).
  - **Reference Inhibitors:**
    - **Belumosudil (KD025):** Selective ROCK2 benchmark (literature biochemical `IC50 ~60–105 nM`; ROCK1 `~3–24 µM`).
    - **Y-27632:** Pan-ROCK positive control (literature `IC50 ~100–800 nM` on ROCK1/2); `10 µM` Y-27632 or staurosporine defines 100% inhibition; `1% DMSO` defines 0% inhibition.
- **Assay QC & Mandatory Counter-Screens:**
  - **Plate QC:** Require **`Z' >= 0.5`** per plate before accepting curve fits.
  - **Counter-Screen 1 (ROCK1 Isoform):** Matched recombinant human ROCK1 assay at `[ATP] = Km` to rule out pan-ROCK vasodilatory/hypotensive liability (target `>= 10x` ROCK2/ROCK1 selectivity).
  - **Counter-Screen 2 (Cardiac Myosin ATPase):** Parallel bovine/human cardiac S1 myosin ATPase check (or literature benchmark) to quantify the selectivity margin between ROCK2 and primary sarcomeric inhibition.
- **Wet-Lab Pitch & Decision Gate:**
  - Procuring **5 mg (`HY-172424`, ~$870)** covers DMSO stock prep (`10 mM`) and the full ROCK2 + ROCK1 + myosin counter-screen cascade using `< 1 mg` of material.
  - **GO:** ROCK2 `IC50 <= 100 nM` (`Ki <= 50 nM`), `Z' >= 0.5`, and clear selectivity over ROCK1/cardiac myosin -> advance to cellular p-MYPT1 / p-cofilin confirmation.
  - **NO-GO:** ROCK2 `IC50 > 1 µM` -> confirms `MARGINAL_BINDER` (`3.179 Å` MD RMSD) false positive and terminates ROCK2 repurposing immediately.