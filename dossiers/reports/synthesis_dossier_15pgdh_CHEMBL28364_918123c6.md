<!-- task_key=synthesis_dossier:15pgdh_CHEMBL28364 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=@MrZaow (gemini-flash) -->

# Tier 7 Synthesis & Translational Dossier: `15pgdh_CHEMBL28364` (`CHEMBL28364`)

## 1. Candidate Summary & Prioritization Context
- **Target:** 15-Hydroxyprostaglandin dehydrogenase `[NAD(+)]` (`15-PGDH`)
- **Molecule ID:** `CHEMBL28364` | **Phase:** `Catalog` (no clinical trials; `max_phase: null`)
- **Chemical Name:** 4-(([1,1'-biphenyl]-4-ylmethyl)amino)benzoic acid (*4-[(4-phenylphenyl)methylamino]benzoic acid*)
- **Canonical SMILES:** `O=C(O)c1ccc(NCc2ccc(-c3ccccc3)cc2)cc1`
- **Standard InChIKey:** `ZOCLJCAVNUJTFZ-UHFFFAOYSA-N`
- **Physicochemical Profile (ChEMBL):** Formula `C20H17NO2`, MW `303.36 g/mol`, `ALogP = 4.66`, `TPSA = 49.33 Å²`, HBD `2`, HBA `2`, Rotatable Bonds `5`, Lipinski Ro5 violations `0`, `QED = 0.72`.
- **In Silico Rationale:** Consensus docking score `-10.168 kcal/mol` with MD trajectory verdict `STABLE_BINDER` (mean RMSD `1.581 Å`).

---

## 2. Verified CAS & Commercial Vendor Sourcing (<= 1 Week Gate)
- **Verified CAS Number:** **`61439-49-4`** (cross-referenced via Guidechem and Molbase to `4-(([1,1'-biphenyl]-4-ylmethyl)amino)benzoic acid`, InChIKey `ZOCLJCAVNUJTFZ-UHFFFAOYSA-N`).
- **Off-the-Shelf Vendor Status:** Direct in-stock catalog listings under `CAS 61439-49-4` are **uncommon/unavailable** across primary fast-ship biochemical vendors (`MedChemExpress`, `Selleckchem`, `Sigma-Aldrich`, `Enamine`, `Ambeed`, `BLDpharm`, `ChemBridge`). Only chemical aggregator directory entries (Guidechem, Molbase) are present, which do **not** guarantee <= 1 week delivery with validated COA.
- **Sourcing Action Plan:**
  1. **Rapid Aggregator/Building-Block Quote (Day 0–1):** Query verified aggregator suppliers listing `CAS 61439-49-4` for immediate in-stock >= 10 mg quantity with <= 5-day courier delivery and mandatory LC-MS (>= 95% purity) + 1H-NMR COA.
  2. **1-Step Custom Synthesis Fallback (5–10 business days if unstocked):** Synthesize via standard reductive amination of commercially abundant building blocks (`4-aminobenzoic acid` + `[1,1'-biphenyl]-4-carbaldehyde` using `NaBH(OAc)3` or `NaBH4`), followed by reverse-phase HPLC purification and NMR/LC-MS QC.
  3. **Stock QC & Solubility Check:** Prepare `10 mM` DMSO stock; inspect for precipitation at `50 µM` in aqueous Tris/Tween-20 assay buffer given high lipophilicity (`ALogP = 4.66`).

---

## 3. Clinical PK/Dose & Unbound $C_{\max}$ vs $IC_{50}$ Feasibility
- **Known Literature & Activity Baseline:**
  - ChEMBL lists `0` experimental records against `15-PGDH` (`chembl_total_nM_records: 0`) and `0` registered clinical trials (`clinical_trials_count: 0`).
  - Historical ChEMBL data (`CHEMBL1122501`, *J. Med. Chem.* 1983, PMID `6604816`, DOI `10.1021/jm00364a009`) evaluates `CHEMBL28364` as an aralkylamino benzoic acid analogue of cetaben: in vivo rat dietary administration at `0.025%`, `0.05%`, and `0.10%` of diet produced `98%`, `98%`, and `90%` sterol-lowering and `61%`, `70%`, and `42%` triglyceride-lowering activity, respectively, with `7.0%` in vitro `ACAT` inhibition.
- **Unbound $C_{\max}$ vs $IC_{50}$ Feasibility Gap:**
  - **No human or quantitative plasma PK ($C_{\max}$, $t_{1/2}$, $F\%$, $f_{u,p}$) and no measured 15-PGDH $IC_{50}$ exist.** Therefore, a quantitative $C_{\max,u} / IC_{50}$ margin cannot yet be computed and is the primary translational gate.
  - **Predicted ADME/PK Liabilities:** The combination of a carboxylic acid and hydrophobic biphenyl moiety (`ALogP = 4.66`) typically drives **high plasma protein binding** (very low unbound fraction $f_{u,p}$, restricting free $C_{\max,u}$), potential acyl-glucuronidation of the carboxylate, and CYP-mediated oxidation/N-dealkylation of the benzylic amine.
  - **Target Potency Benchmark & Regimen Guidance:** To achieve feasible unbound exposure (`Cmax,u >= 3–10x IC50`) at practical oral doses, wet-lab 15-PGDH potency should ideally fall in the **low-to-mid nanomolar range** (benchmark `SW033291`: $K_i \approx 0.1\text{ nM}$, apparent $IC_{50} \approx 1.5\text{ nM}$).
  - **Chronic vs Pulse Regimen:** For regenerative/aging applications relying on transient tissue $\text{PGE}_2$ elevation, a **pulse/intermittent dosing regimen** is favored over continuous chronic dosing to avoid sustained prostaglandin signaling liabilities (e.g., hyperalgesia, vascular/GI effects, or unintended pro-proliferative tone) and to mitigate historical lipid-lowering off-target activity seen in chronic dietary rat studies.

---

## 4. Biochemical $IC_{50}/K_i$ Wet-Lab Assay Protocol & Counter-Screen
- **Assay Format:** Continuous kinetic NADH fluorescence assay measuring NAD⁺-dependent oxidation of $\text{PGE}_2$ to 15-keto-$\text{PGE}_2$ by recombinant human `15-PGDH`.
- **Detection:** NADH fluorescence at **$\text{Ex/Em} = 340\text{ nm} / 485\text{ nm}$** (kinetic reads every 15–30 s over the linear initial-velocity window).
- **Buffer & Reagents:**
  - Buffer: `50 mM Tris-HCl (pH 7.5)`, `0.01% Tween-20` (anti-aggregation), `1% DMSO` final.
  - Enzyme: Recombinant human `15-PGDH` titrated to the lowest concentration giving linear signal over 10–15 min (prevents tight-binding stoichiometric floor artifacts).
  - Substrates: $\text{NAD}^+$ and $\text{PGE}_2$ near $K_m$ for standard $IC_{50}$; varied independently in a 2D matrix for $K_i$ mode-of-inhibition determination.
- **Dose-Response & Controls:**
  - **Test Article:** `CHEMBL28364` in 10–12-point 3-fold serial dilution (`50 µM` to `0.25 nM`, technical triplicates), pre-incubated 10–15 min with enzyme + $\text{NAD}^+$ before $\text{PGE}_2$ initiation.
  - **Reference Inhibitor Control:** **`SW033291`** ($K_i \approx 0.1\text{ nM}$, apparent $IC_{50} \approx 1.5\text{ nM}$); fit tight-binding curves with the **Morrison equation** when $IC_{50}$ approaches $[E]/2$, and 4-parameter logistic (4PL) fit for `CHEMBL28364`.
  - **Plate QC Gate:** Require **$Z'\text{-factor} \ge 0.5$** (target $\ge 0.7$) using `1% DMSO` (100% activity) vs saturating `SW033291` / no-enzyme blank (0% activity).
- **Essential Counter-Screens & Follow-Up Gates:**
  1. **Optical Interference Check (Critical):** Screen `CHEMBL28364` + exogenous NADH (no enzyme) at $\text{Ex/Em} = 340/485\text{ nm}$ because biphenyl-aminobenzoic acids can exhibit native UV/blue fluorescence or inner-filter quenching. If interference >10%, verify inhibition via **LC-MS/MS** quantitation of 15-keto-$\text{PGE}_2$.
  2. **Aggregation Control:** Compare $IC_{50}$ at `0.01%` vs `0.05%` Tween-20 (reject if Hill slope >2.0 or $IC_{50}$ shifts >3-fold).
  3. **Selectivity & Lineage Counter-Screen:** Test against a panel of related SDR/aldo-keto reductases (e.g., `CBR1`, `11β-HSD1`) and confirm cellular target engagement (`PGE2` elevation in primary/cultured cells).
  4. **ADME Gate (if $IC_{50} < 1\ \mu\text{M}$):** Run kinetic aqueous solubility, plasma protein binding ($f_{u,p}$), and human/mouse hepatocyte $CL_{int}$ before mouse PK/pulse-dosing studies.