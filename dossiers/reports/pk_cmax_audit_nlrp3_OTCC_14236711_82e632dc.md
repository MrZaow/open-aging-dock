<!-- task_key=pk_cmax_audit:nlrp3_OTCC_14236711 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Tier 10 Clinical Pharmacokinetics Audit: Withanolide B (`nlrp3_OTCC_14236711`)

**Verdict:** `PK_LOW_EXPOSURE`  
**Candidate Identifiers:** Withanolide B | PubChem `CID 14236711` | `CAS 56973-41-2` | `CHEMBL4524627` | MW `454.61 g/mol` | `XLogP 4.7` (`ALogP 4.38`) | `TPSA 76.13 Å²` | `HBD 1`, `HBA 5`, `RotBonds 2` (0 Ro5 violations)  
**Target & Prior Tier Evidence:** `NLRP3` (NACHT, LRR and PYD domains-containing protein 3) | Consensus docking `-10.72 kcal/mol` | `STABLE_BINDER`

---

## 1. Regulatory Status, Dosing Regimen & Oral Bioavailability (`%F`)

* **Label Status:** Withanolide B is an unapproved OTC/nutraceutical steroidal lactone aglycone from *Withania somnifera* (Ashwagandha); **no FDA or EMA prescribing label exists**, and no clinical PK study has dosed purified Withanolide B in humans.
* **Typical Oral / Clinical Dosing:** Standardized *W. somnifera* root/leaf extracts are typically dosed orally at **125–600 mg/day** in OTC supplements and clinical trials (e.g., `240–480 mg` Shoden® in older adults in `PMID 42353009` / `PMC13299707`; single oral doses standardized to `185 mg` total withanolides in human crossover PK trials in `PMID 40792075` / `PMC12337022`). Withanolide B is a minor constituent relative to withaferin A, withanolide A, and withanoside IV.
* **Oral Bioavailability (`%F`):** **Not determined in humans** (and unquantified for isolated Withanolide B).
  * *In vitro* MDCK intestinal permeability assays demonstrate **high passive permeability** ($P_{\text{eff}} \approx 1.80 \times 10^{-5}\text{ cm/s}$; cited in `PMC12337022`).
  * However, *in vivo* systemic exposure of withanolide aglycones is constrained by low native extract abundance, extensive first-pass hepatic metabolism, and rapid clearance. For reference, the 2024 PK review (`PMID 39599622` / `PMC11597739`) notes even the heavily studied analog withaferin A displays highly variable rodent oral `%F` (`1.8%` in mice at `70 mg/kg` PO to `32.4%` in rats).

---

## 2. Human Plasma `Cmax`, Protein Binding (`fu`), `t1/2` & BBB Penetration

| PK Parameter | Verified Human Data (Withanolide B) | Comparator / Preclinical Context |
| :--- | :--- | :--- |
| **Total Plasma `Cmax`** | **Unquantified / `<LLOQ`** across human *W. somnifera* PK trials (`PMC11597739`, `PMC12337022`, `PMC12474700`). | Major analogs in humans range `0.1–49.5 ng/mL` (`PMC11597739`) and `2.56–49.05 ng/mL` (`PMC12337022`). Typical LC-MS/MS LLOQ (`0.5–3.0 ng/mL`) bounds undetectable Withanolide B at **`<1.1–6.6 nM` total**. In rats given `500 mg/kg` PO root extract (Modi et al., 2022, in `PMC11597739`), Withanolide B remained `<LLOQ` (`<3 ng/mL` / `<6.6 nM`). |
| **Plasma Protein Binding (`fu`)** | **Not experimentally determined.** | High lipophilicity (`XLogP 4.7`, `ALogP 4.38`) and human serum albumin binding reported for structural analogs (withanolide A/withanone) imply high protein binding (expected `fu` low, e.g., `~0.01–0.05` order). |
| **Unbound Plasma `Cmax,u`** | **Unmeasured (`N/A`)** | Bounded below **`~0.1–0.5 nM`** under OTC extract dosing if total plasma levels lie below `1.1–6.6 nM` and `fu ≤ 0.05`. |
| **Half-life (`t1/2`)** | **Not reported in humans** (`PMC11597739`). | Major withanolides in human extract trials show variable `t1/2` enhanced by high-glycoside matrices (`WS-35`, `PMC12337022`). |
| **BBB Penetration** | **No human CSF/brain data.** | Physicochemical properties (`MW 454.61`, `TPSA 76.13 Å²`, `HBD 1`, `XLogP 4.7`) and *in silico* ADMET favor passive BBB crossing; qualitatively detected in non-perfused rodent brain tissue after extract dosing, but unbound brain partition (`Kp,uu`) is unknown. |

---

## 3. Target Potency vs. Unbound Exposure & ClinicalTrials.gov Audit

* **NLRP3 Potency Gap:** Neither ChEMBL (`CHEMBL4524627`, which contains only 2 rat hippocampal `GABA-A receptor` modulation records) nor peer-reviewed literature provides an experimental wet-lab `IC50` or `Kd` for Withanolide B against the **NLRP3** inflammasome (experimental NLRP3 literature in *W. somnifera* primarily evaluates **withaferin A**, not Withanolide B). Consequently, `consensus_kcal = -10.72 kcal/mol` remains purely computational. Even assuming low-nanomolar cellular potency, an undetectable/sub-nanomolar unbound human plasma concentration (`<LLOQ`; est. `<0.1–0.5 nM`) from OTC *W. somnifera* cannot achieve reliable chronic or pulsed NLRP3 occupancy (`Cmax,u / IC50 << 1`) without purified compound formulation and human PK validation.
* **ClinicalTrials.gov Aging & PK Landscape:** No registered trials evaluate isolated Withanolide B. Relevant *W. somnifera* / Ashwagandha trials in aging, cognition, and inflammation show major PK evidence gaps:
  * `NCT07008300` (*Safety, Tolerability, and Pharmacokinetics of an Oral Withania Somnifera Product in Older Adults*, `EARLY_PHASE1`) — **`WITHDRAWN`**.
  * `NCT06171724` (*Ashwagandha Pharmacokinetics Study in Older Adults*, `EARLY_PHASE1`, Healthy / Aging) — **`TERMINATED`**.
  * `NCT03780621` (*Adaptogenic Extract on Brain Electrical Activity in Elderly Subjects With Cognitive Impairment*, `PHASE1`) — **`COMPLETED`** (EEG pharmacodynamics; no Withanolide B PK).
  * `NCT07803068` (`RECRUITING`, resistance training/cognition/inflammation in adults), `NCT01793935` (`COMPLETED`, immunomodulation/anti-inflammatory adjunct in schizophrenia), and `NCT07575516` (`COMPLETED`, neuroinflammation in schizophrenia).

---

## 4. Conclusion

Withanolide B exhibits drug-like physicochemical properties (`MW 454.61`, `TPSA 76.13 Å²`, high *in vitro* MDCK permeability) and favorable docking (`-10.72 kcal/mol`), but fails Tier 10 clinical PK auditability: **no pure-compound human dosing exists, human oral `%F` is unknown, human plasma `Cmax` is unquantified (`<LLOQ` in extract trials), `fu` is unmeasured (predicted low at `XLogP 4.7`), and both `EARLY_PHASE1` older-adult PK trials (`NCT07008300`, `NCT06171724`) were withdrawn/terminated**. Final verdict: **`PK_LOW_EXPOSURE`**.