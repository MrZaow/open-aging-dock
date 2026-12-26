<!-- task_key=pk_cmax_audit:hsd11b1_OTCC_13934286 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Clinical Pharmacokinetics Audit: Ganoderol B (`OTCC_13934286`) for 11β-HSD1 (`hsd11b1`)

## 1. Candidate Summary & Verdict
- **Candidate:** Ganoderol B (ganodermadiol; PubChem CID `13934286`, CAS `104700-96-1`, ChEMBL `CHEMBL240972`, InChIKey `AOXXVRDKZLRGTJ-AZIDVCJLSA-N`)
- **Physicochemical Properties:** MW `440.7 g/mol` (exact mass `440.37`), `XLogP = 7.4`, `TPSA = 40.5 Å²`, `HBD = 2`, `HBA = 2`, `RotatableBondCount = 5`
- **Target & Computational Prior:** 11-beta-hydroxysteroid dehydrogenase 1 (`hsd11b1`); consensus docking `-10.695 kcal/mol`, MD verdict `MARGINAL_BINDER`
- **Audit Verdict:** **`PK_LOW_EXPOSURE`**

## 2. Dosing Regimen & Oral Bioavailability (`%F`)
- **Regulatory Status:** OTC / nutraceutical constituent of *Ganoderma lucidum* (Reishi / Ling Zhi); no FDA or EMA drug label exists for isolated Ganoderol B.
- **Human Oral Dosing (Extract Surrogate):** Clinical PK studies of *Ganoderma lucidum* preparations administer **`3,000 mg` single oral doses** of fruiting body water extract (`MG2FB-WE`) in healthy male volunteers (PMID `22577465` / `PMC3346975`; PMID `27747224`).
- **Oral Bioavailability (`%F`):** Absolute oral `%F` is **not established** for pure Ganoderol B (0 human PK studies across 19 PubMed entries). Across *Ganoderma* lanostane triterpenoids, native oral bioavailability is **very low** due to poor aqueous solubility (pronounced for Ganoderol B at `XLogP = 7.4`), extensive Phase I (CYP-mediated) and Phase II (glucuronidation/sulfation) first-pass metabolism, and food-sensitive absorption (PMID `22577465`, PMID `39619618`).

## 3. Human Peak Plasma `Cmax` (Total & Unbound), Half-Life & BBB Penetration
Because no human plasma PK data exist for isolated Ganoderol B, systemic exposure is bounded using human clinical LC-MS PK data for co-occurring *Ganoderma* triterpenoids (PMID `22577465`, 12 healthy male volunteers, `3,000 mg` oral Ling Zhi water extract, fasting):
- **Total Plasma `Cmax` (Surrogate Triterpenes):**
  - Ganoderic acid A: **`10.99 ± 4.02 ng/mL`** (`~21.3 nM` total)
  - Ganoderic acid F: **`2.57 ± 0.91 ng/mL`** (`~4.5 nM` total; often suppressed below LLOQ in the fed state)
  - Even assuming equivalent molar exposure for Ganoderol B (MW `440.7`), total `Cmax` would lie near **`~5–25 nM`**, and is likely substantially lower in water extracts given Ganoderol B's neutral lipophilic structure (`XLogP = 7.4`) vs. carboxylated ganoderic acids.
- **Protein Binding (`fu`) & Unbound `Cmax,u`:** Experimental human `fu` for Ganoderol B is **unreported**. Given `XLogP = 7.4`, high plasma protein binding (`fu << 0.05`) is expected, bounding estimated unbound human plasma **`Cmax,u` to `< 0.1–1.2 nM`** (sub-nanomolar to ~1 nM upper bound).
- **Kinetics (`Tmax`, `t1/2`):** Rapid absorption (`Tmax ≈ 30 min`) with rapid systemic clearance (**elimination `t1/2 < 40 min`** for ganoderic acids A and F; PMID `22577465`).
- **BBB Penetration:** No experimental `Kp` or `Kp,uu` data exist for Ganoderol B. Although `TPSA = 40.5 Å²` is low, `XLogP = 7.4`, MW `440.7`, high nonspecific binding, and rapid clearance (`t1/2 < 40 min`) indicate minimal free brain exposure. (In PMID `38362879`, Ganoderol B showed *in vitro* Aβ42 fibril binding, whereas ergosterol and ganoderic acid DM—not Ganoderol B—were advanced *in vivo*.)

## 4. Target Potency (`11β-HSD1`) Comparison & ClinicalTrials.gov
- **11β-HSD1 (`hsd11b1`) Activity Gap:** **Zero** experimental inhibition or binding data (`IC50`/`Ki`) exist for Ganoderol B against `11β-HSD1` in PubMed (`0` hits) or ChEMBL (`CHEMBL240972`: 18 bioactivity records total, none on `HSD11B1`).
- **Observed *In Vitro* Potencies of Ganoderol B (`CHEMBL240972`):**
  - LPS-induced NO inhibition (BV-2 cells): `IC50 = 13.72 μM` (`13,720 nM`, `CHEMBL3826961`)
  - Acetylcholinesterase (AChE) inhibition: `IC50 = 26.78 μM` (`26,780 nM`, `CHEMBL1914414`; BChE `> 200 μM`)
  - HeLa cytotoxicity: `IC50 = 101 μM` (`101,000 nM`, `CHEMBL2203027`)
  - α-Glucosidase inhibition: `IC50 = 119.8 μM` (`48.5 μg/mL`, PMID `21596546`, `CHEMBL3593234`)
  - Anti-androgen / 5α-reductase assays: `31–50%` activity/inhibition in rat/LNCaP models (PMID `17499997`, `CHEMBL1139983`)
- **PK/PD Margin:** Documented *in vitro* potencies (`13.7–120 μM`) exceed estimated unbound human plasma `Cmax,u` (`< 1 nM`) by **`> 10,000-fold`** (and surrogate total `Cmax` by `> 500–5,000-fold`). Combined with its `MARGINAL_BINDER` MD classification, sustained `11β-HSD1` engagement is unreachable at human OTC doses.
- **ClinicalTrials.gov Audit:** `0` trials mention Ganoderol B. Broad *Ganoderma lucidum* searches show no aging-focused `11β-HSD1` or Ganoderol B PK trials; active/completed extract trials target other endpoints (`NCT00224263` early Parkinson's disease; `NCT06739720` CFS/post-COVID fatigue; `NCT07964892` liver/metabolic markers; `NCT05841901` asthma; `NCT03782974` / `NCT03829228` Proglucamune; `NCT02785523` GI neoplasms).
- **Safety / DDI Note:** No acute human safety block is established for oral *Ganoderma* extracts, though triterpenoid fractions inhibit CYP450 isoforms and alter drug PK in rats (PMID `39619618`).

## 5. Conclusion
Because isolated Ganoderol B lacks human PK data, carries severe solubility/lipophilicity liabilities (`XLogP = 7.4`), and surrogate human *Ganoderma* triterpenoid dosing (`3,000 mg`) yields nanomolar total plasma levels (`2.57–10.99 ng/mL`, `t1/2 < 40 min`, estimated unbound `Cmax,u < 1 nM`) orders of magnitude below micromolar *in vitro* activities (`13.7–120 μM`) with no verified `HSD11B1` activity, the audit verdict is **`PK_LOW_EXPOSURE`**.