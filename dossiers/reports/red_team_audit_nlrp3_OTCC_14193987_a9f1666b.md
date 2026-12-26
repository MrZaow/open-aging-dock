<!-- task_key=red_team_audit:nlrp3_OTCC_14193987 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Red-Team Audit: Ganoderenic Acid A (`OTCC_14193987`) vs. NLRP3 (`CHEMBL1741208`)

**Audit Verdict:** `DOWNGRADE_RISK` (challenging prior verdict `UNCERTAIN_NEEDS_DATA`)  
**Target:** Human NLRP3 (`CHEMBL1741208`, `UniProt:Q96P20`; 1,308 ChEMBL IC50 records)  
**Candidate:** Ganoderenic acid A (`CHEMBL1922171`, CAS `100665-40-5`, PubChem CID `14193987` [REST API HTTP 429; cross-verified via ChEMBL])

---

## 1. Executive Critique of `prior_verdict`

`UNCERTAIN_NEEDS_DATA` understates concrete structural, curation, translational PK, and safety liabilities. Four findings convert "missing data" into **`DOWNGRADE_RISK`**:

1. **Unflagged Reactive Electrophile (Michael Acceptor):** Unlike its saturated analog *Ganoderic acid A* (`CHEMBL602899`), *Ganoderenic acid A* (`CHEMBL1922171`) carries a **Dundee `Michael acceptor` alert** (`C=!@CC=[O,S]`) at its acyclic **C20(Me)=C22–C23=O enone** (plus an endocyclic C8=C9–C11=O enone), risking promiscuous thiol trapping, assay interference, and chronic haptenization/toxicity.
2. **ChEMBL Curation Artifact Invalidates `prior_reason` (`7.25 µM`):** Direct ChEMBL API inspection proves `CHEMBL2203027` (`PMID:23092389`, Ríos et al., *J Nat Prod* 2012 review) assigns the **exact value `7,250.0 nM`** across **57 rows spanning 19 distinct *Ganoderma* triterpenoids** (both `CHEMBL1922171` and `CHEMBL602899`) and **3 cell lines (`Bel-7402`, `P388`, `SGC-7901`)**, while `HeLa` is `>300,000 nM`. That `7.25 µM` figure is a review-table collapse artifact, not a validated compound-specific cytotoxicity IC50.
3. **Literature Conflation & Retraction:** Exact PubMed searches yield **12 total papers** on *Ganoderenic acid A* (**0 NLRP3, 0 PK**). Even for analog *Ganoderic acid A*, **none** of its 6 PubMed NLRP3 hits prove direct NACHT binding—and `PMID:35506157` (*Bioengineered* 2022, TLR4/NLRP3) was **retracted in Dec 2026 (`PMID:42821462`, DOI:`10.1080/21655979.2026.2730725`)**.
4. **Insurmountable Oral Exposure / Free-Concentration Gap & DDI/Off-Target Load:** Analog human PK (`PMID:22577465`) delivers **`t1/2 < 40 min`** and **`Cmax,u ≈ 0.21–1.06 nM`** (fasting), leaving a **~5,000×–25,000× shortfall** versus natural-product NLRP3 potencies (e.g., oridonin `5.18 µM`), while introducing **SRD5A2** endocrine inhibition (`PMID:42354038`), **mechanism-based CYP3A4 TDI** (analog `PMID:32285742`), **11β-HSD2** off-target liability (analog `CHEMBL1156911`), and rare concentrated-extract **DILI** case reports (`PMID:15464254`, `PMID:17621752`).

---

## 2. Chemical Identity, Physicochemical QC & Benchmark Comparison

*Ganoderenic acid A* (InChIKey `OVUOUFPIPZJGME-JQDIJSAQSA-N`; `(7β,15α,20E)-7,15-dihydroxy-3,11,23-trioxo-lanosta-8,20(22)-dien-26-oic acid`) is **chemically distinct** from *Ganoderic acid A* (`CHEMBL602899`, CAS `81907-62-2`, saturated C20–C22 bond) and has a **`Z`-isomer (`CHEMBL3827861`, `OVUOUFPIPZJGME-LMYMZFDYSA-N`)**. Critically, the input/ChEMBL Standard InChI leaves **C25 stereochemistry unspecified (`t16?`)**, implying epimeric uncertainty in docking and sourcing.

