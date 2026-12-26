<!-- task_key=red_team_audit:15pgdh_BROAD_02458 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Tier 4 Red-Team Audit — `lasmiditan` (`BROAD_02458`) × `15-PGDH` (`HPGD`)

**Candidate ID:** `15pgdh_BROAD_02458` | **Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`HPGD`, UniProt `P15428`, `CHEMBL1293255`) | **Chemotypes:** `CHEMBL3039520` (free base, CAS `439239-90-4`), `CHEMBL3039526` (hemisuccinate, CAS `439239-92-6`) | **Docking Score:** `-9.752 kcal/mol` (`md_verdict: null`) | **Prior Verdict:** `UNCERTAIN_NEEDS_DATA` | **Red-Team Verdict:** **`DOWNGRADE_RISK`**

---

## 1. Executive Verdict & Critique of Prior Assessment

`prior_verdict` (`UNCERTAIN_NEEDS_DATA`) **understates critical disqualifiers**. While prior review correctly confirmed 0 published 15-PGDH hits, good oral `%F` (55–66%), Schedule V status, 8 h driving restriction, and Reyvow discontinuation, independent multi-source auditing uncovers **five decisive downgrades** missed by the prior summary:

1. **Broad CNS Off-Target Polypharmacology Within `Cmax,u`:** Full scan of 1,948 ChEMBL entries reveals four previously unflagged PDSP hits (`CHEMBL5442175`, 2024) at **127–357 nM** — `5-HT1E`, `Sigma-2/TMEM97`, `DRD5`, and `OPRK1` — directly overlapping unbound plasma exposure at 200 mg (`317–385 nM`).
2. **Sub-10× In Vitro hERG Margin:** FDA NDA `211280` reports `hERG IC50 ≈ 3.1 µM`, yielding **`hERG IC50 / Cmax,u = 8.0–9.8×`** at 200 mg (well below the 30× threshold; mitigated clinically by a negative TQT at 400 mg, yet blocking dose escalation for any weak µM 15-PGDH potency).
3. **Brain Accumulation & Geriatric DDI Hazard:** Preclinical rat brain exposure is **~2.5–3× plasma**, amplifying central `5-HT1F`/`OPRK1` toxicity versus peripheral muscle/marrow 15-PGDH. FDA also flags **P-gp/BCRP inhibition** (in vitro DDI indices 25 and 16; clinical digoxin warning, `PMID:37566903`) and **−19 bpm mean max HR reduction** with propranolol (`NCT03270644`).
4. **Metabolic Ketone-Reduction Decoy Risk:** `66%` of an oral dose is excreted as inactive alcohol `S-M8` via **non-CYP ketone reduction** (AKRs, ADH, ALDH, MAO-A/B, FMO3, XO, CYP reductase explicitly excluded). Because 15-PGDH is an SDR enzyme (`SDR36C1`), docking may recognize a labile ketone substrate/decoy rather than a durable inhibitor.
5. **Commercial Dead End:** OpenFDA `drugsfda.json` (`NDA211280`) confirms **all three strengths (50/100/200 mg) are `Discontinued`**; pediatric Phase 3 trials (`NCT04396236`, `NCT04396574`) are `TERMINATED` ("strategic business decision"); core patent `US7,423,050` runs to **Feb 17, 2028**, with no generic.

**Regimen classification:** **`INTERMITTENT_PULSE_ONLY` (not viable for `CHRONIC_DAILY_CANDIDATE`)** — FDA explicitly caps safety evidence at **≤4 doses per 30 days** (Section 2). Direct repurposing of lasmiditan as a 15-PGDH longevity drug is **not translationally viable**.

---

## 2. Target Validation & Novelty Audit

