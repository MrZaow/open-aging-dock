# OpenAgingLab Tier 1 Primary Audit — `nlrp3_BROAD_03747` (Ridinilazole / SMT19969)

**Verdict:** `REJECTED_CLINICAL_SAFETY` (Regimen Fit: **`REJECTED_CLINICAL_SAFETY`** — rejected as an oral/systemic aging therapeutic; chemical-probe / scaffold-redesign interest only)  
**Target:** Human NLRP3 (`CHEMBL1741208`; UniProt `Q96P20`, 1,036 aa)  
**Candidate:** Ridinilazole (`CHEMBL3753858`, `SMT19969`, `CAS: 308362-25-6`, FDA UNII `06DX01190R`, DrugBank `DB15308`, KEGG `D11958`, PubChem CID `16659285`, ChemSpider `17592423`, PDB-CCD `IK7`)  
**Chemical Identity:** 2,2′-di(pyridin-4-yl)-1*H*,1′*H*-5,5′-bibenzimidazole; `C24H16N6`; MW `388.43 Da`; InChIKey `UHQFBTAJFNVZIV-UHFFFAOYSA-N`. Task SMILES matches ChEMBL canonical tautomer exactly.

---

## 1. Executive Summary

Ridinilazole is a **genuinely novel computational hit** against the canonical CRID3/MCC950 allosteric NACHT pocket of NLRP3 (`10/10` exact crystal-contact match to PDB `7ALV`; consensus docking `-9.574 kcal/mol`, `Kd,pred = 179.4 nM` at 310.15 K; MD RMSD `1.142 Å`). However, **oral clinical repurposing for systemic aging-related NLRP3 inhibition fails catastrophically on PK, inverted off-target DNA selectivity, microbiome stewardship, and regulatory maturity**:

1. **Virtually Zero Systemic Bioavailability:** Engineered as a gut-lumen-restricted *Clostridioides difficile* antibiotic (`>99%` fecal excretion in rats). Human steady-state plasma levels at 200–500 mg BID are `0.105–0.305 ng/mL` (`0.27–0.79 nM`) in healthy fed volunteers (`PMID:25880933`) and median `0.14 ng/mL` (`0.36 nM`, max `1.31 ng/mL` = `3.37 nM`) in CDI patients with inflamed mucosa (`PMID:28461207`) — **228- to 49,764-fold below** predicted NLRP3 `Kd` across realistic unbound fractions (`fu = 0.01–1.0`).
2. **Inverted Selectivity vs. High-Affinity DNA Minor-Groove Binding:** X-ray crystallography (`PDB:7Z9P`, 2.2 Å) proves ridinilazole's primary antibacterial mechanism is **AT-rich dsDNA minor-groove binding** with **`Kd = 21.3–21.6 nM`** (`PMID:37093023`) — **8.3× tighter than its predicted NLRP3 affinity (`179.4 nM`)**. Any reformulation forcing systemic/intracellular exposure for NLRP3 engagement would sit nearly an order of magnitude above its DNA-binding `Kd` without published Ames, micronucleus, carcinogenicity, hERG, or >28-day systemic toxicology clearance.
3. **Chronic Antibiotic Liability & Stalled Asset:** Eliminates total clostridia below detection by Day 4 (`PMID:25880933`) and inhibits *Enterococcus faecium* at nM MICs (`PMID:41413129`). It is **unapproved, not OTC, and not generic** — discontinued/stalled after failing superiority in Phase 3 Ri-CoDIFy (`PMID:38305378`; `PMID:41919310`).

---

## 2. Target Novelty, ChEMBL Pharmacology & Structural/SAR Critique

