<!-- task_key=synthesis_dossier:rock2_BROAD_01132 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=@MrZaow (gemini-flash) -->

# Translational Synthesis Dossier: Cipargamin (`BROAD_01132`) for ROCK2

**Candidate:** `rock2_BROAD_01132` | **Name:** Cipargamin (KAE609 / NITD609) | **Target:** Rho-associated protein kinase 2 (ROCK2)
**In Silico Profile:** Consensus Docking = `-10.971 kcal/mol` | MD Verdict = `STABLE_BINDER` | Mean RMSD = `2.515 Å`

---

## 1. Verified Chemical Identity & Commercial Sourcing (<= 1 Week)

* **PubChem CID:** `44469321` (MW `390.2 g/mol`, XLogP `3.9`, Rotatable Bonds `0`)
* **Canonical SMILES:** `C[C@H]1Cc2c([nH]c3cc(Cl)c(F)cc23)[C@@]2(N1)C(=O)Nc1ccc(Cl)cc12`
* **Verified CAS Numbers:**
  * **`1193314-23-6`** — Primary free-base / clinical active stereoisomer (cipargamin / KAE609 / NITD609).
  * **`1252008-89-1`** — Related PubChem CAS cross-reference (salt/stereoisomeric registry entry).
* **Off-the-Shelf Catalog Vendors (standard <= 1-week dispatch for in-stock solid):**
  * **MedChemExpress (MCE):** Cat. No. **`HY-14430`** (listed as Cipargamin / NITD609 / KAE609).
  * **Cayman Chemical:** Item No. **`30678`** (listed as KAE609 / NITD609).
  * **Sigma-Aldrich / MilliporeSigma:** Listed under CAS **`1193314-23-6`** / NITD-609 via primary catalog distribution.
* **Procurement QC Gate:** Require Certificate of Analysis confirming enantiomeric purity matching PubChem CID `44469321` (`[C@H]` / `[C@@]`), >= 98% chemical purity (LC-MS/HPLC), and 10 mM DMSO stock solubility verification (high lipophilicity, XLogP `3.9`).

---

## 2. Clinical PK, Exposure & Unbound Cmax vs. Target IC50 Feasibility

* **Clinical Maturity:** Phase 2 antimalarial (PfATP4 inhibitor) evaluated across 5 registered Phase 2 trials (`NCT01524341`, `NCT01860989`, `NCT04675931`, `NCT05750628`, `NCT07811882`).
* **Human Pharmacokinetics (PMID `25114127`, `25075952`, `26888514`, `39136464`, `40120754`):**
  * **Absorption & Linearity:** Oral $T_{\max} \approx 2\text{--}3\text{ h}$; dose-proportional $C_{\max}$ and $\text{AUC}$ across single and multi-day oral doses (evaluated from 1 mg to 300 mg; Phase 2 clinical regimens 30–150 mg). High-fat meal lowers $C_{\max}$ by ~27% without reducing total $\text{AUC}$.
  * **Elimination & Clearance:** Terminal $t_{1/2} \approx 20\text{--}30\text{ h}$ (typically ~21–24 h). Negligible renal excretion of unchanged drug ($\le 0.01\%$ in urine); predominantly hepatic/metabolic clearance.
  * **Plasma Protein Binding:** Extensively protein bound ($\ge 99\%$, unbound fraction $f_u \le 0.01$).
* **Safety & Regimen Feasibility (Chronic vs. Pulse):**
  * **Hepatotoxicity Signal:** Early Phase 2 cohorts reported transient, asymptomatic Grade 2–3 liver enzyme elevations (ALT, AST, ALP >3–5× ULN), though subsequent Phase 2 dose-escalation up to 150 mg single dose showed LFT rates comparable to artemether-lumefantrine.
  * **Unbound Exposure Translation:** Because $f_u \le 0.01$, achieving a free plasma $C_{\max,u} \ge 50\text{--}100\text{ nM}$ requires total plasma $C_{\max} \ge 5\text{--}10\ \mu\text{M}$ (~1,950–3,900 ng/mL), corresponding to the upper clinical dose range (75–150 mg oral or IV).
  * **Regimen Verdict:** A **pulse or intermittent dosing regimen** (leveraging the 21–24 h $t_{1/2}$ with LFT monitoring) is substantially more feasible than chronic daily high-dose administration. Repurposing is only viable if wet-lab biochemical **ROCK2 $\text{IC}_{50} \le 50\text{--}100\text{ nM}$** ($K_i \le 50\text{ nM}$) to cover $C_{\max,u}$ within the clinically tolerated hepatic safety window.

