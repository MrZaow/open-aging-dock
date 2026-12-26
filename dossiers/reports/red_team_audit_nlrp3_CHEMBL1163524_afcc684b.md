<!-- task_key=red_team_audit:nlrp3_CHEMBL1163524 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

## Red-Team Audit: `nlrp3_CHEMBL1163524` (`CHEMBL1163524` / PubChem CID `46906281`)

### 1. Challenge to `PROMISING_NOVEL` & Compute Gate
The prior `PROMISING_NOVEL` verdict should be **downgraded** and **additional GPU MD compute halted** until wet-lab triage occurs.
- **Zero on-target validation:** `CHEMBL1163524` (`3-[4-(4-fluorobenzoyl)piperidine-1-carbonyl]benzenesulfonamide`) has **0 NLRP3 bioactivity records** in ChEMBL, **0 PubMed citations** (`pubmed_novelty: []`, `pubmed_pk_safety: []`), and **0 clinical trials**.
- **False reassurance from single off-target data:** The sole experimental record (`chembl_total_nM_records: 1`) is `CHEMBL4235` (`11-beta-hydroxysteroid dehydrogenase 1`, `IC50 > 30000.0 nM`). Inactivity on one unrelated steroid dehydrogenase does not validate NLRP3 potency (`-9.251 kcal/mol` docking and `1.598 Å` MD RMSD are uncalibrated in silico proxies) or broader proteome selectivity.

---

### 2. Novelty, Class Precedent & CAS / Vendor Access
- **Target/chemotype novelty is limited:** Sulfonamide-bearing NLRP3 inhibitors are heavily mined (e.g., diarylsulfonylureas such as MCC950/CRID3), and `4-(4-fluorobenzoyl)piperidine` coupled to arylsulfonamide scaffolds has prior medicinal chemistry precedent (e.g., US Patent `5,478,846` for 1-piperidinyl alkanoarylsulfonamide class III antiarrhythmics).
- **CAS & procurement gap:** `pubchem_cas: []` — no verified CAS registry number is linked to CID `46906281`, indicating that despite `phase: "Catalog"`, off-the-shelf availability cannot be assumed and custom/make-on-demand synthesis may be required.

---

### 3. Structural & Off-Target Liabilities Masked by `Ro5: 0` / `PAINS: 0`
1. **Carbonic Anhydrase (hCA I / II / IX / XII) Zinc-Binding Trap (High Risk):**
   - `CHEMBL1163524` contains an unhindered, unsubstituted **primary benzenesulfonamide (`Ar-SO2NH2`)** at the meta position. Primary aryl sulfonamides are the canonical zinc-binding pharmacophore for human carbonic anhydrases.
   - Notably, even the sulfonylurea NLRP3 benchmark **MCC950** was shown via chemical proteomics (photoaffinity probe `IMP2070`) to bind and noncompetitively inhibit **CA2**; an exposed primary `-SO2NH2` carries far higher risk of nanomolar hCA I/II inhibition.
2. **hERG (Kv11.1) & Monoaminergic GPCR Liability (Moderate-to-High Risk):**
   - The **`4-(4-fluorobenzoyl)piperidine`** moiety is a classic butyrophenone/ketanserin-like fragment (and core to antiarrhythmic sulfonamide patents). While acylation of the piperidine nitrogen as a neutral tertiary benzamide attenuates classic basic-amine hERG binding, the para-fluorobenzoyl + arylsulfonamide pharmacophore still requires direct **hERG** and CNS GPCR (D2/5-HT2A/α1) counter-screening.

---

### 4. PK Realism: Oral %F, Unbound $C_{max,u}$ vs $\text{IC}_{50}$, and BBB
- **Oral %F vs RBC CA II sink:** With MW `390.4`, XLogP `1.9` (`ALogP 2.21`), and `4` rotatable bonds, passive oral absorption could be moderate, **but** high-abundance erythrocyte CA I/II binding of primary benzenesulfonamides characteristically causes massive whole-blood sequestration, nonlinear PK, and suppressed **unbound plasma $C_{max,u}$**.
- **Target-coverage realism:** Clinical-grade NLRP3 inhibitors achieve single-digit nanomolar cellular potency (e.g., **MCC950** cellular $\text{IC}_{50} \approx 7.5\text{–}8\text{ nM}$; **NT-0796** human whole-blood $\text{IC}_{50} \approx 6.8\text{ nM}$) to sustain $C_{max,u} > \text{IC}_{50}$. A docking hit without measured potency is frequently micromolar or inactive in human whole blood, rendering free plasma coverage unrealistic if CA II sequesters free drug.
- **BBB penetration:** Polarity from `-SO2NH2` + tertiary amide + aryl ketone at `XLogP 1.9` does not favor reliable passive CNS exposure (unlike prodrug **NT-0796**, engineered to deliver CSF concentrations above $\text{IC}_{50}$), and P-gp efflux is unknown.

---

### 5. Safety: DILI, On-Target NLRP3 Effects & Chronic vs Pulse Regimen
- **DILI:** **MCC950** was halted in Phase II (rheumatoid arthritis) due to **hepatotoxicity (DILI)**, whereas **dapansutrile** and **NT-0796** avoided clinical DILI. Although `CHEMBL1163524` lacks MCC950's furan ring, primary aryl sulfonamides carry class hypersensitivity/reactive-metabolite risks with zero hepatocyte or DILI profiling.
- **On-target pharmacology & regimen:** Broad or chronic systemic NLRP3 suppression risks **impaired pathogen containment / opportunistic infections** unless NLRC4/AIM2/NLRP1 are spared. For chronic aging/inflammaging regimens, daily dosing would compound chronic **CA I/II inhibition** (metabolic acidosis, electrolyte imbalance, nephrolithiasis) and any residual hERG/DILI risk; a **pulse regimen** only mitigates cumulative exposure if acute flare modulation is intended and cannot rescue an unselective CA inhibitor.

---

### 6. Pre-MD Experimental Gate (Required Before Any Further Compute)
1. Verify vendor stock / synthesis route (missing CAS).
2. Primary **NLRP3** human PBMC / whole-blood IL-1β $\text{IC}_{50}$ (target $<100\text{ nM}$) + **NLRC4/AIM2** selectivity.
3. **hCA I / II** enzymatic counter-screen ($\text{IC}_{50}$ and RBC partitioning / $f_{u,p}$).
4. **hERG** patch-clamp ($\text{IC}_{50} > 10\text{ }\mu\text{M}$) and primary hepatocyte / GSH-trapping DILI screen.