- **Published 15-PGDH novelty:** Confirmed **0 hits** in EuropePMC for `lasmiditan AND ("15-PGDH" OR "HPGD" OR "hydroxyprostaglandin dehydrogenase" OR "PGDH")` and **0 records** across all **1,948** ChEMBL bioactivities (`CHEMBL3039520`, `CHEMBL3039526`) against `CHEMBL1293255` (`HPGD`) or any SDR/carbonyl reductase (`CBR1`, `HSD`).
- **Clinical landscape:** `35` lasmiditan trials on ClinicalTrials.gov (`22` Ph1, `3` Ph2, `7` Ph3, `3` NA; `30` completed, `2` terminated, `2` unknown, `1` recruiting) — exclusively migraine, PK/renal (`NCT03009162`), food effect (`NCT02233296`), propranolol DDI (`NCT03270644`), and abuse potential (`NCT03286218`). On the target side, `10` ClinicalTrials.gov records mention `15-PGDH` (mostly observational/nutraceutical; none test a direct small-molecule inhibitor for sarcopenia).
- **In vivo biology confounder:** 2025 studies (`PMID:40080391`, `PMID:41060776`) show lasmiditan induces **renal mitochondrial biogenesis and post-AKI vascular recovery strictly via `5-HT1F`** (lost in `Htr1f-/-` mice). Any un-controlled aging/repair readout in vivo will be confounded by `5-HT1F` agonism.
- **Target-class safety (`15-PGDH`):** While transient 15-PGDH blockade drives hematopoietic/tissue regeneration (`PMID:26068857`, `SW033291`) and aged muscle rejuvenation (`PMID:33303683`), `HPGD` is an established **GI tumor suppressor antagonizing COX-2/`PGE2`** (`PMID:15574495`). Chronic systemic suppression raises neoplastic risk, independently favoring pulse or localized regimens (`PMID:43176735`).

---

## 3. Chemistry, Structural SAR & Docking Red Flags

| Property | Lasmiditan (`CHEMBL3039520`) | `SW033291` (`CHEMBL4061483`) | Audit Note |
| :--- | :--- | :--- | :--- |
| **SMILES** | `CN1CCC(C(=O)c2cccc(NC(=O)c3c(F)cc(F)cc3F)n2)CC1` | `CCCC[S+]([O-])c1sc2nc(-c3cccs3)cc(-c3ccccc3)c2c1N` | Unrelated scaffolds |
| **Formula / MW** | `C19H18F3N3O2` / `377.37 Da` | `412.61 Da` | Both Ro5-compliant |
| **aLogP / PSA** | `3.28` / `62.30 Å²` | `6.18` / `61.97 Å²` | Lasmiditan less lipophilic |
| **HBD / HBA / RTB** | `1` / `4` / `4` (`QED 0.83`) | n/d in excerpt | Basic tertiary amine (pKa~8) |
| **15-PGDH Potency** | **None measured** (`-9.752 kcal/mol` rigid dock) | **`Ki,app = 0.1 nM`** (`PMID:26068857`) | ≥10⁴× potency gap risk |
| **Human PDBs (`P15428`)** | None | Ref chemotypes: `2GDZ` (1.65 Å), `8CVN` (2.4 Å), `8CWL` (2.9 Å), `8FD8` (3.3 Å), `9PFL` (1.65 Å), `9PFM` (1.88 Å) | No MD (`md_verdict: null`) |

- **Docking-promiscuity warning:** `PMID:40817596` (2025) independently ranked lasmiditan as a top docking hit among 2,200 FDA drugs against Alzheimer's transcriptional regulators — a classic signature of a compact, fluorinated bis-aryl-amide/piperidine binder returning favorable empirical scores across hydrophobic pockets without target validation.
- **Ketone-reduction mechanistic insight:** Lasmiditan's central `pyridinyl-C(=O)-piperidine` ketone is the exact site reduced to inactive `S-M8` (`66%` of urinary recovery; FDA label Section 12.3). Without kinetic assays measuring `NAD+/NADH` turnover, one cannot distinguish true inhibition from reversible SDR-pocket substrate competition or turnover to `S-M8`.

---

## 4. Human Clinical PK, BBB & Free-Concentration Window Math

**FDA NDA `211280` / EPAR PK Parameters:** `%F = 55–66%` (PopPK `50–58%`); `Tmax = 1.8 h` (high-fat meal: `+1 h`, `Cmax +22%`, `AUC +19%`); `fb = 55–60%` → **`fu = 0.40–0.45`** (concentration-independent 15–500 ng/mL); `t1/2 = 5.7 h` (no accumulation QD); `CL/F ≈ 114 L/h`; `Vd/F ≈ 558–780 L`; urinary unchanged **`~3%`**; `S-M8` **`~66%`** (plus minor inactive `M7`, `M18`); elderly ≥65 y: `AUC +26%`, `Cmax +21%`; **severe hepatic impairment (Child-Pugh C): not recommended**.