| Compound (ChEMBL ID) | Formula / MW | ALogP | TPSA (Å²) | HBD/HBA | QED | Structural Alerts | Human NLRP3 IC50 |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| **Ganoderenic acid A** (`CHEMBL1922171`) | `C30H42O7` / 514.66 | 4.05 | **128.97** | 3 / 6 | **0.47** | **Dundee: Michael acceptor** (`C=!@CC=[O,S]`); MLSMR: Ketone, long chain | **None measured** |
| Ganoderic acid A (`CHEMBL602899`, analog) | `C30H44O7` / 516.68 | 4.13 | 128.97 | 3 / 6 | 0.48 | MLSMR: Ketone, long chain (no Michael acceptor) | None direct |
| MCC950 / CRID3 (`CHEMBL3183703`) | 404.49 | 2.99 | 108.64 | 3 / 5 | 0.73 | Phase II halted (ALT/AST >3× ULN) | **5.0–8.1 nM** (MDM/THP-1); Na salt PBMC 30 nM vs WB **2,900 nM** (97× shift, `CHEMBL4750616`) |
| NT-0796 (`CHEMBL5409389`, Ph1) | 409.49 | 3.57 | 90.41 | — | — | Brain-penetrant ester prodrug | **0.32 nM** (PBMC) |
| DFV890 (`CHEMBL6147441`) | 420.56 | 3.28 | 117.67 | — | 0.71 | DILI monitoring in clinical protocols | **13 nM** (THP-1); **180 nM** (WB) |
| Dapansutrile / OLT1177 (`CHEMBL3989943`, Ph2) | 133.17 | -0.06 | 57.93 | 0 / 3 | 0.53 | Low hepatotoxicity reported | **1,000 nM** (MDM) |
| Oridonin (`CHEMBL1164920`, cov. NP) | 364.44 | 0.38 | 107.22 | 4 / 6 | 0.46 | Covalent enone (Cys279) | **5,180 nM** (THP-1/PBMC) |

*Rule-of-5 / CNS flags:* `CHEMBL1922171` violates Ro5 (`MW > 500`), has **0 aromatic rings**, `NP-likeness = 3.15`, `TPSA = 128.97 Å²` (>>90 Å² BBB cutoff; approaching 140 Å² oral absorption cliff), and an **ionizable C26 carboxylic acid** (anionic at pH 7.4 → severely restricts passive membrane permeability, BBB entry, and drives high albumin binding). Note IR/Raman `1620 cm⁻¹` confirms the conjugated enone differentiating GOA from GAA (`PMID:30502725`).

---

## 3. Target Novelty, Literature Verification & Structural Critique (`PDB:7ALV`)

- **Database Counts:** Exact PubMed `"ganoderenic acid A"` = **12 hits** (**0 NLRP3, 0 PK**, 3 tox/enzyme hits); `ganoderenic` = 44 hits. EuropePMC `"ganoderenic acid A"` = 471 hits (full-text mentions, mostly analytical Q-marker lists; `12` co-mention NLRP3 only in multi-herbal/review background, none testing GOA against NLRP3). ClinicalTrials.gov v2 = **0 trials** for `ganoderenic` or `"ganoderic acid"`.
- **Analog GAA NLRP3 Literature (Non-Direct & Compromised):** Of 6 PubMed hits for `"ganoderic acid A" AND (NLRP3 OR inflammasome)`:
  - `PMID:35506157` (*Bioengineered* 2022) — **RETRACTED** (`PMID:42821462`, Dec 2026).
  - `PMID:33857491` (*Biochem Pharmacol* 2021) — Antidepressant/anti-NLRP3 activity **abolished by FXR knockout or z-gugglesterone** (upstream bile-acid receptor mechanism, not NACHT).
  - `PMID:39811933` (*J Agric Food Chem* 2025) — Acts via gut microbiota and **TLR4** downregulation in SAP.
  - `PMID:42212587` (*J Agric Food Chem* 2026) — Pyroptosis suppression attributed to **Cry1** binding by SPR.
  - `PMID:41108927` (*Arch Oral Biol* 2026) — Inhibits **NLRP6** (non-selective across inflammasomes). Similarly, `PMID:41810066` (*Exploration* 2026) attributes *G. lucidum* triterpene neuroprotection to **MD2/TLR4** (esp. GA-K).
