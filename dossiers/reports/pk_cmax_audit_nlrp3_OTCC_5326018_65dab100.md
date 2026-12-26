<!-- task_key=pk_cmax_audit:nlrp3_OTCC_5326018 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Clinical Pharmacokinetics Audit: Caulerpin (`nlrp3_OTCC_5326018`)

## 1. Compound & Target Identity
- **Candidate:** Caulerpin (`mol_id`: `OTCC_5326018`, PubChem CID `5326018`, ChEMBL `CHEMBL377236`, CAS `26612-48-6`)
- **Structure / Physicochemistry:** Bis-indole alkaloid dimethyl ester (`MW 398.4 g/mol`, `XLogP 4.3`, `4` rotatable bonds)
- **Target:** NACHT, LRR and PYD domains-containing protein 3 (`NLRP3`); docking consensus score `-9.268 kcal/mol`; development phase `OTC/Nutra`

---

## 2. Human Dosing, Clinical Trials & Pharmacokinetic Parameters

| Parameter | Verified Finding | Source / Evidence |
| :--- | :--- | :--- |
| **FDA / EMA Label** | **None** (not an approved drug; no standardized purified OTC dose) | Regulatory / PubMed audit |
| **Human Oral Dose (Crude Extract)** | `1.68 g / 70 kg BW / day` for 4 weeks of crude *Caulerpa* ("sea grapes") antioxidant extract (`45.66 ± 0.55%` antioxidants, unquantified caulerpin) | ClinicalTrials.gov `NCT05037591` (`COMPLETED`, `EARLY_PHASE1`, Obesity/Aging/Diabetes) |
| **Oral Bioavailability (`%F`)** | **Not measured / Unknown** in humans or mammalian PK studies | `PMID: 40559641` (*Mar Drugs* 2025) notes PK studies remain needed |
| **Peak Plasma `Cmax` (Total & Unbound)** | **Not measured / Unknown** in humans | PubMed / EuropePMC search; `PMID: 40559641` |
| **Plasma Protein Binding (`fu`) & `t1/2`** | **Not measured / Unknown**; free caulerpin is noted to undergo rapid metabolism (`PMID: 40592545`) | `PMID: 40592545` (*Mol Pharm* 2025) |
| **BBB Penetration** | **No experimental human CSF/`Kp,uu` data**; *in silico* ADME/ProTox models predict BBB permeability (`p ~ 0.67–0.7`), consistent with `MW 398.4` and `XLogP 4.3` | `PMID: 40559641` |

### Key Formulation & PK Caveat
Caulerpin is a highly lipophilic diester (`XLogP 4.3`) with poor aqueous solubility and rapid free-form metabolism, which has motivated lipid-based cubosome nanoformulations (`PMID: 40592545`). Because `NCT05037591` administered a crude *Caulerpa* extract rather than purified caulerpin and did not measure plasma caulerpin concentrations, systemic human exposure from dietary or OTC *Caulerpa* products is expected to be trace/unquantified.

---

## 3. Target Potency (NLRP3 & Off-Targets) vs. Expected Exposure

- **NLRP3 Inflammasome Modulation (`PMID: 40142455`, `PMID: 42928971`):** In RAW 264.7 macrophages infected with *Mycobacterium* spp., caulerpin modulated NLRP3 expression and suppressed IL-1β and TNF-α at working concentrations of **10–40 µM (`10,000–40,000 nM`)**. No direct biochemical sub-micromolar NLRP3 `IC50` is established.
- **ChEMBL (`CHEMBL377236`) Verified Potencies:**
  - *M. tuberculosis* H37Rv growth inhibition: `IC50 = 240 nM`
  - Human IDO1 inhibition / binding: `Ki = 2,000 nM` (`2.0 µM`)
  - Human PTP1B inhibition: `IC50 = 3,770 nM` (`3.77 µM`)
  - NCI-60 human tumor cell line `GI50`: `6,081–50,003 nM` (`6.1–50 µM`)
  - Mitochondrial Complex I inhibition (T47D cells): `30–87%` at `30 µM`
- **Glucocorticoid Receptor Activity (`PMID: 40559641`):** Caulerpin also acts via GR-LBD binding (partially reversed by RU486) and prevented LPS endotoxic shock mortality in mice at `4 mg/kg`.

### Exposure-Potency Assessment
Achieving an **unbound** human plasma `Cmax` approaching the **10,000–40,000 nM (`10–40 µM`)** range required for macrophage NLRP3 modulation—or even `2,000–3,770 nM` for biochemical off-targets—is **not supported** by any human PK data and is implausible from unformulated oral/nutraceutical dosing given `XLogP 4.3`, poor solubility, rapid metabolism, and lack of purified human dosing.

---

## 4. Safety & Verdict

- **Safety Signals:** No acute oral toxicity was observed in mice up to `100 mg/kg` (`PMID: 40559641`), Vero E6 / HepG2 viability was preserved at working immunomodulatory doses (`PMID: 40142455`; ChEMBL HepG2 `IC50 = 24.6 µg/mL` ≈ `61.7 µM`), and crude sea grape extract (`1.68 g/70 kg BW/day`) was tolerated over 4 weeks (`NCT05037591`). Potential off-target liabilities (GR-LBD agonism, Complex I inhibition at `30 µM`) require high exposure not achieved nutraceutically.
- **Verdict:** **`PK_LOW_EXPOSURE`** — Purified caulerpin lacks FDA/EMA approval and human PK characterization (`%F`, `fu`, `t1/2`, total/unbound `Cmax` all unknown), relies on crude *Caulerpa* extract in the sole aging/metabolic trial (`NCT05037591`), and exhibits poor aqueous solubility and rapid metabolism against a high (`10–40 µM`) NLRP3 modulation threshold.