- **Literature Novelty (Verified):** Systematic PubMed/EuropePMC queries returned **zero direct or indirect publications** linking ridinilazole/`SMT19969` to NLRP3, inflammasome assembly, caspase-1, IL-1β, or pyroptosis. One *in vitro* study showed a 74% drop in Caco-2 IL-8 release after exposure to supernatants from ridinilazole-treated *C. difficile* (`PMID:26895772`, `PMC4830417`), an indirect consequence of bacterial toxin A/B suppression (`−91%/−100%`), not direct host target inhibition.
- **ChEMBL Bioactivity Audit (`CHEMBL3753858`):** Only `10` total records, all from `CHEMBL3751811` (Mann et al., *Medchemcomm* 2015;6:1420-1426, `PMID:26949507`), with **zero mammalian targets** and **zero NLRP3 records** (`CHEMBL1741208`):
  - *C. difficile* CD 630 MIC90 = `0.06 µg/mL` (`0.15 µM`); R20291 MIC90 = `0.125 µg/mL` (`0.32 µM`)
  - *S. aureus* ATCC 29213 & EMRSA-16 MIC90 `>128 µg/mL`; *E. coli* NCTC 10418 MIC90 `>16 µg/mL`
  - DNA gyrase (*C. difficile*, *S. aureus*, *E. coli*) & TopoIV (*S. aureus*, *E. coli*): all `IC50 > 50,000 nM`
- **Confirmed Primary & Repurposed Off-Targets:**
  - **dsDNA minor groove (primary MoA):** `PDB:7Z9P` (2.2 Å X-ray co-crystal with Dickerson–Drew dodecamer `CGCGAATTCGCG`; ligand `IK7`); apparent amplicon `Kd < 100 nM`; tight-binding `Kd = 21.6 nM` (`CGCGAATTGCGC`) and `21.3 nM` (`CGCAAATTTGCG`) (Mason et al., *Antimicrob Agents Chemother* 2023;67:e0156322, `PMID:37093023`). Structurally linked to Hoechst 33258 / anticancer symmetric bis-benzimidazoles (Baron et al., *Bioorg Med Chem* 2022;58:116656, `PMID:35183028`).
  - **DNA viruses & VRE:** Vaccinia `IC50 = 21 nM` in primary HFFs (`HEK293T IC50 = 0.91 µM`; `>150-fold` mpox yield drop; late viral gene suppression; El-Jesr et al., *J Gen Virol* 2026;107, `PMID:42970349`); HCMV sub-µM inhibition (Pinto et al., *J Gen Virol* 2025;106, `PMID:41417496`); *E. faecium* MIC `<0.007–0.25 µg/mL` (Abdelmegeed et al., *Sci Rep* 2025;16:264, `PMID:41413129`).
- **Binding-Site & SAR Critique:** Every single docked residue (`ALA227_A, ALA228_A, ARG578_A, GLN624_A, ILE411_A, LEU628_A, PHE575_A, PRO352_A, THR439_A, THR524_A`) lies within `5.0 Å` of sulfonylurea NLRP3 inhibitor `RM5` in `PDB:7ALV` (2.835 Å X-ray, Dekker et al., *J Mol Biol* 2021;433:167309, `PMID:34687713`; distances: `ALA227 3.36 Å`, `ALA228 2.98 Å`, `ARG578 2.93 Å`, `GLN624 4.02 Å`, `ILE411 3.48 Å`, `LEU628 3.60 Å`, `PHE575 3.35 Å`, `PRO352 3.44 Å`, `THR439 3.09 Å`, `THR524 3.87 Å`), adjacent to the `CRID3`/`8GI` pocket (`PDB:7PZC`, 3.9 Å cryo-EM, Hochheiser et al., *Nature* 2022;604:184-189, `PMID:35114687`). `ALA227`/`ALA228` sit inside the Walker A ATP-binding motif (`226–234`, UniProt `Q96P20`).
  - **SAR Red Flag:** Known potent NLRP3 ligands (`333` ChEMBL compounds with `pChEMBL ≥ 7.0`; e.g., `NT-0796`/`CHEMBL5409389`, `IC50 = 0.32 nM`; top `CHEMBL5419955`, `IC50 = 0.07 nM`) rely on an **anionic sulfonylurea** or acidic warhead forming a critical electrostatic anchor to `ARG578` and Walker A backbone NHs. Ridinilazole (`max_tanimoto = 0.1475`) is a **planar, lipophilic, neutral/weakly basic scaffold** (`ALogP = 5.23`, 1 Lipinski Ro5 violation, `6` aromatic rings, `3` rotatable bonds, `TPSA = 83.14 Å²`, `HBD = 2`, `HBA = 4`, `QED = 0.43`) making only **`2` polar contacts** out of `13` total — creating substantial risk of hydrophobic/π-stacking docking bias without wet-lab SPR/ATPase confirmation.

