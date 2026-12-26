<!-- task_key=red_team_audit:maob_BROAD_04601 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

### Red-Team Audit Summary: Veliflapon (`BROAD_04601`) vs. MAO-B

**Red-Team Verdict:** `DOWNGRADE_RISK` (challenges prior `UNCERTAIN_NEEDS_DATA` before committing additional GPU MD compute).

While veliflapon (`DG-031`, `BAY X 1005`, `CHEMBL88712`, CAS `128253-31-6`, PubChem CID `123723`) shows strong in-silico docking/MD stability (`-11.863 kcal/mol`, `STABLE_BINDER`, `0.839 Å`) and zero prior MAO-B literature, experimental ChEMBL ADMET and clinical trial records expose severe PK, free-fraction, CNS penetration, and development barriers that sharply undermine its repurposing viability for MAO-B.

---

### 1. PubMed & ChEMBL Novelty Check
- **MAO-B Novelty:** Confirmed novel. Zero PubMed articles link veliflapon (`DG-031` / `BAY X 1005`) to MAO-B or monoamine oxidase (`pubmed_novelty: []`, confirmed via targeted PubMed and web searches).
- **Known Pharmacology (`CHEMBL88712`):** Veliflapon is a selective **5-lipoxygenase-activating protein (FLAP)** inhibitor blocking leukotriene (`LTB4`/`LTC4`) synthesis, with `IC50 = 26 nM` (rat PMNL), `60 nM` (human neutrophil LTB4), and `220 nM` (human PMNL).
- **Unflagged Off-Target (`CHEMBL88712`):** ChEMBL records potent biochemical **HDAC6** inhibition (`IC50 = 655.8 nM`, `92.56–93.63%` inhibition in two enzymatic runs, `6.47%` in one run), alongside zero experimental MAO-B or hERG assay data.

---

### 2. Oral Bioavailability, Plasma Protein Binding & CNS PK Realism
- **Extreme Plasma Protein Binding (`99.85%`):** AstraZeneca equilibrium dialysis in whole human plasma (`CHEMBL88712`) measured **PPB = `99.85%`** (`fu = 0.0015`).
- **Severe Whole-Blood Potency Shift (53–193×):** Due to `99.85%` protein binding, human whole-blood `LTB4` `IC50` deteriorates from `60–220 nM` (isolated cells) to **`6,000–11,600 nM` (`6–11.6 µM`)** (`CHEMBL88712`). Any putative micromolar/sub-micromolar MAO-B activity would face a massive unbound exposure deficit in vivo.
- **Short Half-Life & Food-Sensitive Absorption:** Phase 1 human oral `T1/2` is **`4.0 hr`** across `50–750 mg` doses (`CHEMBL88712`; ~5–8 h in literature), with oral `Cmax`/AUC markedly altered by high-fat food intake.
- **Clinical Exposure Ceiling:** In the Phase 2 randomized crossover trial (`PMID 15886380`, n=191 MI patients, 4 weeks), even **`750 mg/day`** oral DG-031 achieved only a **26% reduction in LTB4**—demonstrating limited unbound target coverage even for its primary nanomolar FLAP target.
- **CNS / BBB Liability for MAO-B:** Although `XLogP = 5.4` (`ALogP = 5.17`, 1 Lipinski Ro5 violation, MW `361.44`, TPSA `59.42 Å²`), veliflapon contains a free **carboxylic acid** (`-COOH`, ionized carboxylate at physiological pH 7.4). Combined with `fu = 0.15%`, passive unbound brain penetration (`Kpuu`) to mitochondrial MAO-B is expected to be very low without an ester prodrug or specialized CNS delivery.

---

### 3. Clinical Status, On-Target Liabilities & Regimen Classification
- **Suspended Phase 3 Development (`NCT00353067`):** Contrary to the prior audit framing veliflapon as a ready Phase 3 asset, `NCT00353067` (deCODE genetics LTCAD Phase 3 trial) was **voluntarily suspended in 2006 due to formulation/stability issues** and never reached approval.
- **On-Target & Off-Target Safety:** Chronic high-dose (`500–750 mg/day`) dosing required to overcome `99.85%` PPB entails chronic systemic leukotriene depletion (FLAP blockade), potential **HDAC6** modulation (`655.8 nM`), hepatic Kupffer cell depletion/apoptosis observed preclinically with `BAY-X-1005` (`PMID 12958196`, `PMID 16033810`), acyl-glucuronidation liability typical of lipophilic aryl-propionic/cyclopentyl-acetic acids, and uncharacterized **hERG** risk (`XLogP 5.4` quinoline scaffold).
- **Regimen & Safety Classification:** **`INTERMITTENT_PULSE_ONLY`** (unsuitable as a `CHRONIC_DAILY_CANDIDATE` for CNS MAO-B repurposing without resolving formulation, `Kpuu`, and FLAP/HDAC6 selectivity; no acute Phase 2 black-box toxicity signal reported over 4 weeks in `PMID 15886380`).

---

### 4. Lab & OTC Access
- **CAS:** `128253-31-6` (`CID 123723`, `CHEMBL88712`).
- **Availability:** Available strictly as a **research tool compound** (e.g., MedChemExpress, MedKoo). **Not OTC, not FDA/EMA-approved, and no generic exists.**

---

### 5. Recommended Gate Before Further GPU MD Compute
Do **not** spend further GPU MD compute unless a two-step biochemical/PK gate passes:
1. Measure human recombinant **MAO-B `IC50`** (plus MAO-A counter-screen) and **hERG** `IC50`.
2. Verify **unbound brain `Kpuu`** and human whole-blood shift—unless MAO-B `IC50` is low-nanomolar (`<10 nM`) to compensate for `99.85%` PPB, systemic/CNS exposure is unachievable at tolerable oral doses.