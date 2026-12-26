# Tier 1 Primary Audit: Crenolanib (`BROAD_01250`) vs. ROCK2 (`CHEMBL2973`)

**Verdict:** `REJECTED_CLINICAL_SAFETY` | **Regimen Fit:** `REJECTED_CLINICAL_SAFETY` (excludes `CHRONIC_DAILY_CANDIDATE` and `INTERMITTENT_PULSE_ONLY`)
**Target:** ROCK2 (`CHEMBL2973`, UniProt `O75116`, 1,388 aa) | **Drug:** Crenolanib (`CP-868,596`; besylate `CP-868,596-26`), unapproved Phase 3 TKI

## 1. Executive Summary
Crenolanib scored strongly in silico against ROCK2 (consensus -9.834 kcal/mol; conf1 -9.905, conf2 -9.763; `max_tanimoto` 0.2195; QED 0.5038; 13 contacts/4 polar; MD `STABLE_BINDER`, RMSD 2.622 Å, -35.27 kcal/mol), but multi-source clinical auditing rejects it for aging repurposing:
- **No ROCK2 proof & selectivity inversion:** Zero published ROCK2/ROCK1 `IC50`/`Ki`/`Kd` data exist. Crenolanib is a potent type I inhibitor of FLT3 (`Kd` 0.74 nM), PDGFRα (2.1 nM), PDGFRβ (3.2 nM), and NQO2 (`Kd,app` 40 nM, `PDB:5LBY`); systemic exposure saturates class III RTKs >100–1,000× before any hypothetical ROCK2 engagement.
- **Prohibitive clinical toxicity:** Across monotherapy/maintenance trials (`NCT01657682`, `NCT01522469`, `NCT02400255`, `NCT01393912`), it drives nausea (60–92%), vomiting (46–92%), diarrhea (38–85%), ALT/AST/GGT elevations (20–69%; Gr3–4 up to 33%), cytopenias/lymphopenia, peripheral/periorbital edema (17–41%), pleural/pericardial effusions (5–25%), GI hemorrhage (9–15% SAE in R/R AML), and AKI/proteinuria.
- **Off-target mitotic cytotoxicity:** Causes PDGFR-independent mitotic/centrosome defects and endothelial apoptosis (`IC50` 4.6–8.4 µM, PMID:31235865).
- **PK/DDI & CNS limits:** Exposure CV 86–96% (`CL/F` 10.7–592 L/h), CYP3A clearance, ~1.9× AUC spike with PPI/H2RA (`PMC8957602`), `piperidin-4-amine` metabolic/DEREK alarms (PMID:41246990), and ABCB1 efflux (`CSF:serum` = 0.025).
- **No OTC/generic access:** Unapproved by FDA/EMA; research-chemical vendor only.

## 2. Identity, Regulatory & Access Status

| Field | Verified Value | Source |
|---|---|---|
| Codes / Salt | `CP-868,596` (base); `CP-868,596-26` (besylate) | NCIt `C64639`/`C106204` |
| CAS (Base / Besylate) | `670220-88-9` / `670220-93-6` | Wikidata, NCIt |
| UNII (Base / Besylate) | `LQF7I567TQ` / `MC4B01024K` | NCIt `C64639`/`C106204` |
| Registry IDs | `CHEMBL2105728`, CID `10366136`, `DB11832`, KEGG `D10102` | Wikidata |
| InChIKey / Formula | `DYNHJHQFHQTFTP-UHFFFAOYSA-N` / `C26H29N5O2` | Wikidata, SMILES check |
| MW / Exact Mass | 443.54 g/mol (33 heavy atoms) / 443.232125 Da | Wikidata, `PMC7709138` |
| Regulatory | Phase 3 investigational; NOT FDA/EMA-approved (openFDA 404) | openFDA, `PMC13804815` |
| OTC / Generic / Lab | No OTC/generic. Lab: Selleckchem `S2730`; clinical: Arog | `PMC8067177`, `PMC6738084`, `PMC5669937` |

