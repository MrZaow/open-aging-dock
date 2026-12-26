<!-- task_key=red_team_audit:maob_CHEMBL5314549 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=@MrZaow (gemini-pro) -->

# Tier 4 Red-Team Audit: Vamagloxistat (`CHEMBL5314549`) vs. MAO-B (`CHEMBL2039`)

## 1. Verdict & Challenge to `prior_verdict`

**Verdict: `NEEDS_COUNTER_SCREEN`** *(with **CRITICAL CNS/BBB downgrade flag** if unmodified brain exposure is required).*

The prior verdict (`UNCERTAIN_NEEDS_DATA`) rightly noted missing MAO-B `IC50`/`Ki` and human `Cmax`/`%F`, **but missed four decision-critical facts**:
1. **`NCT04876924` top-line data exist:** ClinicalTrials.gov shows `hasResults: false` (`lastUpdate: 2022-03-21`), yet BridgeBio/Cantero announced Phase 1 results on **27 Jun 2022** (GlobeNewswire; ESPN 2022, `PMC9219361`) and preclinical data in *Nephrol Dial Transplant* (`MO040`, `10.1093/ndt/gfac062.040`). No acute safety disqualifier appeared up to `3,000 mg` SD.
2. **Chronic on-target `HAO1` blockade is benign:** A healthy human `HAO1` homozygous knockout (`PMID:32207686`) and 54-month lumasiran OLE (`PMID:40982237`) de-risk sustained hepatic glycolate oxidase inhibition.
3. **Carboxylic acids can potently inhibit MAO-B:** ChEMBL mining shows **10/371 (2.7%)** potent (`<=100 nM`) unique `CHEMBL2039` hits contain a COOH, including reversible, selective chromone-3-carboxylic acids down to `IC50 = 2.8 nM` (`CHEMBL2062871`, `PMID:22850212`). Docking (`-12.073 kcal/mol`) cannot be dismissed *a priori*, though carboxylate desolvation penalties make it unreliable without wet-lab testing.
4. **Hidden translational/IP risks:** The strongly acidic `1H-1,2,3-triazole-4-COOH` confers **severe BBB exclusion/efflux risk** (`Kp,uu,brain << 0.1`), probable high PPB (`fu` ~`0.005–0.05`), undisclosed `Cmax`/`AUC`/`%F`, dense patenting (`WO2020/010309`, `WO2023/064257`), and a **>4-year post-Phase 1 stall** (zero Phase 2/3 trials vs. ChEMBL `max_phase: 2.0`).

## 2. Novelty, ChEMBL SAR & Structural Plausibility

- **PubMed / EuropePMC:** Exact PubMed queries give **0 hits** for `vamagloxistat`, `BBP-711`, and `ORF-229`. EuropePMC gives **0 MAO-B links** and **1 hit** for `vamagloxistat` (`PMID:42582698`, `PMC13458456`, *Chem Sci* 2026, `10.1039/d6sc04959a`), discussing its non-TFA-forming **3,3-difluorocyclobutyl** group. Disease context appears in `MO040`, `PMC9219361`, and reviews (`PMID:35779234`, `PMID:38632353`, `PMID:39534212`).
- **Identity & metadata:** `CHEMBL5314549` (`DIQJDWGODFNEHC-UHFFFAOYSA-N`; CAS `2408241-62-1` acid / `2667602-26-6` Na salt; `C19H15F2N3O3`; `5-[[4'-(3,3-difluorocyclobutyl)[1,1'-biphenyl]-4-yl]oxy]-1H-1,2,3-triazole-4-carboxylic acid`). ChEMBL lists `max_phase: 2.0` and `oral: false`—**inconsistent** with ClinicalTrials.gov (`NCT04876924`: `PHASE1`, oral suspension; no P2/3 trials).
- **ChEMBL activity & analogs:**
  - `CHEMBL5314549`: **0** activity/mechanism records.
  - `5-oxy-1H-1,2,3-triazole-4-COOH` (`O=C(O)c1nn[nH]c1O`): **158 compounds** → **435** `CHEMBL4229` (HAO1) records, **11** LDHA (`CHEMBL4835`/`4879426`/`6071`), **0** MAO-B (`CHEMBL2039`), **0** MAO-A, **0** hERG.
  - `5-thio-1H-1,2,3-triazole-4-COOH` (`O=C(O)c1nn[nH]c1S`): **15 compounds** → **38** HAO1, **6** LDHA, **0** MAO-B/MAO-A/hERG.
  - Top 11 analogs (50–51.9% similarity; `CHEMBL5729440` = `US-11504367-B2`, OxaluRx Inc., 2022) hit HAO1 at `IC50 = 1.0–90.0 nM` (`CHEMBL6006430`: `1.0 nM`; `CHEMBL5955937`: `7.0 nM`; `CHEMBL6062238`: `9.0 nM`; `CHEMBL6040020`: `90.0 nM`). Zero overlap between 170 sampled `CHEMBL4229` ligands (of 368 `IC50`/`Ki` records) and `CHEMBL2039`.