---

## 3. Biochemical $\text{IC}_{50}/K_i$ Assay Protocol & Wet-Lab Pitch

### Assay Setup (384-well, ADP-Glo or HTRF KinEASE)
* **Enzyme:** Recombinant human **ROCK2** catalytic domain (active GST/His-tagged, 1–5 nM final; apparent $K_m,\text{ATP}$ spans `0.8–7.4 µM` depending on construct/platform).
* **Substrate & Buffer:** Biotinylated/untagged S6K or MYPT1 peptide substrate (`10–20 µM`) in `40 mM Tris-HCl (pH 7.5)`, `20 mM MgCl2`, `0.1 mg/mL BSA`, `2 mM DTT`, and **`0.01% Triton X-100`** (mandatory detergent to exclude colloidal aggregation given `XLogP = 3.9`).
* **ATP Conditions:**
  * Primary $\text{IC}_{50}$ screen at $[\text{ATP}] \approx K_m$ (verify construct $K_m$ via ATP titration first, typically `1–5 µM`).
  * Mechanism-of-action / $K_i$ determination via Cheng-Prusoff ATP shift at `1 µM`, `10 µM`, and `100 µM` ATP to confirm competitive binding vs. allosteric/non-competitive inhibition.
* **Dose-Response & QC:** 10-point, 3-fold serial dilution (`30 µM` top concentration down to `~1.5 nM`), final `1% DMSO` matched across all wells; technical triplicates. Pass criteria: **$Z'\text{-factor} \ge 0.5$** (target $\ge 0.7$), signal-to-background $\ge 5$, Hill slope `0.8–1.5`.

### Reference Controls & Counter-Screens
* **Selective ROCK2 Control:** **Belumosudil (KD025)** — expected ROCK2 $\text{IC}_{50} \approx 60\text{--}105\text{ nM}$ ($K_i \approx 41\text{ nM}$), ROCK1 $\text{IC}_{50} \approx 24\ \mu\text{M}$ (>200-fold ROCK2 selectivity).
* **Pan-ROCK Control:** **Y-27632** — expected ROCK2 $K_i \approx 300\text{ nM}$ ($\text{IC}_{50} \approx 140\text{--}220\text{ nM}$), ROCK1 $K_i \approx 140\text{ nM}$.
* **Mandatory Counter-Screens:**
  1. **ROCK1 Isoform Selectivity:** Parallel ROCK1 kinase assay under matched $K_m,\text{ATP}$ conditions to benchmark selectivity against belumosudil.
  2. **Detergent-Sensitivity Check:** Compare $\text{IC}_{50}$ at `0.001%` vs `0.05%` Triton X-100 to rule out non-specific aggregation.
  3. **Hepatocyte Cytotoxicity (HepG2 / PHH):** 48–72 h ATP/LDH viability up to `30 µM` to establish an in vitro hepatotoxicity margin alongside clinical ALT signals.

### Go / No-Go Translational Decision Gate
* **GO to Cellular p-MYPT1 / Fibrosis Assay:** ROCK2 biochemical $\text{IC}_{50} \le 100\text{ nM}$ ($K_i \le 50\text{ nM}$), Hill slope ~1.0, detergent-insensitive, and $\ge 10\times$ margin over HepG2 cytotoxicity.
* **NO-GO / Deprioritize:** ROCK2 $\text{IC}_{50} > 500\text{ nM}$ (insufficient unbound plasma coverage at safe clinical doses given $\ge 99\%$ plasma protein binding).