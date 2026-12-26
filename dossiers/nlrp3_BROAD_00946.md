# Primary Translational Audit — CC-930 (Tanzisertib) vs. NLRP3 (`CHEMBL1741208`)

**Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Classification:** `REJECTED_CLINICAL_SAFETY` (unsuitable for chronic daily geroprotective NLRP3 dosing; late-onset dose-dependent transaminitis/DILI in Phase 2)

---

## 1. Chemical Identity, Stereochemistry & Access

| Attribute | Verified Value | Source |
| :--- | :--- | :--- |
| Name / Synonyms | CC-930, Tanzisertib (USAN/INN 2011), JNK-930, JNK930, NSC-800943, EX-A3115 | ChEMBL, PubChem |
| Scaffold / Class | 2,8,9-trisubstituted purine (`9H-purin-2-amine`), ATP-competitive pan-JNK inhibitor | `CHEMBL1949521` / `PMID:22244937` |
| CAS Number | **`899805-25-5`** (alternate mapped CAS: `1629774-47-5`) | PubChem CID `11597537` |
| UNII / Registry | `M5O06306UO` (FDA GSRS); `CHEMBL1950289`; PubChem CID `11597537` | PubChem / ChEMBL |
| Formula / MW | `C21H23F3N6O2` / `448.45 g/mol` (PubChem: `448.4`) | ChEMBL / PubChem |
| InChIKey | `IBGLGMOPHJQDJB-IHRRRGAJSA-N` (ChEMBL, matches input SMILES); `IBGLGMOPHJQDJB-MOKVOYLWSA-N` (PubChem, omits cyclohexanol stereodescriptors) | ChEMBL / PubChem |
| Physicochemistry | ALogP `3.66` (XLogP `3.1`), exp. LogD `1.93`, pKa `5.47`, SIF solubility `780 µg/mL`, TPSA `97.12 Å²`, HBD `3`, HBA `8` (ChEMBL) / `10` (PubChem), RTB `5`, HA `32`, Ro5 violations `0`, QED `0.5481` | Task / `CHEMBL1949521` |
| Regulatory / Market | **Investigational, clinical development halted at Phase 2.** Not FDA/EMA-approved, not OTC, no generic. Available as a research chemical (e.g., MedChemExpress, ApexBio, Axon Medchem, AChemBlock, EUbOPEN chemogenomic set). | PubChem xrefs (132 sources), CT.gov |

*Note on stereochemistry:* The input SMILES `O[C@H]1CC[C@H](Nc2ncc3nc(Nc4c(F)cc(F)cc4F)n([C@H]4CCOC4)c3n2)CC1` matches `CHEMBL1950289` (`trans-4-...` cyclohexanol, `(S)-tetrahydrofuran-3-yl`). Metabolism papers (`PMID:25482583`, `PMID:25475995`) name the parent `trans` isomer CC-930 and its major rat epimerization metabolite **CC-418424** as the `cis`-isomer.

---

## 2. Target Novelty, Structural Docking & Confounding Pharmacology

### 2.1 PubMed / EuropePMC & ChEMBL Novelty Audit
- **Direct NLRP3 assays (`CHEMBL1741208`):** **0 hits** in PubMed (`("CC-930" OR "tanzisertib") AND (NLRP3 OR inflammasome OR pyroptosis OR "IL-1beta" OR "IL-1")`) and **0 bioactivities** in ChEMBL for CC-930 or any of its 20 analogs at ≥50% Tanimoto similarity.
- **Indirect pathway mention only:** A review (`PMID:34443594`, `PMC8399941`, Das et al. 2021) lists tanzisertib purely as an untested JNK inhibitor that *"may now be tested"* against inflammasome activation. Mechanistically, **JNK1 phosphorylates NLRP3 at S194** (mouse), an essential priming step for deubiquitination and inflammasome assembly (`PMID:28943315`, Song et al. 2017, *Mol Cell*). Thus, any cellular suppression of IL-1β/pyroptosis by CC-930 would be severely **confounded by upstream JNK1 inhibition** rather than direct NLRP3 binding.
- **NEK7 check:** Negative (`Kd > 30,000 nM` Kinobeads, `CHEMBL3991601`; `95%` of control in KinomeScan, `CHEMBL5465560`).