**Key Phase 3 trials (22 total in ClinicalTrials.gov):** `NCT03258931` (`ARO-021`, ND FLT3+ AML vs midostaurin, n=214, completed 2026-04-06, unpublished per PMID:43090963), `NCT03250338` (R/R FLT3+ AML, n=106, completed 2026-04-03, unpublished), `NCT02847429` (D842V GIST, n=120, UNKNOWN), `NCT02298166` (TERMINATED, n=9), `NCT03620318` (compassionate use, AVAILABLE).

## 3. Target Novelty & Pharmacology

**ROCK2 active-site verification (`O75116`, kinase domain 92–354, proton acceptor ASP214):** All 10 docked residues match canonical ROCK2: ILE98, GLY99, GLY101, PHE103 (P-loop 98–106), LYS121 (catalytic Lys), LEU123, ASP218, LEU221, ALA231, and ASP232 (DFG).

**Novelty (EuropePMC):** Zero publications report direct ROCK2/ROCK1 inhibition (`IC50`/`Ki`/`Kd`) by crenolanib (`abs_rock` 6 hits; `rock_direct` 8 hits—all indirect pathway mentions). Pre-fetched PMID:28783171 (`PMC5702717`) covers PDGFRα–LAMB1–K19 signaling in HCC, not ROCK2. Indirect links include PDGF-BB/PDGFR→RhoGDI1/Cdc42 (PMID:34572355, `PMC8470270`), FLT3-ITD→ROCK/LIMK/cofilin (PMID:33373830), and PDGFRα→RhoA/ROCK2 in DMD (PMID:35132805, `PMC8977967`). In Klaeger et al. 2017 (PMID:29191878, `PMC6542668`, kinobeads of 243 clinical kinase drugs), ROCK2/ROCK1 are absent from reported crenolanib targets *(raw supplementary matrix uninspected; ChEMBL REST timed out, so `CHEMBL2105728` vs `CHEMBL2973` assay rows could not be directly queried)*. Non-oncology studies report PDGFR-dependent antifibrotic activity in liver (PMID:33916518, `PMC8067177`—also triggering HSC IRE1α/JNK stress & lipid accumulation), systemic sclerosis (PMID:28433542, `PMC5560111`), and DMD (PMID:27569721, `PMC5113675`), plus MCAO stroke (PMID:28943249, `PMC5653447`). **Zero lifespan/longevity studies exist.**

| Target / Pathway | Potency | Notes / Modality | Source |
|---|---|---|---|
| FLT3 (WT/ITD/D835/F691L) | `Kd` 0.74 nM; `IC50` ~2 nM | Type I pan-FLT3 inhibitor | `PMC5669937`; PMID:24623852; PMID:24046014; `PMC13373645` |
| PDGFRα (WT / D842V) | `Kd` 2.1 nM; D842V `IC50` ~10 nM | 135× imatinib (GIST) | `PMC5669937`; PMID:22745105 |
| PDGFRβ (WT) | `Kd` 3.2 nM | Primary RTK target | `PMC5669937` |
| NQO2 (FAD pocket) | `Kd,app` 40 nM | Non-kinase; X-ray `PDB:5LBY` | PMID:29191878 (`PMC6542668`) |
| KIT (WT / D816) | `Kd` 78 nM; cell 100–250 nM | ~105× weaker than FLT3 | `PMC5669937` |
| FECH (non-kinase) | µM range | Clinically relevant conc. | PMID:38852338 (`PMC11243610`) |
| MAPK1, SHMT2, SLC25A11, HIGD1A | Pull-down (no `Kd`) | Photoaffinity probe hits | PMID:30942519 |
| Mitotic/actin tox (PDGFR-indep.) | `IC50` 4.6–8.4 µM (72 h) | ECRF24 4.6, A2780 5.1, HUVEC 8.4 µM | PMID:31235865 (`PMC6738084`) |
| ROCK2 (`CHEMBL2973`) | N/A (unmeasured) | In silico docking only | This audit |

## 4. Human Oral PK & Free-Concentration Math