- **Docking Pocket vs. Electrophile Mismatch (`PDB:7ALV`):** Direct inspection of RCSB `PDB:7ALV` (chain A, ligand `RM5` / NP3-146; cf. cryo-EM `PDB:7PZC` NLRP3–MCC950) confirms **all 10 docked residues** (`ALA227`, `ALA228`, `PHE410`, `ILE411`, `PHE575`, `ARG578`, `GLN624`, `LEU628`, `MET661`, `ASP662`) define the **canonical non-covalent MCC950 allosteric NACHT/LRR interface pocket**. Distance measurements from the pocket centroid (and nearest pocket atom) to cysteine `SG` atoms show canonical covalent sites are **far outside reach**:
  - `CYS279` (oridonin covalent site): **30.12 Å** (min 22.73 Å)
  - `CYS419` (INF39 covalent site): **19.47 Å** (min 9.28 Å)
  - Nearest cysteines: `CYS633` (9.92 Å centroid / 4.04 Å min), `CYS415` (14.26 Å / 3.88 Å), `CYS409` (13.66 Å / 5.19 Å).
- **Docking Energy Realism:** `consensus_kcal = -9.765 kcal/mol` translates ideally via ΔG = RT ln(Kd) to `Kd ≈ 69.5 nM` (298 K) or `131.6 nM` (310 K), with **marginal Ligand Efficiency (`LE = 0.264 kcal/mol/HA`, HA = 37)**. Empirical scoring ignores the substantial desolvation penalty of the ionized C26 carboxylate and two secondary hydroxyls (`TPSA = 128.97 Å²`) and typically overestimates affinity of acidic lipophilic natural products by 2–4 kcal/mol.

---

## 4. Quantitative PK & Free-Concentration Analysis (`Cmax,u` vs. `IC50` / `Ki`)