---

## 3. Quantitative Human PK, Delivery & Free-Concentration Math

*Predicted NLRP3 affinity* ($\Delta G = -9.574\ \text{kcal/mol}$, conf1 `-9.776`, conf2 `-9.372`):  
$$K_{d,\text{pred}} = e^{\Delta G / (RT)} = \mathbf{179.4\ nM}\ (310.15\ \text{K})\quad [\mathbf{96.0\ nM}\text{ at }298.15\ \text{K}]$$

| PK / Exposure Metric | Verified Value (Source) | Molar Equivalent (`MW 388.43`) | Notes / Unbound Sensitivity |
| :--- | :--- | :--- | :--- |
| Oral bioavailability (`%F`) | **Negligible / unquantifiable** (not reported) | — | Rat 50 mg/kg `14C`-RDZ QWBA: `>99%` fecal excretion, no systemic radioactivity (`PMC6252838`) |
| Plasma LLOQ | `0.1 ng/mL` (human); `1.0 ng/mL` (animal) | `0.26 nM` (human) | Prevents robust `t1/2`, `AUC`, `Vd` calculation |
| Phase 1 fasted SD (≤2,000 mg) | Generally BLQ (`<0.1 ng/mL`) (`PMID:25880933`) | `<0.26 nM` | n=56 healthy males; `ISRCTN10858225` |
| Phase 1 fed SD | `0.102–0.296 ng/mL` (`PMID:25880933`) | `0.26–0.76 nM` | Modest food effect, still sub-nM |
| Phase 1 fed D10 (200–500 mg BID) | `0.105–0.305 ng/mL` (`PMID:25880933`) | `0.27–0.79 nM` | Upper bound `Cmax,tot = 0.79 nM` |
| Phase 2 CDI D1 / D5 / D10 median (range) | D1 `0.00` (`0–0.59`); D5 `0.09` (`0–1.31`); D10 `0.14` (`0–1.06`) ng/mL (`PMID:28461207`) | D10 med `0.36 nM` (D5 max `3.37 nM`) | 200 mg BID × 10 d, inflamed gut, 3–5 h post-dose |
| Human stool (200 mg BID) | P1 D5/D10: `1,466 ± 547` / `1,364 ± 446 µg/g` (`PMID:25880933`); P2: `1,298` / `1,373 µg/g` (`PMID:28461207`) | **`3.34–3.77 mM`** | `~19,600×` above `Kd,pred` (`0.179 µM`) lumenally; no notable fecal metabolites |
| Human `fu`, `t1/2`, CYP/UGT/SULT, P-gp, BBB | **Not publicly disclosed** | — | High lipophilicity (`ALogP 5.23`) implies likely `fu ≈ 0.01–0.05` & low passive BBB |

**Free-Concentration Ratio (`Cmax,u / Kd,pred` at 310.15 K, `Kd,pred = 179.4 nM`):**
- **Healthy Fed D10 Max (`0.305 ng/mL` = `0.79 nM` total):** `fu=1.0` → `0.79 nM` (`Cmax,u/Kd = 0.0044`, **228× below `Kd`**) | `fu=0.10` → `0.079 nM` (**2,284× below**) | `fu=0.01` → `0.0079 nM` (**22,843× below**).
- **CDI Inflamed-Gut D10 Median (`0.14 ng/mL` = `0.36 nM` total):** `fu=1.0` → `0.36 nM` (**498× below**) | `fu=0.10` → `0.036 nM` (**4,976× below**) | `fu=0.01` → `0.0036 nM` (**49,764× below**).
- **CDI Single Highest Outlier (`1.31 ng/mL` = `3.37 nM` total):** `fu=1.0` → `3.37 nM` (**53× below**) | `fu=0.10` → `0.34 nM` (**532× below**) | `fu=0.01` → `0.034 nM` (**5,318× below**).