| PK Parameter | Verified Human Value | Regimen / `N` | Source |
|---|---|---|---|
| Oral `%F` | Not reported (no IV arm; `CL/F`, `V/F` only) | — | `PMC8957602` |
| Food / Dosing | Fed improves GI tolerability, ↑variability; RP2D 100 mg BID fed (AML: 100 mg TID; fasted MTD 200 mg QD) | Solid / AML | PMID:19738123; `PMC11107896` |
| `Tmax` | Mean 2.30 h (med. 1.75 h, CV 64%); ped. 4 h (1–8 h) | 100 mg BID fed (n=13) | `PMC2990584`; `PMC8717895` |
| Adult `Cmax` (total) | Mean 493 ng/mL (1,112 nM), med. 419 ng/mL (945 nM), CV 86%; D1 225 ng/mL (507 nM) → D15 ~1 µM | 100 mg BID fed (n=13) | `PMC2990584` T4; `PMC7709138` |
| Ped. `Cmax` (D28 SS) | Med. 2,010 nM (1,300–4,210); 220 mg/m² up to 9,620 nM | 170 mg/m² QD (n=6) | `PMC8717895` T2 |
| Adult `AUC(0–12)` | Mean 3,200 h·ng/mL (7,215 h·nM), med. 2,240, CV 96% | 100 mg BID fed (n=13) | `PMC2990584` T4 |
| `CL/F` & PPI DDI | Adult AML mean ~60 L/h (10.7–592 L/h). Ped. 58.8 vs 26.1 L/h (+PPI/H2RA, P<0.0001; `AUC(0–24)` 9,668→18,605 h·nM) | Adult; ped. n=55 | `PMC8957602` |
| `t1/2` | 6.8–9 h (AML; ped. 4.9–8.5 h); 14±4.2 h (12.3–18.5) solid tumors; minimal accumulation | Multiple | `PMC8957602`, `PMC11107896`, `PMC7709138` |
| Metabolism | CYP3A primary (no active metabolites); HLM `CLint` 26.79 mL/min/kg, `t1/2` 30.27 min (`piperidin-4-amine` 99% labile). No UGT/SULT data. | HLM; clinical | `PMC8957602`, `PMC11107896`, PMID:41246990 |
| PPB (`fu`) | Exact % unpublished; qualitatively "little/minimal" | AML reviews | `PMC7709138`, `PMC12608606` |
| CNS / BBB | ABCB1 (P-gp) substrate (~5× resistance, PSC-833 reversible; not ABCG2/ABCC1). CSF 9.15 & 13.6 nM; paired serum 546 nM (`CSF:serum` 0.025) | In vitro; ped. n=2 | PMID:25597754 (`PMC7709138`); `PMC8717895` |

*Chemistry note:* `PMC8957602` calls crenolanib (`pKa` ~9.8) a "weak acid" to explain ~1.9× PPI/H2RA AUC elevation; its `4-aminopiperidine` is a basic amine (BH+ pKa ~9.8), so the empirical DDI likely reflects altered dissolution, oxetane acid-stability, or transporter/CYP3A effects.

**Free-concentration (`Cmax,u`) math (1 ng/mL = 2.2546 nM):** At adult 100 mg BID fed mean `Cmax` = 1,112 nM (preclinical MEC 16 ng/mL = 36.1 nM, PMID:19738123):
- **Conservative (`fu` = 0.10):** `Cmax,u` ≈ 111 nM → 150× FLT3 `Kd`, 53× PDGFRα, 35× PDGFRβ, 2.8× NQO2.
- **Minimal binding (`fu` = 0.50–0.80):** `Cmax,u` ≈ 556–890 nM → 751–1,203× FLT3, 265–424× PDGFRα, 7.1–11.4× KIT, 14–22× NQO2.
- **ROCK2 ratio:** Unmeasured (N/A). Even if ROCK2 `IC50` were 100 nM–1 µM, matching `Cmax,u` forces >100–1,000× saturation of FLT3/PDGFRα/β and nears PDGFR-independent mitotic toxicity (4.6–8.4 µM). Selective low-dose ROCK2 engagement is mathematically unachievable.

## 5. Clinical Safety & Toxicity