- **Target-family mismatch vs. docking:** `HAO1` (`Q9UJM8`, EC `1.1.3.15`, `PDB:2RDT`, 1.95 Å, `PMID:18215067`) is a **non-covalent FMN** peroxisomal α-hydroxyacid oxidase; `MAO-B` (`P27338`, EC `1.4.3.21`, `PDB:2V5Z`, 1.6 Å, `PMID:17915852`) is a **covalent FAD** (`FAD600_A`) mitochondrial amine oxidase (`PMID:19651103`). Both bind extended amphiphiles (`CDST` vs. safinamide). The lipophilic `4'-(3,3-difluorocyclobutyl)biphenyl-4-yloxy` tail fits MAO-B's entrance cavity (`PHE103_A`, `LEU164_A`, `PHE168_A`, `LEU171_A`, `ILE198_A`, `ILE199_A`, `ILE316_A`), while docking/MD (`1.224 Å`, `-40.83 kcal/mol`) risks over-scoring anionic contacts near `CYS172_A`, `GLN206_A`, and `FAD600_A` by omitting aqueous carboxylate **desolvation penalty** (`+15–30 kcal/mol`). Yet **10/371 potent (`<=100 nM`, top-500 of 1,599) `CHEMBL2039` hits** bear COOH—e.g. `CHEMBL2062871` (`2.8 nM`, `PMID:22850212`), `CHEMBL315361` (`48.0 nM`, `PMID:20382016`), `CHEMBL83294` (`17.38 nM`, `PMID:23517722`), `CHEMBL122279` (`17.38 nM`, `CHEMBL1137934`). Notably, chromone-3-COOH is potent whereas chromone-2-COOH is inactive (`PMID:20382016`), consistent with intramolecular H-bond masking (C3-COOH···C4=O); vamagloxistat's `4-COOH` flanks `N3` and `5-O`, giving partial analogous stabilization, though its `1H`-triazole `NH` adds polarity.

## 3. PK Benchmark, BBB Math & Free-Concentration Feasibility

| Compound (`ChEMBL`) | Phase | MW | ALogP | TPSA (Å²) | HBD/HBA | Ion State (pH 7.4) | Oral `%F` | PPB (`fu`) | `Cmax` (`Cmax,u`) | MAO-B `IC50`/`Ki` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Vamagloxistat** (`CHEMBL5314549`) | P1 | 371.34 | 4.47 | **88.10** | 2/4 | **>99.96% anion** | NR | NR | NR (`Tmax 2.5 h`, `t1/2 26 h`) | **Unknown** *(HAO1 `15.4 nM`, `KD 6.31 nM`)* |
| **Safinamide** (`CHEMBL396778`) | P4 | 302.35 | 2.37 | 64.35 | 2/3 | Neutral/weak base | ~95% | 88–90% (`0.10–0.12`) | ~300–320 ng/mL (`~113 nM`) | `IC50 5.2–112 nM`; `Ki 5.4–450 nM` |
| **Rasagiline** (`CHEMBL887`) | P4 | 171.24 | 1.90 | 12.03 | 1/1 | Neutral/weak base | ~36% | 88–94% (`0.06–0.12`) | 5.9–8.5 ng/mL (`~3.8 nM`) | `IC50 4.4–69 nM` *(irrev.)* |
| **Selegiline** (`CHEMBL972`) | P4 | 187.29 | 2.18 | 3.24 | 0/1 | Weak base | ~4–10% PO | 85–90% (`0.10–0.15`) | 1.12 ng/mL PO (ODT 3.3–4.5) | `IC50 7.0–48 nM` *(irrev.)* |
| **Sembragiline** (`CHEMBL3707394`) | P2 | 342.37 | 2.65 | 58.64 | 1/3 | Neutral | NR | NR | NR | `IC50 5.9–16.0 nM` |

