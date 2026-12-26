<!-- task_key=pk_cmax_audit:rock2_BROAD_04322 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Clinical Pharmacokinetics Audit: Terguride (`BROAD_04322`) for ROCK2

## 1. Candidate & Regulatory Profile
- **Compound:** Terguride (`trans`-dihydrolisuride; PubChem CID `443951`; CAS `37686-84-3`; `CHEMBL73151`; MW `340.5 g/mol`; `XLogP = 2.5`).
- **Clinical Status:** Launched outside the US (e.g., Japan as *Teluron*/*Teruron* and Czech Republic as *Mysalfon*) for hyperprolactinemia/prolactinoma; EU orphan drug designation for pulmonary arterial hypertension (PAH).
- **Primary Mechanism:** Ergoline dopamine D2 partial agonist (`IC50 = 4.0 nM`, `CHEMBL339`; `AC50 = 16.0 nM`, `CHEMBL217`), alpha-2B/2C/2A adrenergic ligand (`AC50 = 5.5 / 3.1 / 18.0 nM`), and 5-HT2A/5-HT2B antagonist (`5-HT2A EC50 = 3.8 nM`, `5-HT2B AC50 = 580 nM`). Unlike ergot 5-HT2B agonists (e.g., pergolide, cabergoline), terguride acts as a 5-HT2B antagonist (`PMID 25667920`, `PMID 30207074`), avoiding serotonergic cardiac valvulopathy.

## 2. Human Dosing & Pharmacokinetic Parameters
- **Typical Oral Dosing Regimen:** `0.5–1.5 mg/day` clinically (e.g., `0.25–0.75 mg` twice daily in healthy subjects, `PMID 2373136`; `1.0 mg/day` adjunctively in antipsychotic-induced hyperprolactinemia, `PMID 25187719`; `1 mg` single dose in prolactinoma PK, `PMID 3732377`).
- **Oral Bioavailability (`%F`):** **~20%** in humans across `0.25–0.75 mg` b.d. doses (`PMID 2373136`) and `0.54 mg` in elderly male volunteers (`PMID 1859510`), despite rapid/complete GI absorption, reflecting extensive first-pass hepatic extraction (`CL = 17 mL/min/kg`, `Vd = 0.7 L/kg`).
- **Peak Plasma Concentration (`Cmax`):**
  - **Total `Cmax`:** `2.3 ± 0.7 ng/mL` (mean ± SEM) at `Tmax <= 1 h` following a `1 mg` oral dose in prolactinoma/acromegaly patients (`PMID 3732377`), corresponding to **`6.75 nM`** (SEM range `4.7–8.8 nM`, or `~0.0068 uM`).
  - **Plasma Protein Binding & Unbound `Cmax`:** In vitro plasma protein binding is **~70–80%** (`fu = 0.20–0.30`). Multiplying total `Cmax` (`6.75 nM`) by `fu` yields an **unbound human `Cmax` of `~1.35–2.03 nM`** (`0.00135–0.00203 uM`).
- **Elimination Half-Life & Accumulation:** Short biphasic i.v. `t1/2` of `0.2 h` and `1.5 h` in healthy adults (`PMID 2373136`) and `0.5 h` for unchanged drug in elderly males (`PMID 1859510`); oral mean residence time is `4.3 ± 0.6 h` (`PMID 3732377`). Multi-dose simulation (4x/day) predicted no accumulation of parent terguride (`PMID 1859510`).
- **BBB Penetration:** Centrally active ergoline (modulates pituitary/brain D2 signaling and prolactin release), though rat autoradiography (`PMID 3240764`) showed highest exposure in liver, cervical gland, and kidney, with lower levels in spinal cord and brain.

## 3. Target Engagement (`ROCK2`) vs. Unbound Exposure
- **Computational vs. Experimental Potency:** While consensus docking to human ROCK2 (`CHEMBL2973`) yielded `-9.961 kcal/mol` (`STABLE_BINDER`), ChEMBL records **0** experimental ROCK2 bioactivities for `CHEMBL73151`, and PubChem HTS kinase panels for `CID 443951` report inactivity across tested kinases.
- **Exposure Margin Analysis:** At clinically tolerated oral doses (`0.5–1.5 mg/day`), unbound `Cmax` (`~1.35–2.0 nM`) barely approaches terguride's primary nanomolar GPCR affinities (`alpha-2C 3.1 nM`, `D2 4.0 nM`, `5-HT2A 3.8 nM`, `D3 6.0 nM`), which establish the dose-limiting dopaminergic/hypotensive ceiling. Sustained systemic engagement of an unvalidated kinase off-target (`ROCK2`) is pharmacologically unachievable at `~1.4–2.0 nM` free plasma exposure and a `0.5–1.5 h` parent half-life.

## 4. ClinicalTrials.gov & Aging-Related Evidence
- **ClinicalTrials.gov:** **0 registered trials** (`terguride`, `transdihydrolisuride`, `Teluron`, `Mysalfon`).
- **Published / EU Clinical Studies:** A 12-week Phase II RCT in fibromyalgia syndrome (`PMID 20039417`) failed its primary endpoint overall; a Phase II proof-of-concept study in PAH (`TERPAH-001`, EudraCT 2009) evaluated 12-week anti-remodeling therapy; and an elderly volunteer PK study (`PMID 1859510`) characterized disposition in older men. No longevity or geroprotection trials exist.

## 5. Verdict: `PK_LOW_EXPOSURE`
Terguride is ruled **`PK_LOW_EXPOSURE`**: low oral bioavailability (`~20%`), rapid clearance (`t1/2 = 0.5–1.5 h`), and potent D2/alpha-2 GPCR dose-limiting pharmacology restrict human oral dosing (`0.5–1.5 mg/day`) to an unbound `Cmax` of only **`~1.35–2.0 nM`** (`~6.75 nM` total), which is insufficient for credible or sustained ROCK2 target engagement.