### 2.2 Computational Pose vs. NLRP3 Structure (`Q96P20`)
All 10 docked residues (`ALA227`, `ALA228`, `ARG578`, `ASP662`, `GLU629`, `ILE411`, `MET408`, `THR439`, `TYR632`, `VAL414`) map identically onto human NLRP3 (`UniProt Q96P20`). This defines the **NACHT domain (`220–536`) / Walker A (`226–234`)-adjacent MCC950/CRID3 allosteric pocket** (cf. PDB `7ALV`, 2.835 Å; PDB `7PZC`, 3.9 Å), where mutagenesis of `ALA228` or `ARG578` abolishes CRID3/MCC950 binding.
- Docking consensus: **`-9.673 kcal/mol`** (`conf1 = -9.387`, `conf2 = -9.959`), corresponding to an unvalidated hypothetical `Ki = 81.2 nM` (298.15 K; `LE = 0.302 kcal/mol/HA`), low scaffold similarity to known NLRP3 ligands (`max_tanimoto = 0.2045`).
- MD stability: **`MARGINAL_BINDER`** (`RMSD = 3.609 Å`, `E_int = -27.53 kcal/mol`).
- Benchmark NLRP3 ligands in ChEMBL: **CRID3/MCC950** (`CHEMBL3183703`, human MDM `IC50 = 5.0–8.1 nM`); **dapansutrile** (`CHEMBL3989943`, human MDM `IC50 = 1,000 nM`).

### 2.3 ChEMBL Selectivity Landscape (`CHEMBL1950289`, 886 Assays / 292 Targets)

| Target (ChEMBL ID) | Primary Metric | Value | Source Doc / PMID |
| :--- | :--- | :--- | :--- |
| **JNK3 / MAPK10** (`CHEMBL2637`) | Kinobeads `Kd` / biochem `IC50` | **`1.0 nM`** / **`6.0 nM`** | `CHEMBL3991601` / `CHEMBL1949521` |
| **JNK2 / MAPK9** (`CHEMBL4179`) | Kinobeads `Kd` / `Ki` / `IC50` | **`2.0 nM`** / **`6.2 nM`** / **`5.0–7.0 nM`** | `CHEMBL3991601` / `CHEMBL1949521` / `CHEMBL4840378` |
| **JNK1 / MAPK8** (`CHEMBL2276`) | Kinobeads `Kd` / `Ki` / `IC50` | **`17.0 nM`** / **`44.0 nM`** / **`61–133 nM`** | `CHEMBL3991601` / `CHEMBL1949521` / `CHEMBL4840378` |
| Cellular JNK (Jurkat / PBMC) | p-c-Jun `IC50` | `200 nM` (Jurkat) / `1,000 nM` (PBMC) | `CHEMBL1949521` |
| Cellular JNK (mouse) | RAW264.7 / `JNK1-/-` / `JNK2-/-` MEF | `1,120` / `1,400` / `6,800 nM` | `CHEMBL4840378` (`PMID:34894681`) |
| GAK (`CHEMBL4355`) | Kinobeads `Kd` | `156 nM` | `CHEMBL3991601` (`PMID:29191878`) |
| EGFR (`CHEMBL203`) | Enzymatic `IC50` | `380 nM` (KinomeScan `5.7–29%` PoC) | `CHEMBL1949521` / `CHEMBL5465560` |
| ERK1 / MAPK3 (`CHEMBL3385`) | `IC50` / Kinobeads `Kd` | `480 nM` / `3,692 nM` | `CHEMBL1949521` / `CHEMBL3991601` |
| p38α / MAPK14 (`CHEMBL260`) | Kinobeads `Kd` / `IC50` | `729 nM` / `3,400 nM` | `CHEMBL3991601` / `CHEMBL1949521` |
| MK2 (`CHEMBL2208`), ERK2 (`CHEMBL4040`), IRE1 (`CHEMBL1163101`) | Kinobeads `Kd` | `934`, `1,233`, `1,356 nM` | `CHEMBL3991601` |
| LIMK2 / LIMK1 / MYLK / SIK3 | Kinobeads `Kd` | `1,840` / `2,173` / `2,625` / `2,981 nM` | `CHEMBL3991601` |
| Broad kinome (KinomeScan, 441 assays) | Hits `≤35%` PoC | `42/441` (ERBB3 `4.6%`, NLK `5.2%`, STK36 `6.5%`, CLK2 `7.7%`, EPHB6 `7.8%`, CSNK1E `11%`, ABL1 `13–34%`, MERTK `17%`) | `CHEMBL5465560` |

