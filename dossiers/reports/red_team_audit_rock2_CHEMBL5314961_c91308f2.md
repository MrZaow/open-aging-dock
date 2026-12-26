<!-- task_key=red_team_audit:rock2_CHEMBL5314961 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

## Red-Team Audit: Ocedurenone (`CHEMBL5314961`) vs. ROCK2

**Audit Verdict:** `DOWNGRADE_RISK` (downgrading from `UNCERTAIN_NEEDS_DATA`)  
**Compound:** Ocedurenone (KBP-5074) | **ChEMBL:** `CHEMBL5314961` | **PubChem CID:** `75593324` | **CAS:** `1359969-24-6`  
**Physchem:** MW `504.0` g/mol, `XLogP` `4.8`, Rotatable Bonds `3` | **In Silico:** Consensus `-10.236 kcal/mol`, MD `STABLE_BINDER` (`1.633 Å`)

---

### 1. Challenge to Prior Verdict & In Silico Rationale
The prior triage (`UNCERTAIN_NEEDS_DATA`) flagged missing ROCK2 `IC50`, hERG, and hyperkalemia margins while highlighting a favorable MD RMSD (`1.633 Å`). However, clinical PK and regulatory status already invalidate the repurposing premise before additional GPU MD compute is warranted:
1. **Structural/Target Mismatch:** Ocedurenone is a selective **non-steroidal mineralocorticoid receptor (MR) antagonist** (nuclear hormone receptor; reported MR `IC50 ≈ 2.7 nM`), not an ATP-competitive serine/threonine kinase inhibitor.
2. **Terminated Phase 3 Asset:** The pivotal Phase 3 **CLARION-CKD** trial (`NCT04968184`, 666 participants) evaluating 0.25–0.5 mg/day in Stage 3b/4 CKD with uncontrolled hypertension was **TERMINATED** following an interim futility analysis (lack of primary SBP efficacy).

---

### 2. Clinical Audit Checklist

#### A. PubMed & Bioactivity Novelty
- **Zero ROCK2 Evidence:** Pre-fetched ChEMBL (`chembl_total_nM_records: 0`), PubMed (`pubmed_novelty: []`), and EuropePMC searches confirm **no published experimental or biochemical evidence** linking ocedurenone/KBP-5074 to ROCK2 inhibition or modulation. Both MR antagonists and ROCK2 inhibitors co-occur only in broad cardiorenal/fibrosis literature reviews.

#### B. Oral Bioavailability, Metabolism & Delivery
- **Absorption & Formulation:** Orally bioavailable small molecule steadily absorbed with median `Tmax = 3–4 h` in healthy subjects (`PMID: 38329646`, `NCT04534699`; tablet vs. capsule bioavailability evaluated in `NCT03340753`). No phytosome/liposomal delivery is required for oral absorption.
- **Metabolism & DDI Liability:** Primarily metabolized by **CYP3A4** (`PMID: 37357226`, `NCT04606537`). Strong CYP3A inhibition (itraconazole) cuts oral clearance by **51%** and increases `AUC0-inf` by **104%**, whereas rifampin increases clearance **6.4-fold** and reduces `AUC0-inf` by **84%**. It is a substrate of **P-gp** and **BCRP** efflux transporters and inhibits BCRP, BSEP, MDR1, MATE1/2-K, OATP1B1/3, and OCT1 *in vitro* (no CYP inhibition at clinical doses).

#### C. Clinical PK vs. Affinity Realism (Critical Bottleneck)
- **Extreme Protein Binding & Sub-Nanomolar Unbound Exposure:** At the top clinical dose (`0.5 mg`), single-dose total `Cmax` is **5.7–9.7 ng/mL** (`11.3–19.2 nM` at MW `504.0`). However, plasma protein binding is **>99.7%** (`fu < 0.003`, `PMID: 38329646`), giving an **unbound single-dose `Cmax,u` of only ~34–58 pM (`0.034–0.058 nM`)**.
- **Accumulation Ceiling:** Even accounting for steady-state accumulation from its long terminal half-life (`t1/2 = 65.7 h` in healthy controls, `75.6 h` in moderate hepatic impairment; `PMID: 38329646`), steady-state `Cmax,u` remains sub-nanomolar (~0.15–0.3 nM). While adequate for high-affinity primary MR antagonism (`IC50 ≈ 2.7 nM`), this exposure is **2–4 orders of magnitude below** typical off-target kinase inhibition thresholds unless ROCK2 affinity were picomolar.

#### D. Regimen & Safety Fit
- **Classification:** **Unsuitable for `CHRONIC_DAILY_CANDIDATE` for longevity/aging (`DOWNGRADE_RISK`; at most `INTERMITTENT_PULSE_ONLY` in research, clinically unapproved).**
- **On-Target & PK Liabilities:** Chronic daily dosing in normotensive/aging populations risks **hyperkalemia**, **hypotension**, and hemodynamic **eGFR decline**—class-wide MRA liabilities amplified by a **65.7–75.6 h half-life** (`PMID: 38329646`) that delays drug washout if hyperkalemia develops. Dose escalation above `0.5 mg/day` to chase putative ROCK2 engagement is clinically blocked by MR-mediated hyperkalemia. Note: preclinical rat studies showed a 39-fold wider therapeutic index vs. eplerenone for serum K+ vs. albuminuria (`PMID: 34248613`), and Phase 2b **BLOCK-CKD** (`NCT03574363`, `PMID: 37471468`) reported manageable K+ rises at `0.25–0.5 mg`, but Phase 3 (`NCT04968184`) failed for futility.

#### E. Lab & OTC Access
- **CAS:** `1359969-24-6`.
- **Availability:** **Not approved, not OTC, and not a cheap generic.** Investigational/discontinued Phase 3 drug (KBP Biosciences / Novo Nordisk); accessible only as a specialty research chemical for *in vitro* / preclinical verification.

---

### 3. Recommendation
Halt further GPU MD compute on `CHEMBL5314961` for ROCK2. Because of the **picomolar unbound human `Cmax` (`~34–58 pM`)**, **>99.7% PPB**, **CYP3A4/efflux DDI profile**, **on-target MR hyperkalemia/hypotension ceiling**, and **Phase 3 termination (`NCT04968184`)**, ocedurenone is a high-risk repurposing candidate. Only reconsider if a low-cost biochemical ROCK2 `IC50` assay (plus hERG counter-screen) unexpectedly demonstrates sub-nanomolar (`<1 nM`) ROCK2 potency.