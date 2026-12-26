<!-- task_key=pk_cmax_audit:15pgdh_AI_DES_da3af841 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Tier 10 Clinical Pharmacokinetics Audit (`pk_cmax_audit`)
**Candidate:** `15pgdh_AI_DES_da3af841` (`AI_DES_da3af841` / `DESNAPHTYL-AMIDE-ACID`)  
**Target:** `15pgdh` — 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)  
**SMILES:** `O=C(NC1CCN(c2cccc(C(F)(F)F)c2)C1)c1ccc(C(=O)O)cc1`  
**Development Phase:** `AI Design` (Consensus Docking: `-9.756 kcal/mol`; MD Verdict: `null`)  
**Audit Verdict:** **`PK_LOW_EXPOSURE`**

---

## 1. Compound Identity & Public Database Verification
`AI_DES_da3af841` (`4-((1-(3-(trifluoromethyl)phenyl)pyrrolidin-3-yl)carbamoyl)benzoic acid`; formula $\text{C}_{19}\text{H}_{17}\text{F}_3\text{N}_2\text{O}_3$, estimated MW $378.35\text{ g/mol}$) is an uncharacterized *de novo* AI-designed small molecule:
- **PubChem:** Pre-fetched query returned `HTTP 404 (PUGREST.NotFound)`; direct exact-SMILES lookup returned `CID: [0]` (absent from PubChem).
- **ChEMBL:** Similarity search ($\ge 70\%$ Tanimoto threshold) returned `0` molecules (`total_count: 0`).
- **PubMed:** Pre-fetched novelty query returned `[]` (`0` publications for this compound).
- **ClinicalTrials.gov:** Pre-fetched candidate query returned `0` trials.
- **Regulatory Labels:** No FDA or EMA product labels exist.

---

## 2. Human PK Parameters & Structural ADME Assessment

| PK Parameter | Observed Human Value | Evidence Basis & Structural Risk |
| :--- | :--- | :--- |
| **Oral Dosing Regimen** | **None / Unestablished** | Never dosed in humans or animals (`AI Design` phase). |
| **Oral Bioavailability (`%F`)** | **Unknown (Not Measured)** | No *in vivo* PK studies. Contains a para-benzoic acid (`-COOH`) and secondary amide (`TPSA ≈ 69.6 Å²`), which can limit passive transcellular gut permeation depending on $\text{p}K_a$/solubility balance. |
| **Plasma Protein Binding (`fu`)** | **Unknown (Not Measured)** | Combining a negatively charged carboxylate at pH 7.4 with a lipophilic `3-(trifluoromethyl)phenyl` substituent typically drives avid serum albumin binding (low $f_u$, reducing free drug fraction). |
| **Peak Plasma `Cmax` (Total & Unbound)** | **0 nM / Unverified** | Zero clinical or preclinical PK exposure data. |
| **Terminal Half-Life (`t1/2`)** | **Unknown (Not Measured)** | Potential metabolic liabilities include acyl glucuronidation of the benzoic acid and CYP-mediated oxidation of the pyrrolidine ring. |
| **BBB Penetration (`Kp,uu`)** | **Unknown (Likely Low)** | Carboxylic acid chemotypes ionized at physiological pH generally exhibit restricted passive BBB permeability and potential efflux/OAT-mediated brain clearance unless actively transported. |

---

## 3. Potency vs. Unbound Exposure & ClinicalTrials.gov Context
- **Exposure vs. Target Potency:** The only potency metric available is an *in silico* consensus docking score (`-9.756 kcal/mol`). Neither biochemical 15-PGDH $\text{IC}_{50}/K_i$ nor cellular $\text{EC}_{50}$ has been experimentally measured. Consequently, the clinical therapeutic index ($C_{\max,u} / \text{IC}_{50}$) is **unverified and effectively zero** due to the absence of human PK data.
- **Target-Class Clinical Precedent (15-PGDH / `HPGD`):** While `AI_DES_da3af841` itself has `0` clinical trials, ClinicalTrials.gov contains active/completed clinical development for the 15-PGDH target class, notably Epirium Bio's oral small-molecule 15-PGDH inhibitor **MF-300**:
  - `NCT07613684` (*Completed*): Single and Multiple Ascending Dosing Administration of MF-300 in Healthy Participants (reported qualitatively to support once-daily oral dosing and urinary $\text{PGE}_2$/$\text{PGE-MUM}$ target engagement, though quantitative human $C_{\max}$, `%F`, and $f_u$ are not disclosed in an FDA/EMA label).
  - `NCT07921420` (*Not yet recruiting*): MF-300 for Treatment of Age-Related Sarcopenia.
  - Biomarker/expression trials (`NCT01465113`, completed; `NCT01403103`, withdrawn) evaluating 15-PGDH expression modulation with vitamin D.
- **Preclinical Literature Context:** Recent medicinal chemistry efforts (e.g., HW201877, `PMID:40568827`, *J Med Chem* 2025; osteoarthritis/tissue regeneration review, `PMID:42881169`, *Bone Res* 2026) highlight that achieving sustained systemic/tissue exposure for 15-PGDH inhibition requires dedicated oral PK optimization—data that remain entirely absent for `AI_DES_da3af841`.

---

## 4. Conclusion & Recommendation
**Verdict: `PK_LOW_EXPOSURE`**  
`AI_DES_da3af841` (`DESNAPHTYL-AMIDE-ACID`) has **zero verified human or preclinical PK exposure** (`%F`, $f_u$, total/unbound $C_{\max}$, $t_{1/2}$, and BBB $K_{p,uu}$ are all unmeasured), zero experimental 15-PGDH $\text{IC}_{50}$ confirmation, and structural features (ionized benzoic acid + lipophilic $\text{CF}_3$-aryl pyrrolidine) that carry elevated risk for high plasma protein binding (depressing unbound $C_{\max}$) and poor BBB penetration.  

**Required Pre-Clinical Gating Steps:**
1. Synthesize and confirm biochemical 15-PGDH $\text{IC}_{50}$ and cellular $\text{PGE}_2$ accumulation $\text{EC}_{50}$.
2. Profile Tier-1 ADME: kinetic solubility (pH 7.4), Caco-2/MDCK permeability (+ efflux ratio), human/mouse plasma protein binding ($f_u$), and hepatocyte $CL_{int}$ (checking acyl glucuronidation).
3. Run rodent oral/IV PK to quantify `%F`, unbound $C_{\max,u}$, and tissue/brain $K_{p,uu}$ before any aging efficacy claims.