Using `MW = 377.37 g/mol` and `fu = 0.40–0.45`:
$$C_{\max,u}\text{ (nM)} = \frac{C_{\max,\text{tot}}\text{ (ng/mL)}}{377.37}\times 1000 \times f_u$$

| Oral Dose | `Cmax,tot` (ng/mL) | `Cmax,tot` (nM) | `Cmax,u` (nM) | `Cmax,u / Ki(5-HT1F=2.21 nM)` | `hERG IC50 (3.1 µM) / Cmax,u` |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **50 mg** *(est. ~1/4.8× of 200 mg)* | `~67` | `~178` | **`71–80`** | `32–36×` | `38.8–43.7×` |
| **100 mg** *(clinical range)* | `132–140` | `350–371` | **`140–167`** | `63–76×` | `18.6–22.1×` |
| **200 mg** *(MRHD; >proportional)* | `299–323` | `792–856` | **`317–385`** | **`143–174×`** | **`8.0–9.8×` (RED FLAG)** |
| **400 mg** *(TQT supratherapeutic)* | `~622` | `~1,648` | **`659–742`** | `298–336×` | **`4.2–4.7×` (TQT neg)** |

*(Greater-than-dose-proportional scaling noted across 50→200 mg: ~4.8× `Cmax` for 4× dose; `AUC0-last`: ~831 ng·h/mL at 100 mg, ~1,760 ng·h/mL at 200 mg. Unbound exposure bands match prior `140–356 nM`.)*

### Selectivity & Target-Engagement Gap (at 200 mg, `Cmax,u = 317–385 nM`)

| Target (ChEMBL / Source) | `Ki` or `IC50` (nM) | `Cmax,u / Affinity` | Ratio vs `5-HT1F` | Translational Consequence |
| :--- | :---: | :---: | :---: | :--- |
| **`5-HT1F` (`CHEMBL1805`, `PMID:20855361`)** | **`Ki = 2.21`** *(agonist `IC50 = 87.8`)* | **`143–174×`** | `1×` | Near-total CNS saturation; drives sedation/driving ban |
| **`5-HT1E` (`CHEMBL2182`, `CHEMBL5442175`)** | **`Ki = 126.9`** | **`2.5–3.0×`** | `57×` | High receptor occupancy; uncharacterized CNS risk |
| **`Sigma-2/TMEM97` (`CHEMBL4105907`)** | **`Ki = 184.1`** | **`1.7–2.1×`** | `83×` | Significant binding; modulates lipid/CNS pathways |
| **`DRD5` (`CHEMBL1850`)** | **`Ki = 252.7`** | **`1.3–1.5×`** | `114×` | Dopaminergic off-target near `Cmax,u` |
| **`OPRK1` κ-opioid (`CHEMBL237`)** | **`Ki = 356.6`** | **`0.9–1.1×`** | `161×` | Consistent with euphoria/hallucinations (~1% Ph3) |
| **`CHRM5` (`CHEMBL2035`) / `5-HT1D` (`CHEMBL1983`)** | `632.1` / `869.4` *(`1,357` lit.)* | `0.4–0.6×` | `286–393×` | Minor; `5-HT1B Ki = 1,043 nM` (no vasoconstriction) |
| **`SIGMAR1` / `5-HT7`** | `3,133` / `5,407` | `<0.13×` | `>1,400×` | Negligible at therapeutic exposure |
| **Hypothetical `15-PGDH` hit (optimistic)** | **`100–1,000` (unmeasured)** | **`0.3–3.8×`** | **`45–450×` inverted** | **Zero window** vs `5-HT1F` (or vs `hERG` if pushed higher) |

Even assuming an optimistic `IC50 = 100 nM` against 15-PGDH, `5-HT1F` is **45× more potent**. At realistic unoptimized `1–10 µM` potency, `Cmax,u / IC50` collapses to **`0.03–0.38×`** while central `5-HT1F` (`Kp,brain ~2.5–3×` plasma) is >450–4,500× overdosed.