**Delivery Implication:** Standard oral, phytosome, or sublingual delivery will **not** plausibly sustain free systemic exposure near `180 nM` (nor cross the BBB for neuroinflammation) without a polar, soluble structural derivative or parenteral formulation — which would then directly trigger the DNA minor-groove-binding safety liability below. Only **luminal/colonic-epithelial** NLRP3 engagement is concentration-reachable (`3.3–3.8 mM` stool), though intracellular epithelial permeability at precipitate-forming lipophilicity (`ALogP 5.23`) is unmeasured.

---

## 4. Clinical Safety, Toxicology & Regimen Fit Matrix

| Dimension | Finding / Quantitative Data | Status / Risk Level |
| :--- | :--- | :--- |
| Short-course human safety (`NCT03595553`/`NCT03595566`, Ri-CoDIFy, 10 d) | `n=374` RDZ vs `n=377` VAN (CT.gov pooled safety pop = `751`, matching `PMID:38305378`): TEAEs `47.1%` vs `47.2%`; SAEs `32/374 (8.6%)` vs `30/377 (8.0%)`; deaths `26/374 (7.0%)` vs `24/377 (6.4%)`; top non-serious AEs: diarrhea `21 vs 14`, nausea `11 vs 3`, abdominal pain `7 vs 7`, hypokalemia `7 vs 3`, pyrexia `7 vs 3`, hypertension `6 vs 2` | **Favorable only at GI-restricted, 10-day exposure** |
| Phase 1 / 2 tolerability | P1 (`PMID:25880933`): 88% of AEs GI/mild; ECGs, vitals, labs unremarkable. P2 (`PMID:28461207`): AEs `82%` (41/50) vs `80%` (40/50) VAN; zero drug-related discontinuations | **Well tolerated (≤10 d, BLQ plasma)** |
| Repeat-dose GLP tox | 28-day oral rat & dog at `1,000 mg/kg/day`: no adverse clinical, pathology, or histopathology findings (`PMC6252838`) | **Non-absorbed** — does **not** clear systemic exposure |
| Mammalian cytotoxicity / hemolysis | Vero 24 h MTS: no cytotoxicity up to `128 µg/mL` (`329.5 µM`, TI `>256`); no RBC hemolysis (`PMID:41413129`). HFF 48 h MTT: minimal up to `10 µM` (`PMID:42970349`) | Low acute cytotoxicity (solubility limits high-dose interpretation) |
| **Genotoxicity / DNA minor-groove binding** | **AT-rich dsDNA `Kd = 21.3–21.6 nM` (`PDB:7Z9P`, `PMID:37093023`)**; Hoechst-like bis-benzimidazole class (`PMID:35183028`). **No published Ames, micronucleus, comet, or carcinogenicity studies** | **HIGH mechanistic concern** if made systemically bioavailable (`0.12×` selectivity vs `Kd,pred`) |
| **hERG / QTc, DILI, Repro, CYP/DDI, Black-Box** | No FDA label / black-box (`ChEMBL: 0`); no published hERG `IC50`, CYP inhibition, chronic DILI, or reproductive tox dataset | **Data gap** (unacceptable to dose chronically) |
| **Microbiome / AMR stewardship** | Eradicates total clostridia `<LOD` by Day 4 (`PMID:25880933`); kills *E. faecium* (`<0.007–0.25 µg/mL`, `PMID:41413129`); preserves *Bacteroidales*/secondary bile acids vs VAN (`PMID:38305378`) | **Disqualifying for chronic daily use** |
| **Regimen Fit Classification** | **`REJECTED_CLINICAL_SAFETY`** (not `CHRONIC_DAILY_CANDIDATE`, not `INTERMITTENT_PULSE_ONLY`) | Both oral chronic and pulse regimens fail PK + systemic DNA/antibiotic safety |

---

## 5. Regulatory Status, Commercial Access & Falsifiable Next Steps

