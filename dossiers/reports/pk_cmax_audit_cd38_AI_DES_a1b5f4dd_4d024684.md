<!-- task_key=pk_cmax_audit:cd38_AI_DES_a1b5f4dd | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Clinical Pharmacokinetics Audit: CD38-MORPH-QONE-03 (`cd38_AI_DES_a1b5f4dd`)

## 1. Executive Verdict: `PK_LOW_EXPOSURE`

`CD38-MORPH-QONE-03` (`AI_DES_a1b5f4dd`) is an **unregistered, de novo AI-designed small molecule** (`phase: "AI Design"`) targeting **CD38** (`ADP-ribosyl cyclase/cyclic ADP-ribose hydrolase 1`). Cross-database verification across PubChem (`HTTP 404` / `CID: 0`), ChEMBL (`0` matches at >=70% Tanimoto similarity), PubMed (`0` novelty or PK/safety hits), FDA/EMA labels (`none`), and ClinicalTrials.gov (`0` compound trials) confirms that **no human dosing regimen, oral bioavailability (`%F`), plasma protein binding (`fu`), total/unbound `Cmax`, half-life (`t1/2`), or BBB penetration data exist**.

Because clinically verified unbound human exposure is **0 nM / unestablished**, target engagement in humans cannot be achieved or validated without preclinical ADME/PK and first-in-human bridging. Under the Tier 10 audit criteria, this mandates **`PK_LOW_EXPOSURE`**.

---

## 2. Structural & Physicochemical Profile

- **Candidate ID / Mol ID**: `cd38_AI_DES_a1b5f4dd` / `AI_DES_a1b5f4dd`
- **SMILES**: `O=C1c2ccc(O)cc2[C@@]23CCCC[C@H]2[C@@H]1N(C(=O)c1ccc2[nH]c(=O)ccc2c1)CC3`
- **Molecular Formula / Weight**: `C26H24N2O4` / `428.49 g/mol`
- **Scaffold Architecture**: 3-hydroxy-10-oxomorphinan core N-acylated with a `2-oxo-1,2-dihydroquinoline-6-carbonyl` moiety.
- **Key ADME Implications**:
  - **Neutral at physiological pH**: Acylation of the morphinan nitrogen into a tertiary amide eliminates the basic amine typical of classical morphinans (reducing mu-opioid pharmacophore liability and removing pH-dependent salt-forming solubility).
  - **Metabolic & Permeability Liabilities**: Contains a phenolic `3-OH` (susceptible to rapid first-pass UGT glucuronidation and SULT sulfation, which can sharply depress oral `%F`), a benzylic `C10`-ketone adjacent to the amide, and a `quinolin-2(1H)-one` lactam (2 H-bond donors total, 4 oxygens + 2 nitrogens). Neutral lipophilic amides with phenolic OH + lactam NH motifs frequently exhibit low aqueous kinetic solubility and moderate-to-high hepatic extraction.

---

## 3. Clinical & Preclinical PK Parameter Audit

| PK Parameter | `CD38-MORPH-QONE-03` (`AI_DES_a1b5f4dd`) | Reference Benchmark: **MK-0159** (PMID `35762533`, preclinical) |
| :--- | :--- | :--- |
| **Development Phase** | AI Design (not synthesized/clinically tested) | Preclinical CD38 inhibitor (no human PK published) |
| **Human Oral Dose** | **N/A** (no human regimen) | N/A (tested at 10, 30, 90 mg/kg PO in animals) |
| **Oral Bioavailability (`%F`)** | **N/A** (unmeasured) | `100%` in mouse, rat, NHP (preclinical) |
| **Plasma Protein Binding (`fu`)** | **N/A** (unmeasured) | `~79%` bound in human plasma (`fu ~ 0.21`) |
| **Human Total `Cmax`** | **N/A** (0 nM verified) | Not publicly reported in humans |
| **Human Unbound `Cmax,u`** | **N/A** (0 nM verified) | Not publicly reported in humans |
| **Half-life (`t1/2`) & BBB** | **N/A** (unmeasured) | Vehicle/species-dependent preclinical PK |

---

## 4. Target Potency vs. Unbound Exposure Comparison

- **In Silico Affinity Estimate**: `consensus_kcal = -11.399 kcal/mol` (`md_verdict: STABLE_BINDER`) corresponds thermodynamically ($\Delta G = RT \ln K_d$) to:
  - $K_d \approx 4.41\text{ nM}$ at $298.15\text{ K}$ ($25^\circ\text{C}$)
  - $K_d \approx 9.20\text{ nM}$ at $310.0\text{ K}$ ($37^\circ\text{C}$)
- **Realistic Experimental Potency Expectation**: Consensus docking/MD scores commonly over-predict biochemical potency by 1–3 orders of magnitude; a realistic experimental human CD38 NADase $IC_{50}$ target window for an unoptimized AI hit is **10–500 nM** (for context, the optimized clinical-candidate-class inhibitor MK-0159 exhibits human CD38 $IC_{50} = 22\text{ nM}$ and murine $IC_{50} = 3\text{ nM}$ per PMID `35762533`, descending from the 78c thiazoloquin(az)olin(on)e series in PMID `25828863`).
- **Exposure Margin (`Cmax,u / IC50`)**: **0 / Unestablished**. Because there is zero human oral PK data, `CD38-MORPH-QONE-03` cannot currently reach or sustain unbound plasma concentrations above the 4.4–22+ nM range required for CD38 enzymatic inhibition and $\text{NAD}^+$ preservation.

---

## 5. ClinicalTrials.gov Aging / CD38 Audit

- **Candidate Trials (`CD38-MORPH-QONE-03` / `AI_DES_a1b5f4dd`)**: **0 trials** (`clinical_trials_count: 0`).
- **Broader CD38 + Aging / Senescence / NAD+ Landscape**: A live ClinicalTrials.gov v2 search (`CD38 AND (aging OR senescence OR NAD)`) yielded **zero interventional trials of small-molecule CD38 enzymatic inhibitors** (including 78c or MK-0159) in aging or age-related $\text{NAD}^+$ decline; returned studies with CD38 mentions were observational or non-CD38-inhibitor trials (e.g., `NCT02577731` evaluating elderly hematopoietic stem cell dysfunction after severe injury; `NCT01969058` evaluating isotretinoin on HIV immune activation).

---

## 6. Formulation & Preclinical Gating Recommendations

Before `CD38-MORPH-QONE-03` can be evaluated for chronic or pulse exposure:
1. **Biochemical & Cellular Potency**: Confirm enzymatic $IC_{50}$ against recombinant human CD38 NADase/cyclase and intracellular $\text{NAD}^+$ rescue.
2. **In Vitro ADME**: Measure kinetic solubility (pH 1.2/6.8), Caco-2 permeability/efflux, human hepatocyte $CL_{int}$ (specifically monitoring Phase II phenolic `3-OH` glucuronidation/sulfation), and human plasma $f_u$.
3. **Formulation Workaround**: Because the N-acylated neutral scaffold lacks an ionizable amine for salt formation, preclinical oral dosing will likely require **amorphous solid dispersion (ASD)**, lipid-based/SNEDDS vehicles, or a **phenolic ester/carbamate prodrug** on the `3-OH` group if first-pass conjugation limits `%F`.