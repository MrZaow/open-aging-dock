<!-- task_key=synthesis_dossier:ephx2_CHEMBL2107826 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=@MrZaow (gemini-flash) -->

# Tier 7 Translational Wet-Lab Dossier: Vibegron (`CHEMBL2107826`) -> Soluble Epoxide Hydrolase (`EPHX2` / sEH)

**Candidate ID:** `ephx2_CHEMBL2107826` | **Target:** Soluble epoxide hydrolase (sEH / `EPHX2`) | **Verdict:** `SYNTHESIS_READY`

---

## 1. Candidate Summary & In Silico Rationale

| Parameter | Verified Value |
| :--- | :--- |
| **Compound Name** | Vibegron (`MK-4618`; marketed as Gemtesa / Obgemsa) |
| **Identifiers** | ChEMBL: `CHEMBL2107826` \| PubChem CID: `44472635` \| CAS: `1190389-15-1` |
| **Clinical Phase** | `Launched` (oral $\beta_3$-adrenergic receptor agonist for overactive bladder) |
| **Physicochemical** | MW: `444.5` g/mol \| XLogP: `1.8` \| Rotatable Bonds: `6` |
| **Canonical SMILES** | `O=C(Nc1ccc(C[C@@H]2CC[C@H]([C@H](O)c3ccccc3)N2)cc1)[C@@H]1CCc2nccc(=O)n21` |
| **In Silico Support** | Consensus docking: `-11.621` kcal/mol \| MD verdict: `STABLE_EXPLICIT` (mean RMSD `2.23` Å) |
| **Literature Novelty** | No prior pharmacological/functional link between vibegron and sEH / `EPHX2` (`pubmed_novelty`: `[]`) |

---

## 2. Verified Commercial Sourcing (<= 1 Week Delivery)

Vibegron (CAS `1190389-15-1`) is an off-the-shelf launched small molecule stocked by major reagent suppliers with standard express shipping (<= 1 week):

- **MedChemExpress (MCE):** Catalog No. `HY-19933`
- **Cayman Chemical:** Item No. `33386`
- **Sigma-Aldrich / Ambeed:** Vendor SKU `AMBH9A7EA529`

**Reference Positive-Control Inhibitor Sourcing:**
- **TPPU** (CAS `1222780-33-7`; human sEH $\text{IC}_{50} = 3.7\text{ nM}$): stocked by Cayman Chemical, MedChemExpress, and R&D Systems.
- **AUDA** (alternative urea-based sEH positive control): stocked by Cayman Chemical.

---

## 3. Clinical PK, Unbound $C_{\max}$ & Feasibility (Chronic vs. Pulse Regimen)

### Human Clinical Pharmacokinetics (75 mg Oral QD, FDA/EMA Label)
- **Approved Regimen:** 75 mg orally once daily ($T_{\max}$ = 1–3 h; steady state reached within 7 days; $R_{ac} \approx 1.7$ for $C_{\max}$; high-fat meal reduces $C_{\max}$ by ~63%).
- **Half-Life:** Effective $t_{1/2} = 30.8\text{ h}$ (terminal $t_{1/2} \approx 84\text{ h}$).
- **Steady-State Total $C_{\max}$:** $150 \pm 103\text{ ng/mL}$ (mean $\pm$ SD), corresponding to **$337.5\text{ nM}$** ($\text{MW} = 444.5\text{ g/mol}$; $\pm 1\text{ SD}$ range $\approx 106\text{–}569\text{ nM}$).
- **Plasma Protein Binding & Unbound $C_{\max,u}$:** ~50% bound (49.6%–51.3%, concentration-independent from 0.1 to $100\ \mu\text{M}$; $f_u \approx 0.50$).
  $$C_{\max,u} \approx 337.5\text{ nM} \times 0.50 \approx \mathbf{169\text{ nM}}$$

### Feasibility Assessment & Regimen Implications
- **Chronic 75 mg QD Feasibility Threshold:** Because $C_{\max,u} \approx 169\text{ nM}$ and the long effective $t_{1/2}$ (30.8 h) maintains sustained trough exposure, direct chronic repurposing requires biochemical human sEH **$\text{IC}_{50} \lesssim 150\text{–}300\text{ nM}$** (ideally $\le 100\text{ nM}$ for $>50\%$ trough target engagement).
- **Pulse vs. Chronic Trade-off:** If experimental sEH $\text{IC}_{50}$ falls between $300\text{ nM}$ and $1\ \mu\text{M}$, chronic 75 mg QD exposure is sub-$\text{IC}_{50}$; short-term pulse regimens or dose escalation above 75 mg would be needed (requiring dedicated Phase 1 safety/PK review, e.g., building on `NCT01628042` / `NCT05491525`). If $\text{IC}_{50} > 1\ \mu\text{M}$, systemic repurposing is unfeasible and vibegron should serve only as a medicinal chemistry scaffold.
- **On-Target $\beta_3$-AR Engagement & Safety Margins:** ChEMBL records (`21` nM records) establish primary $\beta_3$-AR agonism at $\text{EC}_{50} = 1.1\text{–}1.6\text{ nM}$ (`CHEMBL246`, human; `CHEMBL3124732` $\text{EC}_{50} = 0.57\text{–}7.1\text{ nM}$), ~100-fold below $C_{\max,u}$ (169 nM), meaning $\beta_3$-AR will be saturated during any systemic regimen. Conversely, off-target liabilities are clean: $\beta_1$-AR (`CHEMBL213`) and $\beta_2$-AR (`CHEMBL210`) $\text{IC}_{50} > 20{,}000\text{ nM}$; hERG (`CHEMBL240`), $\text{Ca}_\text{v}1.2$ (`CHEMBL1940`), and $\text{Na}_\text{v}1.5$ (`CHEMBL1980`) $\text{IC}_{50} > 30{,}000\text{ nM}$; SERT (`CHEMBL228`) $\text{IC}_{50} > 10{,}000\text{ nM}$; CYP2C9/2D6/3A4 (`CHEMBL3397`/`289`/`340`) $\text{IC}_{50} > 100{,}000\text{ nM}$.