- **Clinical & Regulatory Status:** **Investigational Phase 3, NOT approved (no FDA/EMA label, ATC `None`), NOT OTC, NOT generic.** In Ri-CoDIFy (`NCT03595553`, `PMID:38305378`), 10-day ridinilazole 200 mg BID **failed superiority** on primary sustained clinical response (`73.0%` vs `70.7%`, Δ `+2.2%`, `95% CI −4.2% to 8.6%`, `P = 0.4672`), despite reducing rCDI by `53%` (`8.1%` vs `17.3%`, nominal `P = 0.0002`). Adolescent Phase 3 `NCT04802837` was **terminated** (`n=2`, corporate partnering decision). Classified as a **discontinued/failed public-private antibiotic program** (~`$85M` public/philanthropic funding; Schmidt et al., *J Pharm Policy Pract* 2026;19:2643309, `PMID:41919310`).
- **Lab & Vendor Access:** Research-chemical supply only (`CAS: 308362-25-6`): cited in peer-reviewed studies from **Cambridge Bioscience** (`PMC13727146`), **A2B Chem LLC** (`PMC12770569`), and **MedChemExpress** Antibacterial Library `HY-L049` (`PMC12770569`).
- **Falsifiable Validation Gate (Only if pursued as a *de novo* chemical-probe/scaffold project, NOT clinical repurposing):** (1) Direct biochemical NLRP3 ATPase / SPR binding assay & THP-1/BMDM nigericin-induced IL-1β `IC50` (with counter-screen against dsDNA fluorescence titration to verify separation from `21 nM` minor-groove binding); (2) If active `<1 µM`, run Ames/micronucleus, hERG, `fu`, and aqueous solubility; (3) Break the planar symmetric bis-benzimidazole DNA-binding pharmacophore (e.g., introduce non-planar `sp3` linkers or acidic H-bond acceptors targeting `ARG578`) to eliminate DNA binding and antimicrobial activity while restoring oral `%F`.

## 6. Verified References

- `PMID:25880933` (`PMC4349307`) — Vickers et al., *BMC Infect Dis* 2015;15:91 (`DOI:10.1186/s12879-015-0759-5`)
- `PMID:26949507` (`CHEMBL3751811`) — Mann et al., *Medchemcomm* 2015;6:1420-1426 (`DOI:10.1039/c5md00238a`)
- `PMID:26895772` (`PMC4830417`) — Basseres et al., *J Antimicrob Chemother* 2016 (`DOI:10.1093/jac/dkv498`)
- `PMID:28461207` (`PMC5483507`) — Vickers et al., *Lancet Infect Dis* 2017;17:735-744 (`NCT02092935`)
- `PMC6252838` — Duperchy et al., *Open Forum Infect Dis* 2018;5(Suppl 1):S417 (`DOI:10.1093/ofid/ofy210.1192`)
- `PMID:34687713` (`PDB:7ALV`) — Dekker et al., *J Mol Biol* 2021;433:167309 (`DOI:10.1016/j.jmb.2021.167309`)
- `PMID:35114687` (`PDB:7PZC`) — Hochheiser et al., *Nature* 2022;604:184-189 (`DOI:10.1038/s41586-022-04467-w`)
- `PMID:35183028` — Baron et al., *Bioorg Med Chem* 2022;58:116656 (`DOI:10.1016/j.bmc.2022.116656`)
- `PMID:37093023` (`PMC10246881`, `PDB:7Z9P`) — Mason et al., *Antimicrob Agents Chemother* 2023;67:e0156322
- `PMID:38305378` (`PMC11175683`) — Okhuysen et al., *Clin Infect Dis* 2024;78:1462-1472 (`NCT03595553`/`NCT03595566`)
- `PMID:41413129` (`PMC12770569`) — Abdelmegeed et al., *Sci Rep* 2025;16:264 (`DOI:10.1038/s41598-025-29583-1`)
- `PMID:41417496` — Pinto et al., *J Gen Virol* 2025;106 (`DOI:10.1099/jgv.0.002205`)
- `PMID:41919310` (`PMC13034705`) — Schmidt et al., *J Pharm Policy Pract* 2026;19:2643309 (`DOI:10.1080/20523211.2026.2643309`)
- `PMID:42970349` (`PMC13727146`) — El-Jesr et al., *J Gen Virol* 2026;107 (`DOI:10.1099/jgv.0.002363`)