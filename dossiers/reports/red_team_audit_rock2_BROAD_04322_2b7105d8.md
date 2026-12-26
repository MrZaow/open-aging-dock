<!-- task_key=red_team_audit:rock2_BROAD_04322 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=@MrZaow (gemini-flash) -->

## Red-Team Audit: Terguride (`BROAD_04322`) vs. ROCK2

### 1. Executive Critique & Gate Decision
**Verdict:** `NEEDS_COUNTER_SCREEN` (halt further GPU MD compute until a cell-free biochemical ROCK2/ROCK1 IC50 counter-screen is run).

The prior `UNCERTAIN_NEEDS_DATA` assessment (`-9.961 kcal/mol`, MD RMSD `1.518 Å`, Tanimoto `0.1856`) correctly identified low novelty overlap and D2/5-HT2A off-target dominance, **but underestimated the clinical PK barrier and missed an upstream pathway confounder**:
1. **Unbound PK Gap (`~37–75×` worse than total Cmax suggests):** Human plasma protein binding is **~80%** ($f_u \approx 0.20$), reducing the 1 mg oral total $C_{\max}$ (`2.3 ± 0.7 ng/mL`, ~6.8 nM) to an **unbound $C_{\max,u}$ of ~1.35 nM** (~0.68 nM at the standard 0.5 mg clinical tablet dose), coupled with a short elimination $t_{1/2}$ of **~1.5 h**.
2. **Upstream Pathway Confounder (5-HT2B $\rightarrow$ RhoA/ROCK):** Terguride is a potent **5-HT2B antagonist** and received US/EU orphan designation for pulmonary arterial hypertension (PAH) precisely because 5-HT2B blockade suppresses downstream RhoA/ROCK-mediated smooth muscle proliferation. Consequently, **cell-based or phenotypic ROCK pathway readouts will yield false-positive "ROCK2 inhibition"** unless decoupled via a cell-free biochemical kinase assay.

---

### 2. PubMed & ChEMBL Novelty Check
- **PubMed (`esearch`):** `0` hits for `terguride[Title/Abstract] AND (ROCK2 OR ROCK1 OR "Rho-associated" OR "Rho kinase")`.
- **ChEMBL (`CHEMBL73151`, 105 bioactivity records):** `0` reported kinase or ROCK1/ROCK2 inhibition entries.
- **Verified Primary/Off-Target Potencies (`CHEMBL73151`):**
  - `CHEMBL339` Dopamine D2: `IC50 = 4.0 nM` (literature brain/pituitary $K_i \approx 0.39\text{–}1.0\text{ nM}$)
  - `CHEMBL5377` Serotonin 5-HT2A: `EC50 = 3.8 nM` (plus low-nanomolar 5-HT2B antagonism)
  - `CHEMBL234` Dopamine D3: `Potency = 7.9 nM`
  - `CHEMBL273` Serotonin 5-HT1A: `IC50 = 25.0 nM`
  - `CHEMBL265` Dopamine D1A: `IC50 = 69.0 nM`
  - `CHEMBL240` hERG (`KCNH2`): `Potency = 25,118.9 nM` (`~25.1 µM`)

---

### 3. Oral Bioavailability, PK & Dose Realism
| Parameter | Verified Value | Audit Implication |
| :--- | :--- | :--- |
| **Oral Bioavailability (%F)** | **~20%** (human, `PMID:2373136`, `1859510`) | Substantial first-pass clearance; requires oral dose ~5× systemic exposure |
| **Half-life ($t_{1/2}$)** | **~0.2 h** (dist.) / **~1.5 h** (elim.) | Rapid clearance; minimal trough coverage on BID dosing |
| **Total $C_{\max}$ (1 mg PO)** | `2.3 ± 0.7 ng/mL` (**~6.8 nM**) | Matches prior total $C_{\max}$ estimate |
| **Plasma Protein Binding** | **~80%** ($f_u \approx 0.20$) | **Unbound $C_{\max,u} \approx 1.35\text{ nM}$** (1 mg) / **~0.68 nM** (0.5 mg) |
| **Predicted ROCK2 $K_d$** | **~50 nM** (prior estimate) | **~37× deficit** at 1 mg peak $C_{\max,u}$; **>70×** at 0.5 mg clinical unit dose |

- **Delivery Verdict:** Oral absorption (~20% F) and rapid elimination ($t_{1/2} \approx 1.5\text{ h}$) cannot sustain unbound concentrations anywhere near 50 nM without large dose escalation, which is blocked by sub-nanomolar/low-nanomolar D2/5-HT2A/5-HT2B saturation. No special formulation (liposomal/sublingual) resolves the narrow therapeutic index against D2/5-HT2A; only medicinal chemistry optimization removing the ergoline GPCR pharmacophore could rescue a true ROCK2 hit.

---

### 4. Regimen & Safety Fit
- **Classification:** **Not viable for chronic systemic oral ROCK2 repurposing** at escalated doses; at approved hyperprolactinemia dosing (`0.5 mg BID` = `1 mg/day`, `Teluron` / `Mysalfon`), safety/tolerability is clinically acceptable (`PMID:20039417` 12-week fibromyalgia RCT; Phase IIa PAH `TERPAH-001` failed hemodynamic/exercise efficacy endpoints rather than catastrophic toxicity).
- **Safety Margins:**
  - **hERG (`CHEMBL240`):** `25.1 µM` (`>10,000×` above $C_{\max,u}$) — low QT/arrhythmia risk.
  - **Valvulopathy:** Lacks ergot 5-HT2B *agonist* liability (acts as a 5-HT2B *antagonist*).
  - **On-Target GPCR Ceiling:** Escalating exposure toward 50+ nM unbound would maximally engage D2/D3/5-HT2A/5-HT2B/5-HT1A, causing severe prolactin suppression, nausea/emesis, orthostatic hypotension, and CNS neuroendocrine effects. Even intermittent pulsing cannot bypass acute D2/5-HT2A saturation at peak.

---

### 5. Lab & Commercial Access
- **Identifiers:** CAS `37686-84-3` | PubChem CID `443951` | ChEMBL `CHEMBL73151` | MW `340.5` | XLogP `2.5`.
- **Vendors & Regulatory Status:** Commercially available as a research standard from **Sigma-Aldrich**, **MedChemExpress**, and **Cayman Chemical**. Clinically approved as a prescription tablet (`0.5 mg`, **Teluron** in Japan; formerly **Mysalfon** in Czech Republic) — **not OTC** and not a cheap global OTC generic.

---

### 6. Required Gate Before Any Further GPU MD
1. **Cell-free biochemical ROCK2 & ROCK1 enzymatic $IC_{50}$ assay** (e.g., ADP-Glo or TR-FRET at physiological ATP).
2. **Stop/Go Criterion:** Proceed to further MD/analoging **only if direct biochemical ROCK2 $IC_{50} \le 5\text{ nM}$**; if $IC_{50} > 10\text{ nM}$, **immediately reject/downgrade** for systemic repurposing due to the `~1.35 nM` unbound $C_{\max,u}$ and `0.4–4 nM` D2/5-HT2A potency wall.