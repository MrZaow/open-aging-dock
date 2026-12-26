<!-- task_key=pk_cmax_audit:rock2_CHEMBL5219660 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-flash) -->

# Clinical Pharmacokinetics Audit: `JT-001` (`CHEMBL5219660`) for ROCK2

## 1. Identity Disambiguation & ClinicalTrials.gov Collision
- **Audited Molecule:** `CHEMBL5219660` | PubChem CID `135240787` | CAS `2238819-65-1` | MW `402.5 g/mol` | XLogP `3`
- **Chemical Identity:** *1-(6,7-dihydro-5H-pyrazolo[5,1-b][1,3]oxazin-3-ylsulfonyl)-3-(1,2,3,5,6,7-hexahydro-s-indacen-4-yl)urea* (also designated `JT001` / `NLRP3-IN-19`), an orally active sulfonylurea **NLRP3 inflammasome inhibitor** originally developed by **Jecure Therapeutics** (acquired by Genentech) and characterized in Povero et al., *J Pharmacol Exp Ther* 2023 (PMID `37308266`; DOI `10.1124/jpet.123.001639`).
- **Critical Name-Collision Warning:** The `"Phase 3"` tag and all 5 pre-fetched ClinicalTrials.gov records (`NCT05355077` [Phase 1, WITHDRAWN], `NCT06093230` [Phase 1, COMPLETED], `NCT05279235` [Phase 3, TERMINATED], `NCT06093308` [Phase 1, COMPLETED], `NCT06165965` [Phase 1, COMPLETED]) belong to **VV116 (deuremidevir)**, an unrelated oral anti-SARS-CoV-2 nucleoside analog by Shanghai Junshi Biosciences / Vigonvita that also uses the code `JT001` / `JT-001`. Even automated MeSH indexing on PMID `37308266` erroneously appended `GS-621763` / adenosine analog tags due to this code collision.
- **Clinical Status of `CHEMBL5219660`:** No FDA/EMA label exists, and **no human clinical trials** were completed for `JT001` (`2238819-65-1`) itself. No aging/age-related trials exist for this compound (`NCT06093308` evaluated VV116 in elderly subjects, not the NLRP3 inhibitor).

## 2. Human Dosing, Bioavailability (`%F`), `Cmax`, and BBB Penetration
Because `CHEMBL5219660` (`JT001`, NLRP3 inhibitor) has not been tested in humans, **human oral dosing regimen, human `%F`, human total/unbound `Cmax`, plasma protein binding (`fu`), and human BBB penetration ($K_{p,uu}$) are absent/unverified**. Preclinical PK from PMID `37308266` (Povero et al., 2023, sodium salt) shows:
- **Oral Bioavailability (`%F`):** `62%–85%` in preclinical rodent species.
- **Peak Plasma Concentration (`Cmax`):** `26.9 µg/mL` (~`67 µM` total) in mice and `17.8 µg/mL` (~`44 µM` total) in rats at $T_{\max} \approx 0.5\text{ h}$.
- **Distribution & Half-Life:** Low steady-state volume of distribution ($V_{ss} = 0.1\text{–}0.2\text{ L/kg}$) and short preclinical elimination half-life ($t_{1/2} \approx 1.4\text{–}1.5\text{ h}$).
- **Unbound `Cmax` & BBB:** Human `fu`, unbound `Cmax`, and CNS $K_{p,uu}$ are not publicly reported in the retrieved PK literature. (Note: low $V_{ss}$ and acidic sulfonylurea character typically restrict passive brain penetration, though brain $K_{p,uu}$ is unmeasured.)

## 3. Target Exposure Comparison (`ROCK2` Consensus Docking vs. PK)
- **Predicted Potency:** `consensus_kcal = -10.389 kcal/mol` (`STABLE_BINDER` in MD) corresponds thermodynamically to $K_d \approx 24\text{ nM}$ at $298\text{ K}$ ($\Delta G \approx RT\ln K_d$, unvalidated biochemically against ROCK2; `JT001` is a selective NLRP3 inhibitor).
- **Exposure Gap:** While preclinical rodent total plasma `Cmax` (`44–67 µM`) is ~1,800–2,800× above a theoretical `24 nM` potency, **unbound human plasma `Cmax` cannot be established**, `t1/2` is short (`1.4–1.5 h` preclinically), and human target engagement/safety cannot be extrapolated from rodent data or from the colliding VV116 trials.

## 4. Safety Liabilities & Verdict Rationale
Optimization and clinical progression of this exact Jecure/Genentech `6,7-dihydro-5H-pyrazolo[5,1-b][1,3]oxazinesulfonylurea` scaffold encountered two severe safety blocks:
1. **Preclinical Renal Toxicity:** Early leads in the pyrazoloxazine sulfonylurea series caused **renal toxicity due to compound precipitation in cynomolgus monkey kidneys**, requiring solubility redesign (addition of basic amine substituents) to produce clinical backup **GDC-2394 (RO7440688)**.
2. **Clinical Grade 4 Hepatotoxicity (DILI):** In its first-in-human Phase 1 trial in healthy volunteers, **GDC-2394** was halted and discontinued after two participants in the DDI cohort developed **Grade 4 drug-induced liver injury (DILI)** meeting Hy's law criteria.

## Conclusion
**Verdict: `PK_SAFETY_BLOCK`** — `JT-001` (`CHEMBL5219660`) lacks human PK/dosing data (pre-fetched Phase 1–3 NCTs are a name collision with antiviral VV116), and the Jecure/Genentech pyrazoloxazine sulfonylurea scaffold is blocked by preclinical NHP renal precipitation toxicity and Phase 1 Grade 4 DILI in its optimized clinical successor GDC-2394.