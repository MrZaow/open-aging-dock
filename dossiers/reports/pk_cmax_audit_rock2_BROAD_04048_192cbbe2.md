<!-- task_key=pk_cmax_audit:rock2_BROAD_04048 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-flash) -->

## Tier 10 PK & Cmax Audit: SN-38 (`rock2_BROAD_04048`) vs. ROCK2

### 1. Compound Identity & Physicochemical Profile
- **Candidate**: SN-38 (`BROAD_04048`; 7-ethyl-10-hydroxycamptothecin), active metabolite of irinotecan (CPT-11) and payload of sacituzumab govitecan.
- **Identifiers**: PubChem `CID 104842`; CAS `86639-52-3` (`113015-38-6`, `110714-48-2`).
- **Properties (PubChem)**: MW `392.4 g/mol`, XLogP `1.4`, Rotatable Bonds `2`.

### 2. Clinical Dosing, Oral Bioavailability (`%F`), and Exposure (`Cmax`)
- **Formulation & Oral `%F`**: SN-38 itself has extremely poor aqueous solubility and is **not** marketed as an oral standalone drug. It is delivered clinically as the water-soluble IV prodrug **irinotecan** (Camptosar FDA label: typically `125 mg/m²` weekly IV over 90 min in FOLFIRI/IFL or `340–350 mg/m²` q3w single-agent) or as an ADC. Experimental oral irinotecan formulations show low, variable systemic bioavailability (**`%F` = 13–21%**).
- **Plasma Protein Binding & Half-Life (Camptosar FDA Label)**:
  - **PPB**: ~**95%** bound (predominantly albumin) $\rightarrow$ unbound fraction $f_u \approx 0.05$.
  - **Terminal $t_{1/2}$**: **10–20 hours** for SN-38 (pH-dependent lactone/carboxylate equilibrium).
- **Human Peak Plasma `Cmax` (90-min IV Irinotecan, Camptosar FDA Label)**:
  - **At `125 mg/m²`**: Total SN-38 $C_{\max} = 26.3 \pm 10.8\text{ ng/mL}$ $\rightarrow$ **$67.0\text{ nM}$** ($0.067\ \mu\text{M}$). Unbound $C_{\max}$ ($f_u = 0.05$) $\approx$ **$3.35\text{ nM}$** ($0.0034\ \mu\text{M}$).
  - **At `340 mg/m²`**: Total SN-38 $C_{\max} = 56.0 \pm 24.5\text{ ng/mL}$ $\rightarrow$ **$142.7\text{ nM}$** ($0.143\ \mu\text{M}$). Unbound $C_{\max}$ ($f_u = 0.05$) $\approx$ **$7.14\text{ nM}$** ($0.0071\ \mu\text{M}$).
- **BBB Penetration**: **Poor**. Brain/CSF accumulation is severely restricted by poor BBB/BTB permeability and active efflux via **P-gp** and **BCRP** transporters.

### 3. PK/PD Comparison vs. Predicted ROCK2 Potency
- **Docking-Derived Potency**: `consensus_kcal = -10.06 kcal/mol` corresponds thermodynamically ($\Delta G = RT \ln K_d$) to a theoretical $K_d \approx 42\text{ nM}$ (298 K) to $82\text{ nM}$ (310 K), and real cellular ROCK2 $IC_{50}$ is typically higher (especially as SN-38 is a Topoisomerase I poison rather than a kinase hinge-binder).
- **Exposure Margin**: Even at maximum tolerated oncology IV doses (`340 mg/m²`), unbound human plasma SN-38 $C_{\max}$ (**3.35–7.14 nM**) remains **6- to 24-fold below** the optimistic thermodynamic $K_d$ (`42–82 nM`).

### 4. Safety Liabilities & ClinicalTrials.gov / PubMed Evidence
- **FDA Boxed Warning (Camptosar)**: Life-threatening **early and late diarrhea** (cholinergic and mucosal injury; gut microbiome reactivation, cf. `PMID:43193733`, `PMID:43167826`) and **severe neutropenia/myelosuppression**. Exposure and toxicity are strongly modulated by **UGT1A1** polymorphism (`PMID:43110190`, `PMID:43109090`).
- **ClinicalTrials.gov**: All retrieved studies (`NCT01277406`, `NCT00969033`, `NCT05025033`, `NCT03977233`, `NCT05954078`, plus `NCT06028932` in `PMID:43162283`) are cytotoxic oncology trials (colorectal, pancreatic, ovarian cancers). There are **no aging or longevity trials** for SN-38.

### 5. Verdict: `PK_SAFETY_BLOCK`
SN-38 is fundamentally blocked from repurposing as a ROCK2 inhibitor for aging/chronic indications due to its severe cytotoxic **FDA Boxed Warning** (dose-limiting neutropenia and life-threatening diarrhea), lack of an oral standalone formulation, poor BBB penetration (P-gp/BCRP efflux), and sub-therapeutic unbound plasma $C_{\max}$ (`3.4–7.1 nM` at toxic IV oncology doses vs. `~42–82 nM` predicted ROCK2 $K_d$).