CC-930 is **JNK2/3-biased over JNK1** (`Ki` `6.2` vs `44 nM`; ~7-fold) with notable kinase polypharmacology (GAK, EGFR, ERK1, p38α, MK2, IRE1). Because JNK1/2/3 engagement occurs at `1–44 nM` (`LE = 0.351`, `LipE = 4.55` for JNK2), achieving any hypothetical NLRP3 occupancy in vivo guarantees saturating pan-JNK blockade plus substantial off-target kinase engagement.

---

## 3. Quantitative ADME, Oral Bioavailability & Human PK

### 3.1 Preclinical & Human Disposition

| Species / Study | Regimen | `%F` | `Tmax` | `Cmax` | `AUC` | `CL` / `Vdss` / `t1/2` | Source |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Rat | 10 mg/kg PO (2 IV) | `30%` | `1.5 h` | `700 nM` | `1,390 ng·h/mL` (0–t) | `39 mL/min/kg`; `1.7 L/kg`; MRT `0.7 h` | `CHEMBL1949521` |
| Dog | 10 mg/kg PO (1 IV) | `27%` | `2.5 h` | `7,200 nM` | `38,567 ng·h/mL` | `3.4 mL/min/kg`; `1.5 L/kg`; MRT `7.3 h` | `CHEMBL1949521` |
| Cyno monkey | 10 mg/kg PO (1 IV) | `77%` | `1.3 h` | `11,000 nM` | `44,845 ng·h/mL` | `2.9 mL/min/kg`; `1.6 L/kg`; MRT `10.0 h` | `CHEMBL1949521` |
| Human `[14C]` ADME | Single PO | NR (no IV) | `1–2 h` | NR | NR | Fecal/biliary main route; parent `>83%` plasma radioactivity | `PMID:25482583` |
| Human Phase I (HV, n=14) | `75 mg` / `200 mg` QD × 6 d | NR | — | Mean plasma `0.81` / `1.89 µM` (`363` / `848 ng/mL`) | NR | Skin UVB p-c-Jun ↓ `57.1%` / `78.6%` | `PMID:27590145` |
| Human Phase II IPF (n=4 PK) | `100 mg QD`, Day 1 | NR | `~1 h` | `674 ng/mL` (`1.50 µM`) | `AUC0–8`: `3,339 ng·h/mL` | HV `t1/2 = 25–31 h` (cited) | `PMID:27590145` |
| Human Phase II IPF (n=4 PK) | `100 mg QD`, Day 14 ss | NR | `~1 h` | `1,040 ng/mL` (`2.32 µM`) | `AUC0–8`: `5,912 ng·h/mL` | Acc. ratio `~1.8×` (`AUC`: `1.77×`; `Cmax`: `1.54×`) | `PMID:27590145` |

*Metabolism & first-pass:* Human hepatocyte turnover is low (`<10%` in 4 h, vs `>75%` in rat/mouse; `PMID:25475995`). Unchanged CC-930 accounts for `>83%` of human plasma radioactivity (`PMID:25482583`). Elimination is predominantly **biliary/fecal** (up to 32% unchanged in human feces). Primary human biotransformation comprises **direct UGT glucuronidation** (`UGT1A1, 1A4, 1A10, 2B4`) and reversible **AKR1C1–4** oxido-reduction of the cyclohexanol (`AKR1C4` highest affinity for keto→parent) to cis-isomer CC-418424, which is glucuronidated by `UGT2B4/2B7`. No significant human sulfation was reported. Thus, **liposomal/phytosome reformulation is unnecessary for oral absorption**, although poor aqueous solubility motivated the water-soluble prodrug **KRev-202** for acute parenteral/rapid AKI dosing (`PMID:41695995`). Human absolute `%F`, plasma protein binding (`fu`), and CSF/BBB exposure (`Kpuu`) are **not publicly reported**.

### 3.2 Free-Concentration (`Cmax,u`) Sensitivity Analysis (`100 mg QD` ss, `Cmax,total = 2,319 nM`)
Because human `fu` is undisclosed in retrieved primary sources, unbound margins are modeled parametrically (note: no `100 mg BID` PK samples were collected; mono-exponential `R_acc(BID)` for `t1/2 = 25–31 h` is `3.53–4.25×`, giving an upper-bound linear estimate of `~2.38–2.86 µg/mL`, `5.31–6.39 µM` total — likely attenuated by multi-compartment distribution, as QD `Cmax` accumulated `1.54×` vs `2.06–2.41×` one-compartment prediction):