*NR = not reported. Safinamide `Cmax,u` at 310 ng/mL, `fu=0.11`; rasagiline at 7.2 ng/mL, `fu=0.09` (irreversible inhibition decouples duration from `Cmax,u`).*

**Henderson–Hasselbalch (pH 7.4, ALogP `4.47`) & `CNS MPO` Blind Spot:**

| Assumed pKa | % Ionized | Neutral % | Est. `logD7.4` | BBB / Efflux Expectation |
| :---: | :---: | :---: | :---: | :--- |
| 2.5 | 99.9987% | 0.0013% | **-0.43** | Poor passive flux; OATP/MRP/BCRP risk |
| 3.0 | 99.9960% | 0.0040% | **+0.07** | Negligible CNS; hepatic-directed |
| 3.5 | 99.9874% | 0.0126% | **+0.57** | Efflux-dominated (`Kp,uu,brain << 0.1`) |
| 4.0 | 99.9602% | 0.0398% | **+1.07** | Still >99.9% monoanionic |

> **CNS MPO trap:** Nominal Pfizer CNS MPO = **~4.69/6.0** (`MW 0.92`, `cLogP 0.27`, `cLogD7.4 1.00`, `TPSA 1.00`, `HBD 0.50`, `basic pKa 1.00`)—a known blind spot because Wager's rule ignores acidic `pKa < 4`. Unlike approved neutral/basic MAO-B drugs, anionic biphenyl acids are prone to **BCRP (`ABCG2`)/MRP/OAT** BBB efflux and hepatic uptake (`OATP`).

**Required Total Plasma `Cmax` (µg/mL) for 80% Reversible Occupancy (`Cmax,u >= 4×IC50`, MW `371.34`, `1 µg/mL = 2,693 nM`):**

| MAO-B `IC50` | `fu = 0.01` / `0.05` Periph. (`Kp,uu=1`) | `fu = 0.01` / `0.05` CNS (`Kp,uu=0.05`) | Assessment |
| :---: | :---: | :---: | :--- |
| 50 nM | 7.43 / **1.49 µg/mL** | 148.5 / 29.7 µg/mL | Periph. viable; **CNS infeasible** |
| 200 nM | 29.7 / 5.94 µg/mL | 594.1 / 118.8 µg/mL | Periph. borderline; **CNS dead** |
| 1,000 nM | 148.5 / 29.7 µg/mL | 2,971 / 594.1 µg/mL | Unachievable safely |
| 5,000 nM | 742.7 / 148.5 µg/mL | 14,854 / 2,971 µg/mL | Non-starter |

At any dose achieving `Cmax,u >= 200 nM`, hepatic `HAO1` (`IC50 = 15.4 nM`, `KD = 6.31 nM`) will be **>92–99% saturated**.

## 4. Safety, Formulation & IP/FTO

- **Phase 1 (`NCT04876924`, `2021-04-29`→`2022-02-27`, `n=92`):** Oral suspension SAD `40–3,000 mg`, MAD `75–1,000 mg`; `Tmax ~2.5 h`, `t1/2 ~26 h` (QD-compatible); **10–15× plasma glycolate** (near-complete GO blockade); mild–moderate TEAEs `15–34%`; no clinically significant lab/ECG/vital sign flags (BridgeBio, 27 Jun 2022). *Gap:* 20-day window; exact `Cmax`/`AUC`/QTc undisclosed.
- **Chronic `HAO1` pharmacology — benign:** Lifelong `HAO1` null `p.Leu333SerfsTer4` (<2% activity; `PMID:32207686`, `10.7554/elife.54363`) causes `12× ULN` plasma / `6× ULN` urine glycolate with healthy phenotype (*caveat:* 18 metabolites `>5 SD`). Lumasiran (`NCT03350451`, 54 mo OLE, `n=20`, `PMID:40982237`; ILLUMINATE-A 12 mo, `PMID:35257062`) showed **0 treatment-related serious AEs**, mild transient ALT `<3× ULN`.
- **Chemotype / off-target risks:** (a) **MAO-A selectivity unmeasured** (tyramine/serotonin risk); (b) **Acyl glucuronide / DILI**—heteroaromatic `1,2,3-triazole-4-COOH` differs electronically from aliphatic NSAIDs, yet MetID/GSH-trapping, `BSEP`, and `OATP1B1/1B3` remain untested; (c) **hERG/QT**—anion mitigates amine-driven hERG risk, but ALogP `4.47` merits patch testing; (d) `MO040` reports `<10%` off-target inhibition at `10 µM` vs DAAO/DHODH/LDHA (*Agxt−/−* hepatocyte `IC50 24.2/42.9 nM`, mouse urinary oxalate `-60%`).
- **Formulation & redesign:** Oral suspension implies poor acid solubility (Na salt `2667602-26-6` mitigates). If MAO-B `IC50 <= 100 nM` holds without CNS exposure, pivot to **peripheral MAO-B** niches, **ester/amide prodrugs**, or neutral `5-aryloxy` azole bioisosteres (cf. 2-substituted 5-aryltetrazoles, `IC50 ~2 nM`, `PMID:7490728`).
- **IP / FTO:** Covered by **`WO2020/010309`** (Orfan), **`WO2021/142155`** (process), **`WO2023/064257`** (`PCT/US2022/046253`, Cantero/BridgeBio), plus adjacent **`US-11504367-B2`** (OxaluRx). The **>4-yr post-P1 gap** suggests pause/reprioritization or undisclosed PK/CMC friction.