---

## 4. Wet-Lab Biochemical $\text{IC}_{50}$ / $K_i$ Assay Protocol & Pitch

### Tier 1: Human Recombinant sEH Fluorometric PHOME Assay (96-Well)
- **Enzyme Source:** Recombinant human sEH (`EPHX2`), diluted immediately before use to 3–12 ng/mL final well concentration.
- **Buffer:** 25–50 mM Bis-Tris–HCl, **pH 7.0**, containing **0.1 mg/mL BSA** (essential to block nonspecific lipophilic binding and prevent fatty acids from occupying the active site). Include a parallel +/- 0.01% Triton X-100 check for any hit to exclude colloidal aggregation.
- **Substrate:** **PHOME** [Cyano(6-methoxynaphthalen-2-yl)methyl *cis*-3-phenylglycidate], final concentration **$50\ \mu\text{M}$** (from DMSO stock; keep final DMSO $\le 1\%$ across all wells).
- **Test Range (Vibegron, `HY-19933` / `33386`):** 11-point 3-fold serial dilution from **$100\ \mu\text{M}$ down to $1.7\text{ nM}$** in triplicate.
- **Controls:**
  - *Reference Positive Control:* **TPPU** (CAS `1222780-33-7`, expected human sEH $\text{IC}_{50} \approx 3.7\text{ nM}$), 11-point titration from $1\ \mu\text{M}$ to $0.017\text{ nM}$ (+ 300 nM full-inhibition control wells; optional **AUDA** comparator).
  - *100% Activity Control:* Enzyme + 1% DMSO vehicle.
  - *Blank Control:* Assay buffer + PHOME without enzyme.
- **Procedure & Readout:**
  1. Dispense $10\text{–}20\ \mu\text{L}$ compound/control + $130\ \mu\text{L}$ diluted human sEH into black 96-well microplates (150–200 $\mu$L final volume).
  2. Pre-incubate **5–15 min** at 25°C (or 37°C) for binding equilibration.
  3. Initiate reaction with $50\ \mu\text{L}$ PHOME ($50\ \mu\text{M}$ final).
  4. Read fluorescence kinetically every 1–3 min for 20–40 min ($\lambda_{\text{ex}} = 330\text{–}360\text{ nm}$, $\lambda_{\text{em}} = 460\text{–}465\text{ nm}$). Calculate initial velocity ($\Delta F/\Delta t$), normalize % remaining activity vs. vehicle/blank, and fit 4PL nonlinear regression for $\text{IC}_{50}$.
- **Assay QC Gates:** $Z'$-factor $\ge 0.50$, signal-to-background $\ge 5$, TPPU $\text{IC}_{50}$ within 2-fold of `3.7 nM`, Hill slope $0.8\text{–}1.5$.

### Tier 2: $K_i$ Determination, Counter-Screen & Orthogonal Go/No-Go
1. **Mode-of-Inhibition / $K_i$ (if PHOME $\text{IC}_{50} \le 1\ \mu\text{M}$):** Re-run vibegron across 5–6 PHOME concentrations ($5\text{–}100\ \mu\text{M}$) to establish competitive vs. mixed inhibition and calculate $K_i$ via Cheng-Prusoff / Morrison fitting.
2. **Primary-Target Counter-Screen ($\beta_3$-AR, `CHEMBL246`):** Run a parallel human $\beta_3$-AR cAMP functional assay (expected $\text{EC}_{50} \approx 1.1\text{–}1.6\text{ nM}$) on the same stock solution to verify compound integrity and quantify the sEH/$\beta_3$-AR selectivity window.
3. **Orthogonal Native-Substrate Confirmation (if $\text{IC}_{50} \le 500\text{ nM}$):** Confirm inhibition of endogenous 14,15-EET hydrolysis to 14,15-DHET by LC-MS/MS in human sEH / hepatocyte lysate before advancing to aging/inflammation phenotypic assays.

### Decision Pitch
- **GO (Chronic Repurposing):** Human sEH $\text{IC}_{50} \le 200\text{ nM}$, clean detergent insensitivity, and confirmed 14,15-EET stabilization.
- **HIT-TO-LEAD ONLY:** $\text{IC}_{50} = 0.3\text{–}5\ \mu\text{M}$ (below clinical $C_{\max,u} \approx 169\text{ nM}$); leverage the `-11.621` kcal/mol binding pose to optimize potency and dial out $\beta_3$-AR agonism.
- **NO-GO:** $\text{IC}_{50} > 10\ \mu\text{M}$ or detergent-sensitive aggregation.