| Assumed Human `fu` | `Cmax,u` (nM) | `Cmax,u` / JNK2 `Ki` (`6.2 nM`) | `Cmax,u` / JNK1 `Ki` (`44 nM`) | `Cmax,u` / Hyp. NLRP3 `Ki` (`81 nM`) | `Cmax,u` / EGFR `IC50` (`380 nM`) | `Cmax,u` / ERK1 `IC50` (`480 nM`) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `1%` | `23.2` | `3.7×` | `0.53×` | `0.29×` | `0.06×` | `0.05×` |
| `5%` | `116.0` | `18.7×` | `2.64×` | `1.43×` | `0.31×` | `0.24×` |
| `10%` | `231.9` | `37.4×` | `5.27×` | `2.86×` | `0.61×` | `0.48×` |
| `20%` | `463.8` | `74.8×` | `10.5×` | `5.71×` | `1.22×` | `0.97×` |

**Interpretation:** At clinically administered oral doses (`100 mg QD–BID`), even at `fu = 5–10%`, CC-930 delivers **19–37×** `Ki` on JNK2 and **2.6–5.3×** `Ki` on JNK1, approaching EGFR/ERK1 `IC50` at the top end — explaining robust skin p-c-Jun PD (`78.6%` inhibition at `200 mg QD`) and late-onset systemic toxicity.

---

## 4. Clinical Safety, Hepatotoxicity & Trial Terminations