Because **zero PK data exist for Ganoderenic acid A**, saturated analog **Ganoderic acid A** (`MW 516.68`) serves as a *best-case* proxy (lacking the reactive C20–C22 enone liable to GSH/hepatic clearance). As no verified experimental `fu` exists for either acid, **`fu = 0.01–0.05` (95–99% PPB)** is modeled as a conservative sensitivity band for acidic lipophilic triterpenoids (consistent with MCC950's verified 97-fold PBMC→whole-blood shift, `CHEMBL4750616`).

| Regimen / Proxy Source | %F / `t1/2` | Total `Cmax` | Modeled `Cmax,u` (`fu = 0.01–0.05`) | Margin vs. `5.18 µM` (oridonin) | Required `IC50` (`Cmax,u/IC50 ≥ 1`) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Human fasting**, 3,000 mg Ling Zhi extract (`PMID:22577465`, *n*=12) | ND / **`<40 min`** (`Tmax ~30 min`) | 10.99 ± 4.02 ng/mL (**21.3 nM**) | **0.21–1.06 nM** | **`4.1×10⁻⁵ – 2.0×10⁻⁴`** (4,900–24,700× short) | **≤ 0.2–1.1 nM** |
| **Human fed**, 3,000 mg extract (`PMID:22577465`) | Food cuts `Cmax`, delays `Tmax` | 3.84 ± 1.56 ng/mL (**7.4 nM**) | **0.07–0.37 nM** | `1.4×10⁻⁵ – 7.2×10⁻⁵` | ≤ 0.07–0.37 nM |
| **Rat 100 mg/kg po** (Jin et al., *Int J Pharmacol* 2015; no PMID) | **8.68–17.97%** / po 2.18–2.46 h (iv 0.36–0.63 h) | 358.74 ng/mL (**694.3 nM**) | **6.9–34.7 nM** | `0.0013 – 0.0067` | ≤ 7–35 nM |
| **Rat 400 mg/kg po** (Jin et al., 2015; ~4.5 g HED) | Same range | 3,010.40 ng/mL (**5,826 nM**) | **58.3–291.3 nM** | `0.011 – 0.056` | ≤ 58–291 nM |

*Bottom line:* Achieving `Cmax,u / IC50 ≥ 1` in humans from an OTC extract requires **sub-nanomolar potency (~0.2–1 nM)**—matching `NT-0796` (`0.32 nM`) and beating `MCC950` (`5–8 nM`), implausible for a `LE = 0.264` natural triterpenoid. A `t1/2 < 40 min` also precludes sustained once- or twice-daily NLRP3 target coverage.

---

## 5. Polypharmacology, DDI & Chronic Safety Liabilities

### Verified Off-Targets & Analog Hazards
- **Ganoderenic acid A (`CHEMBL1922171`):** Human **aldose reductase (`AKR1B1`, `CHEMBL1900`)** `IC50 = 119.2 µM` (`PMID:22047696`; free COOH essential per `PMID:20379959`); **α-glucosidase** `IC50 = 445.3 µM` (`PMID:24070782`); **β-glucuronidase** `IC50 = 0.12 mg/mL` (~233 µM, `PMID:10077435`); **5α-reductase type 2 (`SRD5A2`)** **`41.82 ± 2.09%` inhibition** (`PMID:42354038`, 2026 — anti-androgenic/neurosteroid risk in chronic aging use); **COX-2** ligand/inhibitor hit (`PMID:36958357`, 2023); en-lncRNA `FR121302`/`Popdc2` suppression in Hepa1-6 HCC cells (`PMID:39186989`, 2025); mapped to nuclear receptors `AR`, `ESR1`, `PGR`, `NR3C1`, `NR3C2` (`PMID:28882624`).
- **Analog GAA (`CHEMBL602899`):** **`11β-HSD2` (`CHEMBL3746`) 76% inhibition at 20 µM** and `11β-HSD1` 46% (`PMID:20100662` — classic triterpenoid acid **pseudohyperaldosteronism / hypertension / hypokalemia** risk); `MDM2` SPR `Kd = 12.73 µM` (`PMID:38581732`); `HepG2` `IC50 = 38.7 µM` / `CC50 = 80 µM` (`PMID:24974349`, `PMID:31035236`); unconfirmed `TNF-α` `Kd = 8.53 nM` (`PMID:24974349`).

### CYP450 / DDI, DILI, hERG & On-Target Safety
- **CYP450 DDI:** In human liver microsomes, analog GAA (`PMID:32285742`, Xu et al. 2020) shows **non-competitive + time-dependent CYP3A4 inhibition** (`IC50 = 15.05 µM`, `Ki = 7.16 µM`, reported `KI = 7.91 µM`) and **competitive CYP2D6 inhibition** (`IC50 = 21.83 µM`, `Ki = 10.07 µM`); a 66-triterpenoid *G. lucidum* library (`PMID:39619618`, 2024) also flags broad CYP1A2 inhibition. While extract systemic `[I]u/Ki,CYP3A4` is negligible (`1.5×10⁻⁴` fasting; `0.041` at 400 mg/kg rat), **hypothetical purified oral doses (10–500 mg GOA)** yield luminal **`[I]gut = 77.7–3,886 µM` → `[I]gut / Ki,CYP3A4 = 10.9–542.8`** (100 mg = **108.5**, ~10× above FDA's `R1,gut = 11` threshold; CYP2D6 `[I]gut / Ki = 77.2` at 100 mg!).
- **DILI Paradox:** Preclinical CCl4 hepatoprotection (`PMID:10077435`) contrasts with rare human **acute/cholestatic DILI** and **fatal fulminant hepatitis** linked to concentrated *G. lucidum* powders (`PMID:15464254`, Yuen 2004; `PMID:17621752`, Wanmuang 2007; NIH LiverTox notes acute hepatocellular injury, rare, imperfectly excluded confounders). Combined with **MCC950's Phase II discontinuation for ALT/AST >3× ULN**, hepatotoxicity warrants high scrutiny.
- **Uncharacterized Gates & Hemostasis:** **0 experimental hERG/QT, Ames/genotox, GSH-trapping, or pure-compound GLP tox studies.** *G. lucidum* shows in vitro antiplatelet effects (clinical trials in healthy volunteers neutral; caution with warfarin/surgery). Chronic NLRP3 inhibition carries modest infection-risk considerations in frail elderly cohorts.

---

## 6. Formulation Workarounds, Regulatory & IP/FTO Reality

- **Delivery Workarounds:** Lipid/polymeric nanocarriers improve *G. lucidum* triterpenoid oral bioavailability **≥5-fold** in rodents (`PMID:42653670`, *Pharmaceuticals* 2026 review). Yet even a 5× gain on fasting human extract exposure only lifts `Cmax,u` to **`~1.1–5.3 nM`** without fixing the `<40 min` half-life, BBB barrier, or **heightened hepatic/CYP exposure**. C26-methyl esterification (cf. lipid-lowering methyl ganoderenic acid A, `PMID:41647298`) improves lipophilicity/permeability but destroys the free carboxylate needed for H-bonding/target engagement (demonstrated for `AKR1B1`, `PMID:20379959`).
- **Regulatory & IP/FTO:** US FDA `GRN 413` covers *G. lucidum* **mycelial β-glucans** (food use), *not* isolated ganoderenic acid A; under EU Regulation **(EU) 2015/2283**, fruiting-body water extracts are non-novel, but **concentrated/isolated solvent fractions require Novel Food authorization**. As an unmodified natural product, composition-of-matter IP is largely unpatentable (US §101); Chinese/PCT filings already list GOA for fingerprinting and AR/enzyme disclosures.

---

## 7. Risk Matrix

| Dimension | Finding | Severity | Evidence |
| :--- | :--- | :---: | :--- |
| **Target Validation / Novelty** | 0 direct NLRP3 hits for GOA; analog GAA acts upstream/indirectly; 1 NLRP3 paper retracted | **HIGH** | PubMed (0 hits); `PMID:33857491`, `39811933`, `42212587`, `41108927`; Retraction `PMID:42821462` |
| **Chemical Reactivity & QC** | Dundee `Michael acceptor` (`C20=C22–C23=O`); C25 epimer `t16?`; distal from Cys279/Cys419 | **HIGH** | `CHEMBL1922171`; `PDB:7ALV` (`CYS279` 30.12 Å, `CYS419` 19.47 Å) |
| **Oral PK / Free Exposure** | Analog `t1/2 < 40 min`, `%F = 8.7–18%`, `Cmax,u ≈ 0.21–1.06 nM` (5,000–25,000× below oridonin) | **CRITICAL** | `PMID:22577465`; Jin et al. 2015; `TPSA = 128.97 Å²`, `MW = 514.66` |
| **BBB / CNS Penetration** | Anionic carboxylate + `TPSA 128.97 Å²` precludes passive CNS exposure for neuro-aging | **HIGH** | `CHEMBL1922171` vs. NT-0796 (`TPSA 90.41 Å²`) |
| **DDI (CYP450)** | Analog non-competitive + TDI CYP3A4 (`Ki 7.16 µM`), CYP2D6 (`Ki 10.07 µM`); `[I]gut/Ki = 108.5` at 100 mg | **HIGH** | `PMID:32285742`; `PMID:39619618` |
| **Polypharmacology / Endocrine** | `SRD5A2` (42%), `AKR1B1`, `COX-2`, `β-glucuronidase`; analog `11β-HSD2` (76% @ 20 µM) | **MEDIUM-HIGH** | `PMID:42354038`, `22047696`, `36958357`, `10077435`, `20100662` |
| **Cytotoxicity Citation** | Prior `7.25 µM` cytotoxicity claim is a ChEMBL table-collapse artifact (57 identical rows) | **LOW (Corrected)** | `CHEMBL2203027` (`PMID:23092389`), 19 compounds × 3 lines = `7,250 nM` |
| **DILI / Safety Gaps** | Rare fulminant hepatitis from powders; 0 hERG/Ames/GLP data; MCC950 Ph2 liver failure class flag | **HIGH** | `PMID:15464254`, `17621752`; LiverTox |
| **Regulatory / IP (FTO)** | Unpatentable natural product; isolated compound requires EU Novel Food / IND pathway | **MEDIUM-HIGH** | `(EU) 2015/2283`; FDA `GRN 413` excludes GOA |

---

## 8. Conditional Rescue / Kill-Criteria Gate

Only revisit if a resource-rich program deliberately seeks natural-product NLRP3 tool matter: (1) **Direct NLRP3 binding + selectivity**: stereo-defined GOA (`>98%`, C25 resolved) vs. saturated GAA in human THP-1/PBMC IL-1β/pyroptosis (with NLRC4/AIM2 + CellTiter-Glo counter-screens) and SPR/ATPase assay — **KILL if `IC50 > 1 µM`, non-selective, or dependent on priming/LPS washout**. (2) **Reactivity**: GSH/cysteine trapping ± S9/HLM (`24 h`) — **KILL if covalent adduct forms without specific Cys279/419 engagement**. (3) **ADMET**: experimental `fu`, Caco-2/MDCK-MDR1 efflux, hERG patch-clamp, and CYP3A4 TDI verification. Absent sub-µM direct engagement *and* a medicinal-chemistry redesign replacing the enone and carboxylate, **do not advance**.