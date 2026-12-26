<!-- task_key=pk_cmax_audit:rock2_BROAD_00501 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Clinical Pharmacokinetics Audit: Axitinib (`rock2_BROAD_00501`)

## 1. Candidate & Physicochemical Profile
- **Compound:** Axitinib (`BROAD_00501`, Inlyta, Launched VEGFR1/2/3 TKI)
- **Target Evaluated:** Rho-associated protein kinase 2 (`ROCK2`)
- **Identifiers:** PubChem CID `6450551`; CAS `319460-85-0`, `1528729-60-3`
- **Physicochemical Properties (PubChem):** MW `386.5 g/mol`, XLogP `4.2`, Rotatable Bonds `5`
- **Docking Consensus:** `-10.14 kcal/mol` (corresponding to a theoretical thermodynamic $K_d \approx 36.4\text{ nM}$ at $298.15\text{ K}$, though empirical docking scores frequently overestimate cellular/biochemical potency)

## 2. Human Clinical Dosing & Pharmacokinetics (FDA / EMA Labels)
- **Typical Clinical Dosing Regimen:** **5 mg orally twice daily (BID)** (with or without food; titratable to 7–10 mg BID if tolerated or reduced to 2–3 mg BID for toxicity).
- **Oral Bioavailability (`%F`):** **58%** mean absolute oral bioavailability vs. intravenous dosing.
- **Total Peak Plasma Concentration ($C_{\max}$):** **27.8 ng/mL** (geometric mean, CV 79%) in advanced RCC patients at 5 mg BID (fed state), equivalent to **71.9 nM** ($0.072\ \mu\text{M}$) at MW $386.5\text{ g/mol}$.
- **Absorption & Elimination:** Median $T_{\max}$ **2.5–4.1 h**; plasma half-life $t_{1/2}$ **2.5–6.1 h** (~1.4-fold accumulation at steady state, primarily metabolized via CYP3A4/5).
- **Plasma Protein Binding ($f_u$):** **>99% bound** to human plasma proteins (preferentially serum albumin and moderately $\alpha_1$-acid glycoprotein). Dedicated FDA clinical pharmacology evaluations report geometric mean unbound fractions $f_u \approx \mathbf{0.0030\text{ to }0.0041}$ (0.30%–0.41% free).
- **Unbound Peak Plasma Concentration ($C_{\max,u}$):**
  - Using reported $f_u = 0.0030\text{–}0.0041$: **0.22–0.30 nM** ($0.00022\text{–}0.00030\ \mu\text{M}$).
  - Using the conservative label ceiling ($f_u < 0.01$ from $>99\%$ binding): **$< 0.72\text{ nM}$**.
- **BBB Penetration:** Preclinical rodent biodistribution studies confirm axitinib crosses the blood-brain barrier to reach measurable cerebellar/brain tissue levels and modulates VEGF-driven BBB permeability/edema. However, human CSF-to-plasma partition coefficients are not established on the FDA label, and given $f_u \approx 0.003\text{–}0.004$, free CNS exposure at clinical doses is expected to remain sub-nanomolar.

## 3. Target Exposure Comparison ($C_{\max,u}$ vs. Predicted Potency)
- **Potency vs. Exposure Gap:** Even assuming the docking score ($-10.14\text{ kcal/mol}$) translates directly to a $K_d \approx 36.4\text{ nM}$ without empirical affinity loss, clinical unbound $C_{\max,u}$ (**0.22–0.30 nM**) is **~120- to 165-fold below** the predicted ROCK2 $K_d$ (and still **>50-fold below** using the $<0.72\text{ nM}$ upper ceiling).
- **Mechanistic Contrast:** Axitinib achieves clinical oncology efficacy at sub-nanomolar unbound concentrations because its primary targets (VEGFR1/2/3) are inhibited in the sub-nanomolar range, leaving a wide exposure deficit for secondary off-target engagement of ROCK2 at tolerated systemic doses.

## 4. Safety Liabilities & Formulation Workarounds
- **Systemic Toxicity Ceiling (FDA Warnings & Precautions):** Dose escalation to overcome the >100-fold unbound exposure gap is precluded by severe VEGFR-TKI class toxicities, including **hypertension (and hypertensive crisis), arterial/venous thromboembolic events (including fatal), severe/fatal hemorrhage, cardiac failure, GI perforation/fistula, reversible posterior leukoencephalopathy syndrome (RPLS), thyroid dysfunction, impaired wound healing, proteinuria, hepatotoxicity, and embryo-fetal toxicity**.
- **ClinicalTrials.gov Landscape:**
  - *Oncology trials (pre-fetched):* `NCT05249569` (Phase 2 HCC, Terminated), `NCT05363072` (RCC observational, Completed), `NCT00094094` (Phase 2 NSCLC, Completed), `NCT02187302` (Phase 2 mRCC, Completed), `NCT03129724` (mRCC TKI sequence, Unknown).
  - *Age-related / aging trials:* Axitinib is actively studied in **neovascular age-related macular degeneration (nAMD)** (`NCT04989699` Phase 1, `NCT06223958` Phase 3 SOL-1, `NCT06495918` Phase 3, `NCT07516132` extension), notably using a **local intravitreal hydrogel implant (OTX-TKI / AXPAXLI)** specifically to achieve local tissue exposure while bypassing systemic PK limits and VEGFR-TKI toxicities.

## 5. Verdict: `PK_LOW_EXPOSURE`
While oral bioavailability is moderate (`%F` = 58%), extreme plasma protein binding ($f_u \approx 0.0030\text{–}0.0041$) restricts human unbound $C_{\max}$ to **0.22–0.30 nM** at the 5 mg BID starting dose—over **100-fold lower** than the theoretical ROCK2 $K_d$ ($\sim 36.4\text{ nM}$) from docking, with systemic dose escalation blocked by dose-limiting VEGFR-TKI toxicities. Local delivery workarounds (such as intravitreal hydrogel implants in nAMD) would be required for localized indications, making systemic oral repurposing for chronic ROCK2 inhibition unviable.