---

## 5. Safety, Organ Toxicity & Polypharmacy Assessment

- **CNS / Driving / Abuse Liability:** Dizziness, fatigue, paresthesia, sedation ≥5% (FDA 6.1). Simulated driving impairment (SDLP > 0.05% BAC) at 90 min for **all doses (50/100/200 mg)**; residual sleepiness at 8 h (FDA 5.1, 14.2). **DEA Schedule V (Code 2790)**; HAP (`NCT03286218`, `n=58`) showed **43–49% euphoric mood** at 200–400 mg (similar to alprazolam 2 mg C-IV) and higher "drug liking" vs placebo; ~1% hallucinations/euphoria in Ph2/3.
- **Cardiovascular:** No vasoconstriction (`5-HT1B/1D` selective, `PMID:20855361`). **In vitro `hERG IC50 ≈ 3.1 µM`** (`8.0–9.8× Cmax,u` at 200 mg), but **clinical TQT negative** at 400 mg (2× MRHD; FDA 12.2). However, **bradycardia** occurs (−10 bpm mean max at 200 mg vs −5 bpm placebo; **−19 bpm with propranolol**, FDA 7.3) — high fall/syncope risk in elderly sarcopenia cohorts.
- **Serotonin Syndrome & DDIs:** Reported **even as monotherapy** (FDA 5.3). P-gp/BCRP efflux inhibition (in vitro DDI indices **25** and **16**, >10 cutoff; clinical rosuvastatin/dabigatran DDI `PMID:37566903`); FDA advises avoiding narrow-TI P-gp substrates (e.g., digoxin, Section 7.4).
- **DILI / Genotox / Carcinogenicity / Repro:** **Favorable systemic tox** — low DILI concern; negative Ames/chromosomal aberration/micronucleus; negative 26-wk TgRasH2 mouse and 2-yr rat carcinogenicity (up to 15× human AUC); no fertility impairment (26× AUC). **Rabbit embryofetal toxicity** at < human AUC (FDA 8.1).

---

## 6. Commercial Access, IP & Research Supply

- **Regulatory/Market Status:** **Discontinued globally** — OpenFDA `NDA211280` lists `EQ 50MG`, `EQ 100MG`, and `EQ 200MG BASE` as **`Discontinued`** (Eli Lilly ceased manufacturing Dec 2025; U.S. stock wound down mid-2026; business decision, not safety withdrawal).
- **Patents & Generics:** Core patent **`US7,423,050`** expires **Feb 17, 2028**; **no FDA-approved generic** exists.
- **Lab Vendor Access:** Restricted/controlled reference standard (`Schedule V` in US). Available as research material via **Cayman Chemical** (`Item No. 28369`, ≥98%, free base `439239-90-4`) and **LGC/TRC** (`TRC-L357010`, 10 mg / 100 mg packs); pricing requires institutional/controlled-substance login.

---

## 7. Red-Team Risk Matrix

