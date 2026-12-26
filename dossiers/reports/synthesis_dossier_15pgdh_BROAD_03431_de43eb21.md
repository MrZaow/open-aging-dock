<!-- task_key=synthesis_dossier:15pgdh_BROAD_03431 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=@MrZaow (gemini-flash) -->

# Translational Synthesis Dossier: Picotamide (`15pgdh_BROAD_03431`)

**Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`, encoded by *HPGD*)  
**Candidate:** Picotamide (`BROAD_03431`, brand name *Plactidil*)  
**Clinical Status:** Launched (antiplatelet / dual thromboxane A2 synthase inhibitor & TP receptor antagonist)  
**In Silico Consensus Score:** `-9.861 kcal/mol` (`md_verdict`: pending / not yet evaluated; `md_rmsd_mean_A`: N/A)  
**PubMed Novelty Hit Count:** `0` (`pubmed_novelty: []` — novel repurposing hypothesis for 15-PGDH)

---

## 1. Chemical Identity & Commercial Sourcing (<= 1 Week Delivery)

* **Preferred Name:** Picotamide (4-methoxy-*N*,*N*'-bis(pyridin-3-ylmethyl)benzene-1,3-dicarboxamide)
* **SMILES:** `COc1ccc(C(=O)NCc2cccnc2)cc1C(=O)NCc1cccnc1`
* **Molecular Formula / MW:** $\text{C}_{21}\text{H}_{20}\text{N}_4\text{O}_3$ / `376.42 g/mol`
* **Verified CAS Numbers:**
  * Anhydrous: `32828-81-2`
  * Monohydrate: `80530-63-8`
* **Verified PubChem CIDs:** `4814` (anhydrous) / `6419975` (monohydrate)
* **Off-the-Shelf Vendor Catalogs (standard <= 1 week shipping):**
  * **MedChemExpress (MCE):** Cat. No. `HY-B1735` (Picotamide; monohydrate CAS `80530-63-8` also stocked)
  * **Cayman Chemical:** Item No. `21690` (Picotamide)
  * **Sigma-Aldrich / MilliporeSigma:** Cat. No. `P8477` (Picotamide)

---

## 2. Clinical PK, Dosing & Unbound $C_{\max}$ Feasibility Analysis

Picotamide is a clinically launched oral antithrombotic agent with established multi-year human safety data in peripheral artery disease (PAD) and diabetic vascular disease (PMIDs `32819249`, `26274912`, `9818786`, `10367219`).

* **Standard Clinical Regimen:** `300 mg` oral BID or TID (`600–900 mg/day`)
* **Human PK Parameters (300 mg oral dose):**
  * Total $C_{\max}$: `~2.02 µg/mL` (`~5.37 µM` at MW `376.42 g/mol`, reported `~5.4 µM`)
  * $T_{\max}$: `1.8 ± 0.4 h`
  * Volume of distribution ($V_d$): `~0.65 L/kg`
  * Plasma Protein Binding (PPB): `92%–95%` (unbound fraction $f_u = 0.05\text{–}0.08$)
* **Estimated Unbound Peak Concentration ($C_{\max,u}$):**
  $$C_{\max,u} = C_{\max} \times f_u \approx 5.37\ \mu\text{M} \times (0.05\text{–}0.08) = \mathbf{0.27\text{–}0.43\ \mu\text{M}\ (270\text{–}430\ \text{nM})}$$

### Target Engagement Feasibility & Regimen Strategy
* **Potency Threshold:** Because `Cmax,u` reaches `~270–430 nM` at standard `300 mg` oral dosing, clinical target engagement via repurposing is feasible **only if biochemical 15-PGDH $\text{IC}_{50}$ is $\le 0.3\text{–}0.5\ \mu\text{M}$** (yielding $C_{\max,u}/\text{IC}_{50} \ge 1$ near $T_{\max}$). If $\text{IC}_{50}$ falls in the `1–10 µM` range, picotamide should be treated as a **scaffold/hit for SAR optimization** rather than a direct systemic clinical candidate.
* **Chronic vs. Pulse Regimen:**
  * Although 6-year chronic safety has been reported in diabetic carotid atherosclerosis patients (PMID `9818786`), picotamide exerts dual antiplatelet/antithromboxane pharmacology and carries bleeding liability, particularly with concomitant anticoagulants or antiplatelets (PMID `10367219`).
  * For regenerative/geroprotective 15-PGDH inhibition (elevating local $\text{PGE}_2$ to promote tissue repair), a **pulse/intermittent regimen** is mechanistically preferable to continuous chronic inhibition: it maximizes peak $C_{\max,u}$ coverage around $T_{\max}$ while limiting sustained platelet suppression and cumulative bleeding risk.
  * Note also potential **eicosanoid pathway cross-talk**: inhibiting $\text{TXA}_2$ synthase shifts arachidonic acid/$\text{PGH}_2$ flux toward vasodilatory prostanoids ($\text{PGI}_2$, $\text{PGE}_2$), which could synergize with—or confound—15-PGDH inhibition in vivo.

---

## 3. Biochemical $\text{IC}_{50}$ / $K_i$ Assay Protocol & Wet-Lab Validation Pitch

### Assay Setup (384-Well Plate Format)
* **Enzyme:** Recombinant human 15-PGDH (*HPGD*, `5–10 nM` final; titrated for linear initial velocity over `15–30 min`).
* **Substrate & Cofactor:** `25 µM` $\text{PGE}_2$ + `150 µM` $\text{NAD}^+$.
* **Assay Buffer:** `50 mM` Tris-HCl (`pH 7.5`), `0.01%` Tween-20 (final DMSO `<= 1%`).
* **Readout:** Fluorescence monitoring of NADH generation ($\text{Ex/Em} = 340\text{ nm} / 485\text{ nm}$), kinetic slope or endpoint after linear reaction window.
* **Positive Control Reference Inhibitor:** **SW033291** ($K_i \approx 0.1\ \text{nM}$; $\text{IC}_{50} \approx 1.1\text{–}1.5\ \text{nM}$), run in parallel 10-point dose-response on every plate.
* **Assay QC Benchmark:** Plate $Z'$-factor `>= 0.70` required for acceptance (published 15-PGDH qHTS fluorescence protocol achieves $Z' \approx 0.86$).

### Screening & Mechanism-of-Action Plan
1. **Primary 10-Point $\text{IC}_{50}$ Curve:** Test picotamide (e.g., `100 µM` top concentration, 3-fold serial dilutions, technical triplicates) with `0 min` vs. `30 min` enzyme pre-incubation to detect time-dependent inhibition.
2. **Detergent & Optical Artifact Controls:** Compare activity in `0.01%` vs. `0.1%` Tween-20 (to exclude colloidal aggregation) and run compound + NADH buffer wells (no enzyme) to rule out inner-filter or fluorescence quenching interference at `340/485 nm`.
3. **Mode-of-Inhibition ($K_i$ Matrix):** If primary $\text{IC}_{50} < 10\ \mu\text{M}$, measure initial velocities across a $5 \times 5$ matrix of picotamide vs. $\text{PGE}_2$ (and separately vs. $\text{NAD}^+$) to determine $K_i$ and competitive vs. mixed modality.
4. **Selectivity Counter-Screen:** Profile against **CBR1** (Carbonyl reductase 1, a related SDR family prostanoid oxidoreductase) to confirm target selectivity over broad SDR inhibition.
5. **Orthogonal Cell-Free/Cellular Confirmation:** Quantify $\text{PGE}_2$ preservation (and 15-keto-$\text{PGE}_2$ suppression) by LC-MS/MS in recombinant or primary cell lysate assays prior to advancing to MD simulations or cellular regeneration models.

### Wet-Lab Pitch
Picotamide (`BROAD_03431`) combines a top consensus docking score (`-9.861 kcal/mol`), zero prior 15-PGDH literature overlap, launched human safety, and immediate `<$100` off-the-shelf procurement (CAS `32828-81-2`, MCE `HY-B1735` / Cayman `21690` / Sigma `P8477`). A single 384-well NADH fluorescence plate alongside `SW033291` (`IC50 ~1.1–1.5 nM`) will definitively resolve within 1 week whether picotamide achieves sub-micromolar 15-PGDH potency compatible with its `0.27–0.43 µM` human unbound $C_{\max}$.