## 5. Risk Matrix

| Dimension | Finding | Severity | Evidence |
| :--- | :--- | :---: | :--- |
| **MAO-B Potency** | Zero wet-lab `IC50`/`Ki` across drug & 158 analogs; MD omits desolvation | **HIGH** | `CHEMBL5314549` (0 acts); acidic precedent `CHEMBL2062871` (`2.8 nM`, `PMID:22850212`) |
| **BBB / CNS Access** | >99.96% anion (`logD7.4 -0.4 to +1.1`); likely BCRP/MRP/OAT efflux; MPO blind spot | **CRITICAL (CNS) / LOW (Periph.)** | Henderson–Hasselbalch; FDA labels (non-acidic MAO-B drugs, TPSA 3–64 Å²) |
| **Free Exposure** | `Cmax`, `AUC`, `%F`, `fu` undisclosed; high PPB likely (`Cmax,u << IC50`) | **HIGH** | `NCT04876924` `hasResults: false`; PK math (`7.4 µg/mL` at `50 nM, fu=0.01`) |
| **Selectivity / hERG** | MAO-A, hERG, CYP, OATP1B1/1B3, BSEP unreported | **MEDIUM–HIGH** | `MO040` omits MAO-A/B (`<10%` vs DAAO/DHODH/LDHA at `10 µM`) |
| **`HAO1` On-Target** | >92–99% saturated at target doses, **but chronically benign** | **LOW** | `PMID:32207686` (human KO); `PMID:40982237` (54-mo lumasiran, 0 trt SAEs) |
| **DILI / Glucuronide** | Theoretical COOH acyl-glucuronide/DILI risk; 20-d P1 too short | **MEDIUM** | `NCT04876924` (20-d); no public MetID/GSH data |
| **Clinical & FTO** | >4-yr P1→P2 stall; dense patents; ChEMBL `max_phase: 2.0` mismatch | **MEDIUM–HIGH** | ClinicalTrials.gov; `WO2020/010309`, `WO2023/064257`, `US-11504367-B2` |

## 6. Decisive Go / No-Go Counter-Screen

1. **Gate 1 (Binding/Selectivity):** Recombinant human **MAO-B / MAO-A** 10-pt `IC50` (± pre-incubation for FAD reversibility; safinamide control). **Go:** `hMAO-B IC50 <= 100 nM` & `MAO-A/B SI >= 30×`. **Abort (`DOWNGRADE_RISK`):** `>1 µM`.
2. **Gate 2 (ADME/Safety):** Human PPB (`fu`), **MDCK-MDR1/BCRP** ± efflux inhibitors, hepatocyte MetID (acyl glucuronide/GSH), **hERG** patch, and `OATP1B1/1B3`/`BSEP`.
3. **Gate 3 (PK/Compartment):** Obtain `NCT04876924` CSR (`Cmax`/`AUC`/`%F`) or run rodent PO PK (`Na` salt vs suspension) with **unbound plasma & `Kp,uu,brain`**. If `IC50 <= 100 nM` and `Kp,uu < 0.05`, restrict to **peripheral MAO-B** or redesign via prodrug/neutral bioisostere (`PMID:7490728`).