| Dimension | Finding | Severity | Evidence |
| :--- | :--- | :---: | :--- |
| **Target Validation** | Zero biochemical `IC50`/`Ki`, zero MD data; docking-promiscuity hit across unrelated targets | **CRITICAL** | 0 EuropePMC / 0 of 1,948 ChEMBL hits; `PMID:40817596` |
| **On-Target Selectivity** | `5-HT1F Ki = 2.21 nM` → `Cmax,u/Ki = 143–174×` at 200 mg; 45–4,500× wrong-way ratio vs putative 15-PGDH hit | **CRITICAL** | `CHEMBL5108009`, `PMID:20855361`, FDA NDA `211280` |
| **Off-Target PDSP Panel** | 4 unflagged hits within/near `Cmax,u`: `5-HT1E` (127 nM), `TMEM97` (184 nM), `DRD5` (253 nM), `OPRK1` (357 nM) | **HIGH** | `CHEMBL5442175` (DOI `10.6019/CHEMBL5442175`) |
| **CNS / Driving / Abuse** | `Kp,brain ~2.5–3×` plasma; 8 h driving ban; Schedule V (43–49% euphoria in HAP); hallucinations (~1%); ≤4 doses/30 d | **CRITICAL** | FDA Sections 2, 5.1, 9, 14.2; `NCT03286218`; FR `2020-01957` |
| **hERG / Cardiovascular** | In vitro `hERG IC50 = 3.1 µM` (`8.0–9.8×` margin at 200 mg); TQT negative at 400 mg; bradycardia −19 bpm w/ propranolol | **HIGH** | FDA NDA `211280` pharm review; Sections 7.3, 12.2; `NCT03270644` |
| **DDI / Elderly Fit** | P-gp (`25`) & BCRP (`16`) inhibition >10 cutoff; avoid digoxin; monotherapy serotonin syndrome | **HIGH** | `PMID:37566903`; FDA Sections 5.3, 7.2, 7.4 |
| **Metabolic Decoy Risk** | `66%` non-CYP ketone reduction to inactive `S-M8` (AKRs/ADH excluded); may act as SDR substrate rather than inhibitor | **MEDIUM-HIGH** | FDA Section 12.3 |
| **Target-Class Oncology** | `15-PGDH` (`HPGD`) is a GI tumor suppressor antagonizing COX-2/`PGE2`; chronic blockade carries neoplasia risk | **MEDIUM** | `PMID:15574495`; `PMID:43176735` |
| **Commercial / Access** | All 3 Reyvow strengths `Discontinued`; no generic; `US7,423,050` to Feb 2028; Schedule V controlled sourcing | **HIGH** | OpenFDA `NDA211280`; `NCT04396236`/`NCT04396574` |
| **Oral PK / DILI / Genotox** | `%F = 55–66%`, `fu = 0.40–0.45`, `t1/2 = 5.7 h`, low DILI, neg genotox/carcinogenicity | **LOW (Favorable)** | FDA Sections 12.3, 13.1 |

---

## 8. Actionable Conclusion & Salvage Gate

- **Repurposing verdict: `DOWNGRADE_RISK`.** Do **not** advance lasmiditan into aging or in vivo 15-PGDH efficacy studies — commercial discontinuation, Schedule V CNS toxicity, >100× wrong-way `5-HT1F` potency, newly identified PDSP promiscuity (`5-HT1E`, `TMEM97`, `DRD5`, `OPRK1`), geriatric P-gp/β-blocker DDIs, and `hERG` <10× in vitro margin decisively eliminate direct drug repurposing. Prioritize validated, non-CNS picomolar chemotypes (`SW033291` / `8CVN` / `8CWL` / `9PFL`–`9PFM` series) instead.
- **Optional low-cost scaffold check (only if archiving the hit):** Run a recombinant human `15-PGDH` (`P15428`) NAD+/PGE2 spectrophotometric assay ± `NADH` product detection on **both** lasmiditan (`439239-90-4`) and **`S-M8`** at 1 µM / 10 µM (positive control: `SW033291`). Any genuine `<1 µM` hit lacking turnover to `S-M8` should undergo **de novo peripheralization** (eliminating `5-HT1F`, `OPRK1`, `hERG`, and BBB penetration); otherwise discard permanently. Any future in vivo study must include a **`5-HT1F` antagonist / `Htr1f-/-` control** (`PMID:41060776`).

**Verified References:** `PMID:20855361`, `PMID:35939391`, `PMID:34419891`, `PMID:34239069`, `PMID:33287305`, `PMID:37426628`, `PMID:37566903`, `PMID:40817596`, `PMID:40080391`, `PMID:41060776`, `PMID:26068857`, `PMID:33303683`, `PMID:15574495`, `PMID:43176735`; `CHEMBL3039520`, `CHEMBL3039526`, `CHEMBL1293255`, `CHEMBL4061483`, `CHEMBL5108009`, `CHEMBL4828744`, `CHEMBL5442175` (DOI `10.6019/CHEMBL5442175`); `UniProt P15428`; PDB `2GDZ`, `8CVN`, `8CWL`, `8FD8`, `9PFL`, `9PFM`; FDA `NDA211280` (label `20260108`); `US7,423,050`; `NCT03286218`, `NCT03270644`, `NCT04396236`, `NCT04396574`.