# Tier 1 Primary Audit: DWP05195 (`CHEMBL5314400`) vs. Monoamine Oxidase B (`CHEMBL2039`)

## 1. Executive Summary & Verdict
- **Audit Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit Classification:** `INTERMITTENT_PULSE_ONLY` *(provisional; unsuitable as a `CHRONIC_DAILY_CANDIDATE` at analgesic doses due to on-target TRPV1 thermoregulatory disruption, impaired noxious heat perception, 36–49 h half-life accumulation, and missing chronic safety/Phase 2 outcome data)*
- **Compound Identity:** **DWP05195** (`CHEMBL5314400`, PubChem CID `56948407`, **CAS `904309-12-2`**, MW `419.2`, XLogP `4.3`, QED `0.4691`, 2 rotatable bonds). Competitive **TRPV1 antagonist** developed by Daewoong Pharmaceutical.
- **Commercial / OTC Status:** Investigational Phase 2 small molecule; **not approved** and **not available OTC**. Supplied strictly as a research chemical (e.g., `HY-167868`, `T201755`, `A33012`).

---

## 2. Target Novelty & Structural Rationale (MAO-B, `UniProt:P27338`)
- **Literature & ChEMBL Novelty:** Zero PubMed publications (`pubmed_novelty: []`) and zero ChEMBL bioactivity records (`chembl_total_nM_records: 0` for `CHEMBL5314400`) link DWP05195 to Monoamine Oxidase B (`CHEMBL2039`, `UniProt:P27338`) or aging/longevity pathways. Its scaffold is structurally distinct from known MAO-B inhibitors (`max_tanimoto = 0.2154`).
- **In Silico Docking:** Strong consensus score of **`-11.431 kcal/mol`** (`conf1: -12.166`, `conf2: -10.696 kcal/mol`) with `12` contacts (`4` polar) spanning the canonical MAO-B active-site cavity and flavin cofactor: `FAD600_A`, `CYS172_A`, `ILE198_A`, gatekeeper `ILE199_A`, `GLN206_A`, `LEU164_A`, `LEU171_A`, `ILE316_A`, `PHE343_A`, and `TRP119_A`.
- **Gap:** No experimental MAO-B `IC50`/`Ki` data exist, and molecular dynamics validation has not yet been performed (`md_verdict: null`).

---

## 3. Known Pharmacology & Off-Target Profile
- **Primary Mechanism:** Competitive antagonism of **TRPV1** (`PMID:28479852`, `PMID:41722000`), blocking capsaicin-, anandamide-, and proton-evoked pain signaling. No quantitative `IC50`/`Ki` records are deposited in ChEMBL for TRPV1 or off-targets (`Total activities: 0`).
- **Off-Target / Cellular Stress Liability:** `PMID:32604833` demonstrated that DWP05195 triggers NADPH oxidase (NOX)-dependent ROS generation, p38 activation, endoplasmic reticulum (ER) stress (`CHOP` induction), and caspase-3/-8/-9 apoptosis across five human ovarian cancer cell lines (suppressed by N-acetyl-L-cysteine and 4-PBA). Potential pro-oxidant/ER-stress toxicity in non-malignant tissues at micromolar exposures has not been ruled out.

---

## 4. Human Pharmacokinetics, Oral Bioavailability & Exposure Margin
- **Clinical PK (`PMID:28479852` / `PMC5411174`):** Evaluated in healthy male volunteers (`n = 120` completed) as single oral doses (`10–600 mg`) and 8-day once-daily multiple doses (`100–400 mg/day`).
  - **Oral Bioavailability (`%F`) & `fu`:** Absolute human `%F` and plasma protein binding (`fu`) are **not reported** in `PMID:28479852` or ChEMBL (`oral: False` flag in ChEMBL metadata reflects uncurated preclinical/clinical annotation rather than lack of oral absorption, as human oral dosing produced robust, dose-proportional plasma exposure).
  - **Absorption & Half-Life:** Rapid oral absorption (`Tmax` `1.0–3.5 h`) with a prolonged terminal elimination half-life (`t1/2` `31.1–62.8 h` single dose; `t1/2,ss` `36.4–49.1 h` at day 8, accumulation ratio `Rac` `1.2–1.5`).
  - **Human `Cmax` vs. Predicted Affinity:**
    - `10 mg` single dose: `Cmax = 142.1 ± 42.4 µg/L` (`~0.34 µM` total).
    - `100 mg/day` steady state: `Cmax,ss = 939.1 ± 423.9 µg/L` (`~2.24 µM` total).
    - `400 mg/day` steady state: `Cmax,ss = 2,348.2 ± 615.0 µg/L` (`~5.60 µM` total).
    - Given `XLogP = 4.3`, assuming high protein binding (`fu ~ 0.01–0.05`) gives estimated unbound `Cmax,u` of **`~22–280 nM`** at `100–400 mg/day`. While sufficient to engage a putative low-nanomolar target if docking translates to potency, **neither MAO-B `IC50`/`Ki` nor human `fu`/`%F` is verified**.

---

## 5. Clinical Safety & Longevity Regimen Assessment
- **Trial Status:** 3 completed trials (`NCT00969787` Phase 1 SAD, `NCT01094834` Phase 1 MAD, `NCT01557010` Phase 2 in post-herpetic neuralgia). `NCT01557010` has no posted results (`hasResults: false`), and no Phase 3 development has occurred (`PMID:41722000`).
- **On-Target TRPV1 Safety Risks (`PMID:28479852`):**
  - **Thermoregulation & Hyperthermia:** Dose-dependent adverse drug reactions occurred in `36/41` multiple-dose subjects (`305` ADRs vs. `16` in `5/8` placebo). At `200–400 mg/day`, `100%` experienced "feeling cold", `25–55.6%` "feeling hot", and `25–50%` hyperhidrosis. Hyperthermia/pyrexia (`38.0–38.3°C`) occurred in `5` subjects at `400–600 mg` single dose and `1` subject (`38.3°C`) at `400 mg/day` MAD.
  - **Impaired Noxious Heat Sensation:** Dose-dependent increases in heat pain threshold (`HPtr`) and tolerance (`HPtol`) caused significantly more subjects to reach the `50°C` safety cutoff (`P < 0.05`), creating an accidental thermal burn hazard.
  - **Organ / Cardiac Monitoring:** No serious adverse events, ECG abnormalities, or clinical chemistry/hematology/thyroid abnormalities were reported over 8 days (`PMID:28479852`), though dedicated **hERG**, **DILI**, **carcinogenicity**, and **chronic (>8-day) human safety** data are absent.
- **Required Next Steps:** (1) Biochemical human MAO-B (`UniProt:P27338`) and MAO-A `IC50`/`Ki` assay + TRPV1 selectivity ratio; (2) MD stability simulation (`100 ns`); (3) human plasma `fu` and `%F` measurement to establish whether sub-thermoregulatory doses (`≤10–50 mg`) could selectively engage MAO-B without TRPV1-mediated hyperthermia or burn risk.