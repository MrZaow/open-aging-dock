# Tier 1 Primary Audit: Olaparib (`BROAD_03147`) vs. NLRP3 (`CHEMBL1741208`)

**Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen & Safety Classification:** **`REJECTED_CLINICAL_SAFETY`** (unsuitable for `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` aging/longevity repurposing)

---

## 1. Compound & Target Identification
* **Candidate:** Olaparib (AZD2281, KU-0059436) — `CHEMBL521686`, PubChem `CID 23725625`, CAS `763113-22-0` (related PubChem CAS entries: `937799-91-2`, `1021843-02-6`), MW `434.5 g/mol`, XLogP `1.9`, QED `0.6831`.
* **Target Audited:** NACHT, LRR and PYD domains-containing protein 3 (NLRP3) — `CHEMBL1741208`, `UniProt:Q96P20` (`NLRP3_HUMAN`).
* **In Silico Docking & MD Summary:** Consensus score `-9.745 kcal/mol` (`conf1: -9.421 kcal/mol`, `conf2: -10.069 kcal/mol`), `11` contacts (`2` polar: `ALA227_A, ARG578_A, ASP662_A, GLU629_A, ILE411_A, LEU628_A, MET408_A, MET661_A, PHE575_A, SER626_A`), max Tanimoto `0.1829` to known actives, MD `STABLE_BINDER` (mean RMSD `1.516 Å`, interaction energy `-44.21 kcal/mol`).

---

## 2. PubMed Novelty & Mechanism (Direct vs. Indirect)
* **Not Novel for NLRP3 Modulation:** Multiple PubMed records already establish that olaparib suppresses NLRP3 inflammasome activation across inflammatory and injury models:
  * `PMID:38335214` (2024, *PLoS One*): Olaparib attenuates NLRP3 inflammasome and NF-κB activities in THP-1 monocytes.
  * `PMID:41536206` (2026, *J Biochem Mol Toxicol*): Targets the PARP-1–NLRP3 inflammasome pathway in colitis-associated colorectal neoplasia.
  * `PMID:42852662` (2026, *Kaohsiung J Med Sci*): Blocks oxidative stress-dependent NLRP3 inflammasome activation in pediatric acute lung injury via AMPK-driven autophagic flux.
  * Related pathway context: `PMID:42256403` and `PMID:40312994` (PARP/PARP-1–NLRP3 inflammasome axis).
* **Indirect Pharmacology Confounder:** Olaparib (`CHEMBL521686`) is a potent catalytic inhibitor of **PARP1** (`IC50 ~1.8–5 nM`) and **PARP2** (`IC50 ~1 nM`). Literature indicates olaparib suppresses NLRP3 inflammasome assembly and IL-1β release **indirectly** via upstream PARP-1 inhibition (blocking PARylation, NF-κB signaling, and oxidative stress) rather than confirmed direct binding to `UniProt:Q96P20`. Any apparent NLRP3 modulation cannot be decoupled from potent nanomolar PARP1/2 DNA-repair blockade.

---

## 3. Oral Bioavailability, Human PK & Dose Realism
* **Oral Absorption & Metabolism:** Per FDA prescribing information (Lynparza), exact human absolute oral bioavailability (`%F`) has not been definitively established (literature estimates ~`25%–50%` systemic availability after first-pass metabolism). Primarily metabolized by hepatic/intestinal **CYP3A4/5**. Tablet and capsule formulations are not mg-for-mg bioequivalent; high-fat meals delay `t_max` by ~2.5 h with minimal AUC change (+8%).
* **Clinical PK vs. Predicted Affinity:** At the standard oncology tablet regimen (`300 mg` orally twice daily):
  * `t_max`: ~`1.5 h` (1–3 h); `t1/2`: `14.9 ± 8.2 h`; `Vd`: `158 ± 136 L`; `CL/F`: `7.4 ± 3.9 L/h`.
  * Single-dose `300 mg` `Cmax`: `5.8 µg/mL` (`13.35 µM` total).
  * Steady-state `300 mg BID` `Cmax`: `7.7 µg/mL` (`17.72 µM` total).
  * Plasma protein binding: `~82%` (`fu ≈ 0.18`), yielding an unbound steady-state `Cmax,u ≈ 3.19 µM` (`3,190 nM`; single-dose `~2.40 µM`).
* **PK Gap Analysis:** While `3.19 µM` unbound plasma exposure exceeds PARP1/2 `IC50` (`1–5 nM`) by >600-fold and would cover sub-micromolar direct NLRP3 binding (`-9.745 kcal/mol`), achieving this exposure requires full cytotoxic oncology dosing (`300 mg BID`) and unavoidable systemic PARP1/2 inhibition.

---

## 4. Clinical Safety & Regimen Fit (`REJECTED_CLINICAL_SAFETY`)
Olaparib is strictly contraindicated for non-oncology chronic or intermittent anti-aging/inflammaging repurposing due to FDA-labeled life-threatening toxicities inherent to DNA-repair inhibition:
1. **Secondary Hematologic Malignancies (MDS/AML):** Myelodysplastic syndrome and acute myeloid leukemia occur in `<1.5%` of monotherapy patients, with the **majority of cases resulting in fatal outcomes**; requires permanent discontinuation if confirmed.
2. **Pneumonitis:** Reported in `<1%` of clinical trial patients, including **fatal cases**; requires immediate interruption and permanent discontinuation if confirmed.
3. **Myelosuppression:** Frequent severe anemia, neutropenia, and thrombocytopenia requiring baseline and **monthly CBC monitoring**.
4. **Genotoxicity & Embryo-Fetal Toxicity:** Clastogenic impairment of DNA damage response; contraindicated in pregnancy/lactation.
5. **Active Clinical Context:** Approved oncology agent evaluated primarily in cancer trials (e.g., `NCT03951415`, `NCT04236414`, `NCT05174832`).

---

## 5. Commercial & OTC Access
* **CAS:** `763113-22-0` (verified).
* **Availability:** Strictly **prescription-only** specialty oncology drug (`Lynparza`, AstraZeneca). **Not available OTC**. US brand cash price is ~`$9,000–$9,600` per 60-tablet supply; international generic formulations are Rx-restricted and cost ~`$250–$700` per 60 tablets.