| Trial / Dataset | Design & Exposure | Key Safety Outcomes | Status / Termination Reason |
| :--- | :--- | :--- | :--- |
| **`NCT01203943`** (IPF, `CC-930-IPF-001`; `PMID:27590145`, `PMC5010551`) | Phase 2, `n=28` (mean age `67.1 yr`), 4-wk DBPC + 52-wk OLE (`50 mg QD`, `100 mg QD`, `100 mg BID`). Mean exposure: `38.8`, `22.5`, `7.8 wk` (overall `25.9 wk`). | **ALT↑: `6/28 (21.4%)`** — `0/10` (`50 QD`), `1/10` (`100 QD`), **`5/8 (62.5%)`** (`100 BID`). **AST↑: `6/28 (21.4%)`** — same split. **LDH↑: `4/28 (14.3%)` — `4/8 (50%)` at `100 BID`** (all 4 discontinued). **ALL 6 transaminase stops >3× ULN** (onset `8–12 wk`, resolved `2–4 wk` post-stop; no Hy's law). **AE discontinuations: `13/28 (46.4%)`** (`20%` / `50%` / **`75%`**). **Cardiac AE stops: `3/28 (10.7%)`**. SAEs: `3/28 (10.7%)` (*C. difficile* colitis, pneumonia, ALT/AST↑). Deaths: `0` on-tx, `2` post-tx (IPF). | **TERMINATED** — *"The benefit/ risk profile does not support continuation of this study."* Protocol amended down from `100 BID` to `100 QD`. |
| **`NCT01466725`** (DLE, `CC-930-DLE-002`; `PMID:32226339`) | Phase 2, `n=5`, `25–100 mg QD` or `100 mg BID` × 4–6 wk. | Terminated early; no quantitative AE tables posted. | **TERMINATED** — *"The benefit/risk profile does not support continuation of this study."* |
| Preclinical Renal / Tox (`PMID:21876346`, `CHEMBL1949521`, `CHEMBL5316351`) | Rat STZ-SHR `60 mg/kg BID × 10 wk`; in vitro cell panels. | **Exacerbated albuminuria** & reduced glomerular nephrin/podocin mRNA in diabetic SHR rats. Acute AA-AKI protective, chronic AA-CKD/senescence ineffective (`PMID:33643061`). HAP1 `IC50 > 30 µM`; Vero-E6 `IC50 > 19.95 µM`; CRC organoids mostly viable (`86–183%`). Ames, CYP3A4/2D6, and rat 90 mg/kg PO×4 d tox entries exist in ChEMBL without values. **No public hERG/QT `IC50`.** | Caution: chronic renal podocyte liability in diabetic hypertension. |

**Translational Context (Successor & Prodrug):** Celgene subsequently developed **CC-90001** (`CHEMBL4847106`, `PMID:34894681`) with greater JNK1 bias to improve upon CC-930; its Phase 2 trials (`NCT03142191` IPF; `NCT04048876` NASH/MASH) were later terminated for *"Business objectives have changed."* Separately, **KRev-202** (`PMID:41695995`, 2025) is a water-soluble prodrug of CC-930 investigated strictly for **short-pulse (24 h–4 d)** acute ischemic kidney injury — not chronic anti-aging use.

---

## 5. Final Assessment & Recommendation

**Verdict: `REJECTED_CLINICAL_SAFETY`.** CC-930 is definitively unsuitable as a chronic daily NLRP3-targeted geroprotective repurposing candidate for four converging reasons:
1. **Unacceptable chronic human safety:** Both Phase 2 trials (`NCT01203943`, `NCT01466725`) were terminated for unfavorable benefit/risk. Late-onset (8–12 wk) dose-dependent transaminitis (>3× ULN in `62.5%` at 100 mg BID, `10%` at 100 mg QD), `50%` LDH elevation at 100 mg BID, `46.4%` overall AE discontinuation (`75%` at 100 mg BID), and `3/28` cardiac-AE discontinuations preclude chronic dosing in healthy aging populations.
2. **Severe pharmacological confounding:** Potent pan-JNK inhibition (`Kd 1–17 nM`) plus GAK/EGFR/ERK1/p38α/IRE1 activity completely eclipses any putative NLRP3 interaction and confounds upstream JNK1→NLRP3 (S194) priming effects.
3. **Weak, unvalidated direct NLRP3 rationale:** Zero direct NLRP3 assay data, low structural similarity (`max_tanimoto = 0.2045`), and `MARGINAL_BINDER` MD stability (`3.609 Å`).
4. **Incomplete preclinical safety/PK package:** Missing public hERG/QT, CYP/DDI quantitation, human `fu`, and BBB penetration data, alongside exacerbated diabetic-hypertensive albuminuria in rats (`PMID:21876346`).

*Secondary note:* Do **not** repurpose CC-930 for chronic aging or NLRP3 studies; if JNK-driven *acute* injury (e.g., 24 h–4 d ischemia-reperfusion) is ever explored, that constitutes a separate **short-pulse JNK program** (e.g., KRev-202) outside chronic NLRP3 geroprotection.

---

## References (Verified Identifiers)
- `PMID:22244937` (Plantevin Krenitsky et al., *Bioorg Med Chem Lett* 2012, DOI: `10.1016/j.bmcl.2011.12.027`)
- `PMID:27590145` / `PMC5010551` (van der Velden et al., *Clin Transl Med* 2016, DOI: `10.1186/s40169-016-0117-2`)
- `PMID:25482583` (Atsriku et al., *Xenobiotica* 2015, DOI: `10.3109/00498254.2014.990949`)
- `PMID:25475995` (Atsriku et al., *Xenobiotica* 2015, DOI: `10.3109/00498254.2014.991367`)
- `PMID:29191878` / `PMC6542668` (Klaeger et al., *Science* 2017, DOI: `10.1126/science.aan4368`)
- `PMID:34894681` (Nagy et al., *J Med Chem* 2021, DOI: `10.1021/acs.jmedchem.1c01716`)
- `PMID:28943315` (Song et al., *Mol Cell* 2017, DOI: `10.1016/j.molcel.2017.08.017`)
- `PMID:34443594` / `PMC8399941` (Das et al., *Molecules* 2021, DOI: `10.3390/molecules26164996`)
- `PMID:32226339` / `PMC7087060` (Cutaneous Lupus Erythematosus, 2020)
- `PMID:21876346` (Lim et al., *Am J Nephrol* 2011, DOI: `10.1159/000331058`)
- `PMID:33643061` / `PMC7907440` (Yang et al., *Front Physiol* 2021, DOI: `10.3389/fphys.2021.599114`)
- `PMID:41695995` / `PMC12903125` (Nikolic-Paterson et al., *Front Pharmacol* 2025, DOI: `10.3389/fphar.2025.1667221`)
- `PMID:41786685` / `PMC12963638` (*Signal Transduct Target Ther* 2026)
- `NCT01203943`, `NCT01466725`, `NCT03142191`, `NCT04048876`; PDB `7ALV`, `7PZC`; UniProt `Q96P20`