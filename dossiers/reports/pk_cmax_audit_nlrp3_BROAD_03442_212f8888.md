<!-- task_key=pk_cmax_audit:nlrp3_BROAD_03442 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Clinical Pharmacokinetics Audit: Piketoprofen (`BROAD_03442`) vs NLRP3

**Candidate:** Piketoprofen (`nlrp3_BROAD_03442`, CAS `60576-13-8`, PubChem CID `68801`, MW `344.4 g/mol`, XLogP `4.2`)  
**Target:** NACHT, LRR and PYD domains-containing protein 3 (`NLRP3`)  
**Computational Profile:** Consensus docking `-9.778 kcal/mol` (`STABLE_BINDER`)  
**Verdict:** `PK_LOW_EXPOSURE`

---

## 1. Regulatory Status, Dosing Regimen & Oral Bioavailability (`%F`)

- **Approved Formulations & Route:** Piketoprofen is an arylpropionic acid NSAID (4-picolineamide derivative of ketoprofen) authorized nationally in Spain (AEMPS, brand **Calmatel**) **exclusively for cutaneous/topical administration**. There is **no FDA-approved or EMA-centrally approved oral human formulation**.
  - **Calmatel Cream / Gel:** `18 mg/g` piketoprofen.
  - **Calmatel Cutaneous Spray:** `33.28 mg/mL` piketoprofen.
- **Typical Human Dosing Regimen:** Applied topically **3 to 4 times daily** to intact skin over the affected localized area in adults and adolescents >12 years; label restricts OTC/unsupervised duration to **≤ 7 consecutive days**.
- **Oral Bioavailability (`%F`):** **Not established / Not applicable (N/A)** in humans because piketoprofen has no commercial oral drug product and lacks human oral PK studies in PubMed or regulatory SmPCs. Pre-fetched PubMed literature confirms historical focus on dermal delivery (`PMID: 3487466`, 1986 rabbit percutaneous absorption study).

---

## 2. Human Plasma `Cmax`, Protein Binding, Half-Life & BBB Penetration

- **Total Plasma `Cmax` (Topical, AEMPS SmPC Section 5.2):** Systemic absorption after cutaneous dosing is minimal, with human plasma concentrations remaining **`< 0.01 µg/mL`** (`< 10 ng/mL`). Converting by MW (`344.4 g/mol`) yields a total plasma `Cmax` **`< 29.0 nM`**. By contrast, local subcutaneous tissue beneath the application site reaches **`> 1 µg/g`** (`> 2.9 µM`).
- **Protein Binding (`fu`) & Half-Life (`t1/2`):** Specific human systemic `fu` and `t1/2` values for piketoprofen are not reported in the AEMPS SmPC or PubMed PK literature due to its topical-only use. By structural class analogy to parent ketoprofen (`>99%` plasma protein binding, `fu < 0.01`, `t1/2 ≈ 1.5–4 h`) and given piketoprofen's high lipophilicity (`XLogP 4.2`), `fu` is inferred to be low (`~0.01–0.05`).
- **Estimated Unbound Plasma `Cmax`:** Applying an inferred `fu` of `0.01–0.05` to the `< 29.0 nM` total plasma ceiling gives an estimated unbound plasma `Cmax` of **`< 0.3–1.5 nM`** (and `< 29 nM` even under a hypothetical 100% unbound upper bound).
- **BBB Penetration:** No human CNS/CSF PK data exist for piketoprofen. Although its physicochemical properties (`MW 344.4`, `XLogP 4.2`) are moderately lipophilic, systemic plasma levels (`< 29 nM` total) are far too low to drive CNS target engagement, and classical arylpropionic NSAIDs such as ketoprofen exhibit poor physiological BBB penetration without specialized transporter-targeted prodrug design.

---

## 3. Target Potency Comparison & ClinicalTrials.gov Check

- **Unbound `Cmax` vs Predicted NLRP3 Potency:** A consensus docking score of `-9.778 kcal/mol` corresponds thermodynamically at 298 K ($\Delta G = RT \ln K_d$) to a theoretical lower-bound $K_d \approx 67\text{ nM}$ (with real biochemical $IC_{50}$ values for unoptimized docking hits typically in the sub-micromolar to low-micromolar range, `~0.07–5 µM`).
- **Exposure Margin:** Human topical unbound plasma `Cmax` (`< 0.3–1.5 nM`, or `< 29 nM` total) falls **~20-fold to >1,000-fold short** of plausible NLRP3 inhibitory concentrations, precluding systemic or CNS NLRP3 target engagement under the approved regimen.
- **ClinicalTrials.gov & Literature Check:** `0` trials found on ClinicalTrials.gov (`clinical_trials_count: 0`) for piketoprofen in aging, inflammaging, or any indication, and no published experimental link to the NLRP3 inflammasome.

---

## 4. Safety Liabilities & Repurposing Feasibility

- **Safety Considerations:** While topical use limits systemic NSAID toxicity, the AEMPS label highlights **photosensitivity / photocontact dermatitis** (requiring sun/UV avoidance during therapy and for 2 weeks post-treatment) and warns against large-area or occlusive use due to systemic NSAID risks (GI, renal, cardiovascular). Furthermore, oral repurposing carries metabolic uncertainty regarding in vivo amide hydrolysis to ketoprofen and lacks human oral toxicology/PK data.
- **Formulation Workaround:** Achieving systemic NLRP3-relevant exposures would require developing a **novel oral or systemic formulation** (with full preclinical/Phase 1 oral PK, metabolite profiling, and chronic NSAID safety bridging), or restricting exploration strictly to localized cutaneous/peri-articular inflammatory models where tissue levels exceed `> 1 µg/g` (`> 2.9 µM`).

---

## Conclusion

**Verdict: `PK_LOW_EXPOSURE`** — Piketoprofen is exclusively a topical NSAID (`%F` oral N/A) producing minimal systemic plasma levels (`< 29 nM` total; estimated `< 0.3–1.5 nM` unbound), which are far below plausible NLRP3 potency (`~67 nM` theoretical $K_d$ / sub-µM–µM expected $IC_{50}$).