| Trial / Regimen | `N` | Key / Drug-Linked AEs & SAEs | Notes |
|---|---|---|---|
| `NCT01657682` (R/R AML mono, 100 mg TID) | 56 | Nausea 78.6%, diarrhea 57.1%, vomiting 50.0%, fatigue 44.6%, peripheral edema 39.3%, pleural effusion 25.0% (SAE 10.7%), hypokalemia 21.4%, epistaxis 21.4%. SAEs (92.9%): GI hemorrhage 8.9% (+upper/gastric), pericardial effusion 5.4%, AF 3.6%, hypotension 7.1%. | 53/56 died (R/R AML) |
| `NCT01522469` (R/R AML mono, 200 mg/m²/d) | 13 | Vomiting 92.3% (SAE 23.1%), diarrhea 84.6%, nausea 84.6% (SAE 15.4%), fatigue 61.5%, edema 30.8%/face 23.1%, GI hemorrhage SAE 15.4%, pleural effusion SAE 15.4%, cardiac failure SAE 7.7%. | 13/13 died (R/R AML) |
| `NCT02400255` (post-HSCT maint. mono) | 30 | SAEs 46.7%: AKI 10.0%, syncope 6.7%, hypotension 6.7%, AF 3.3%. Other: nausea 60.0%, diarrhea 46.7%, vomiting 46.7%, thrombocytopenia 40.0%, ALT↑ 20.0%, rash 20.0%, edema 16.7%, creatinine↑ 16.7%, periorbital edema 10.0%. | Cleanest remission data (9/30 died) |
| `NCT01393912` (`PMC8717895`, DIPG/HGG) | 50 | DLTs: Gr4 neutropenia, Gr3 GGT/ALT/AST/amylase↑. Stratum A: vomiting 88%, nausea 78%, ALT↑ 69% (Gr3/4 ≤33%), AST↑ 69%, GGT↑ 63% (Gr3/4 ≤33%), proteinuria 59%, hypophosphatemia/hypoalbuminemia 59%, Gr3/4 lymphopenia 67–100%. | Focal RT (A); mono (B) |
| `NCT02283177` (`PMC11107896`, AML+7+3) | 44 | Diarrhea 65.9% (Gr3 18.2%), nausea 56.8%, vomiting 45.5%, edema 40.9%/periorbital 20.5%, AKI 27.3%, Alk Phos↑ 27.3%, ALT/AST↑ 25.0%, rash 38.6%. ECG (n=36): no QTcF >500 ms or ΔQTcF >60 ms. | 3 toxic D/C (bilirubin↑, GVHD/GI) |
| PMID:19738123 (Ph1 solid tumors) | 59 | DLTs: hematuria, GGT/ALT↑, insomnia, nausea/vomiting. | First-in-human |

- **hERG / QTc:** Quantitative hERG `IC50` unpublished; no QTcF >500 ms in `NCT02283177` (n=36), though Ph3 `ARO-021` cardiac safety remains pending (`PMC13804815`).
- **DILI / Hepatic:** Recurrent dose-limiting transaminitis/GGT/bilirubin elevations; Hy's law rate unpublished.
- **Black-box / Genotox / Repro:** No FDA label/black-box (unapproved). Carcinogenicity, chronic tox, Ames/micronucleus, and repro studies are unpublished; *inferred class risk*: PDGFRα/β blockade carries embryotoxicity/teratogenicity risk. DEREK flags `piperidin-4-amine` structural alarms (PMID:41246990).

## 6. Final Decision
**`REJECTED_CLINICAL_SAFETY`** for both clinical verdict and regimen fit. Prohibitive GI, hepatic, hematologic, renal, hemorrhagic, and fluid-retention toxicities—even in remission maintenance (`NCT02400255`)—alongside 100–1,000× FLT3/PDGFRα/β/NQO2 selectivity inversion, PDGFR-independent mitotic disruption (4.6–8.4 µM), extreme PK variability (CV 86–96%), CYP3A/PPI DDI, ABCB1-limited CSF entry (2.5%), and unapproved status rule out aging repurposing. *Discovery-only note:* the docked benzimidazole–quinoline–oxetane scaffold (`max_tanimoto` 0.2195) is only justifiable as an *in vitro* recombinant ROCK2/ROCK1 assay and *de novo* analoging seed removing class III RTK potency and the labile `piperidin-4-amine`.