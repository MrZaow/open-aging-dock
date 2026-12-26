<!-- task_key=red_team_audit:nnmt_BROAD_03045 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Tier 4 Red-Team Audit: Nitroxoline (`nnmt_BROAD_03045`) vs. NNMT (`CHEMBL2346486`)

**Verdict:** **`DOWNGRADE_RISK`** *(from `UNCERTAIN_NEEDS_DATA`)*
**ID:** Nitroxoline (`5-nitro-8-hydroxyquinoline`; `A-82`, `NSC-74947`, `APL-1202`) | `CHEMBL1454910` | CID `19910` | CAS `4008-48-4` | ATC `J01XX07` | InChIKey `RJIWZDNTCBHXAL-UHFFFAOYSA-N` | SMILES `O=[N+]([O-])c1ccc(O)c2ncccc12`
**Props:** MW `190.16` | HA `14` | aLogP `1.85` | TPSA `76.26 Å²` | HBD `1` / HBA `4` / RTB `1` | Ro5 `0` | QED `0.55` | Target: Human NNMT (`CHEMBL2346486`, UniProt `P40261`, 264 aa, EC `2.1.1.1`, PDBs `3ROD`/`5YJF`/`6PVE`)

## 1. Challenge to `prior_verdict`

The prior assessment (*"intermittent pulse only pending validation"*) missed five decisive red flags:

1. **Hidden withdrawal:** `CHEMBL1454910` carries **`withdrawn: true`** — **WHO Drug Warning `3992` (`CL12.pdf`), Ireland 1973** (`MONDO:0005129`): *cataracts developed in rats in prolonged dosage studies*. Still marketed in Germany/Eastern Europe for 5–10 d uUTIs, but chronic systemic longevity dosing directly hits this liability.
2. **ClinicalTrials.gov alias miss:** Querying `"nitroxoline"` returned `0`, missing **8 bladder cancer / PK trials** by Jiangsu Yahong Meditech / Asieris under **`APL-1202`** and ER formulation/prodrug **`APL-1501`**: `NCT04736394` (Ph3, n=800, `UNKNOWN`), `NCT04490993` (Ph3, n=359, `UNKNOWN`), `NCT04813107` (Ph1/2 MIBC, n=79, `UNKNOWN`), `NCT04498702` (Ph2, n=41, `COMPLETED`, 300–750 mg/12 wk), `NCT03672240` (Ph1/2, n=6, `COMPLETED`), `NCT04601766` (Ph1 ER PK, n=12, `COMPLETED`), `NCT06034015` (Ph1 SAD/MAD, n=48, `UNKNOWN`), and `NCT06435039` (Ph1, n=12, **`TERMINATED` 2025-01-31** for business/strategy reasons), plus China `CTR20131716` (`PMID:27123101`).
3. **Selectivity inversion:** ChEMBL records **48 human bioactivities ≤50 µM**, led by **MetAP2 (`55 nM`)**, **TDP1 (`398 nM`)**, **Prelamin-A/C splicing (`891 nM`)**, **BRD4 BD1 (`980 nM`)**, **HSP90α (`996 nM`)**, and **COX-2 (`Ki 1,000 nM`)**.
4. **Endothelial aging liability:** NNMT inhibition aids aged muscle stem cells (`PMID:30753815`), obesity/steatosis (`PMID:29155147`, `PMID:32389809`), skin fibrosis (`PMID:42716212`), and CAF immunity (`PMID:40702186`), **but endothelial NNMT protects vascular aging via LMNA–HSP (`PMID:43017801`, 2026)**. Combined with MetAP2-driven endothelial senescence (`PMID:21088277`), chronic dosing risks a *double vascular hit*.
5. **IP barrier:** Generic IR parent lacks composition-of-matter IP, while prodrug/ER fixes hit Asieris patents (`US12152048B2`, `WO2022028321A1`).

Even if confirmed active at `100 nM–1 µM` on NNMT, parent nitroxoline fails translational viability as a geroprotector.

## 2. Novelty, Binding Mode & SAR Benchmarks

- **Zero prior NNMT evidence:** `0` EuropePMC hits (`nitroxoline AND (NNMT OR "nicotinamide N-methyltransferase")`) and `0` ChEMBL records (`CHEMBL1454910` vs `CHEMBL2346486`; 282 drug acts, 298 NNMT IC50s).
- **Docking vs. inflation:** Contacts (`ALA168_A, ALA198_A, ALA247_A, ASN249_A, ASP167_A, ASP197_A, LEU164_A, SAH301_A, SER201_A, SER213_A`) map to the canonical nicotinamide pocket adjacent to `SAH301_A`, hitting UniProt `P40261` substrate residues **`ASP197`** and **`SER213`**. However, `consensus_kcal = -8.623` (`md_rmsd_mean_A = 1.427 Å`, `md_interaction_kcal = -19.74`) over **14 HA** gives `LE_dock ≈ 0.62 kcal/mol/HA` — classic docking inflation for a flat bicyclic nitroarene.

| Compound (`max_Tanimoto = 0.167` for nitroxoline) | NNMT Potency | Notes | Ref |
| :--- | :--- | :--- | :--- |
| `CHEMBL4867273` (macrocycle) | `IC50 = 0.15 nM` | Biochemical benchmark | `PMID:34267879` |
| `CHEMBL5194905` (non-nitro SM) | `IC50 = 1.1 nM` | Peptide-derived SM | `PMID:35904556` |
| `CHEMBL5189197` (alkene bisubstrate) | `IC50 = 3.7 nM` | SAM + NAM mimic | `PMID:34424711` |
| `CHEMBL5173204` (*p*-NO₂ bisubstrate) | `IC50 = 10.0 nM` | 4-NO₂ parallels NTX | `PMID:34424711` |
| `CHEMBL5220889` (azaindoline) | `IC50 = 12.0 nM` (K562) | **Oral in vivo probe** | `PMID:36288465` |
| Nitroxoline (`CHEMBL1454910`) | **Untested** | 14-HA; no SAM tether | This audit |

Electron-deficient nitroarenes can mimic nicotinamide (`CHEMBL5173204`), but sub-10 nM affinity relies on the adenosine-homocysteine cofactor tether (`PMID:34424711`).

## 3. Quantitative PK & Free-Concentration (`Cmax,u`) Math

Modern standardized human PK is **lacking** (`PMID:30184207`, Wijma 2018). Oral absorption is rapid/near-complete (German SmPC *Nitroxolin forte*: `Tmax 1–1.5 h`, **PPB ~10% → `fu ≈ 0.90`**, unverified by modern equilibrium dialysis), followed by **~99% hepatic Phase II glucuronidation/sulfation** (`PMC4262220`/`PMID:25427651`: after 250 mg PO, **~99%** of urinary drug is conjugates and **~1.0%** [1.0–1.7%] parent; `t1/2 ≈ 1.2–2 h`). Forstner (2018) reported urine unconjugated `0.1–5.4 mg/L` (`0.53–28.4 µM`) vs. conjugated `0.8–210.6 mg/L` (`4.2–1,107 µM` eq.). SmPC notes *"effective serum or tissue levels are generally not detected — except prostate."*

Calculations below use `MW = 190.16 g/mol` (`1 mg/L = 5.26 µM`) and `fu = 0.90`:

| `Cmax` Regime | `Cmax,tot` | `Cmax,u` | `/MetAP2` (`55 nM`) | `/BRD4` (`980 nM`) | `/hERG` (`28 µM`) | `/NNMT` (`1 µM` hyp.) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Modern LC-MS low (`5 µg/L`) | `26.3 nM` | **`23.7 nM`** | `0.43×` | `0.024×` | `0.0008×` (1,183×) | **`0.024×`** |
| Modern LC-MS (`10 µg/L`) | `52.6 nM` | **`47.3 nM`** | `0.86×` | `0.048×` | `0.0017×` (592×) | **`0.047×`** |
| Upper uncong. (`0.5 mg/L`) | `2.63 µM` | **`2.37 µM`** | **`43.0×`** | **`2.41×`** | `0.085×` (**11.8×**) | **`2.37×`** |
| Legacy UV/total (`5.5 mg/L`*) | `28.9 µM` | `26.0 µM` | `473×` | `26.6×` | **`0.93×` (1.08×)** | `26.0×` |
| Legacy upper (`9.5 mg/L`) | `50.0 µM` | `45.0 µM` | `817×` | `45.9×` | **`1.61×` (0.62×)** | `45.0×` |

*\*`PMID:30377287` (`PMC6212833`) cites ~5.6 mg/L (~30 µM) total plasma at 600–800 mg/d vs. B. mandrillaris (`IC50 ≈ 4.8 µM`). Low clinical AEs (`9.4%` vs `7.8%`, `PMID:25427651`) and absence of QT crisis indicate legacy 5.5–9.5 mg/L peaks co-measured inactive sulfate/glucuronide conjugates.*

**PK Catch-22:** Realistic `Cmax,u` (`24–47 nM`) gives <5% engagement of a µM NNMT hit; forcing `Cmax,u ≈ 2.4 µM` triggers **43× MetAP2**, **5.9× TDP1**, **2.4× BRD4/COX-2**, and drops hERG margin to **11.8×** (<30× threshold). Claims of NLRP3 inhibition (`PMID:40835597`, **80 µM = 15.2 mg/L**) are non-physiological. While uropathogens reactivate conjugates locally (`DOI:10.64898/2026.06.11.731531`), cytosolic NNMT lacks that prodrug cleavage.

## 4. Off-Targets, Structural Alerts, Safety & CNS

- **ChEMBL off-targets (`CHEMBL1454910`):** **MetAP2** (`CHEMBL3922`) `IC50 = 55.0 nM` (`54.8 nM`, 95% CI `22.6–132.8 nM`, `PMID:21088277`; `PMID:24376907`, `PMID:30939017`; >270× vs MetAP1 `>15 µM`); **TDP1** (`CHEMBL1075138`) `398.1 nM`; **Prelamin-A/C splicing** (`CHEMBL1293235`) `891.3 nM` (aging-assay confounder); **BRD4 BD1** (`CHEMBL1163125`) `980 nM` (`PMID:30529546`); **HSP90α** (`CHEMBL3880`) `996 nM`; **COX-2** (`CHEMBL230`) `Ki 1,000 nM` (`PMID:24088053`); **HUVEC** `1,900 nM` (senescence); **KDM4E** `2,818 nM`; **PDE4D** `3,200 nM` (`PMID:37468498`); **CSE** `6,000 nM` (`PMID:30562026`); **11 GPCRs** `4.9–9.3 µM` (`PMID:37468498`: HRH1, HTR2C, OPRD1, DRD3, DRD2, HTR3A, ADRA2C, CHRM3, CHRM1, ADRA2B, OPRK1); **hERG** (`CHEMBL240`) `AC50 = 28.0 µM` (`PMID:37468498`). **Cathepsin B (`CHEMBL4072`)** is *weak* in ChEMBL: mixed `Ki' = 39.5 µM`, `Ki = 154.4 µM`, exo `Ki = 271.8 µM` (`PMID:23252745`, `PMID:29503024`).
- **Alerts & chelation:** 3 ChEMBL alerts: Dundee #123 (`[N+](=O)[O-]`), #127 (nitro `O–N` bond resonance match), MLSMR #1047 (`Dye 16 (1)`). Aromatic nitro carries nitroreductase ROS/genotoxicity risk (not IARC/NTP/OSHA human carcinogen). Bidentate `N1,O8` chelator (`Mn²⁺>Mg²⁺>Ca²⁺`, `Cu²⁺`, `Fe²⁺/³⁺`; `PMID:7793877`, `PMID:36009974`, `PMID:42986893`); unlike clioquinol (SMON), **not a Zn²⁺ ionophore** (`PMID:21899946`), yet **Cu-ROS** causes cytotoxicity and assay artifacts.
- **Clinical/CNS/AMR:** Short-course uUTI tolerability is favorable (`PMID:25427651`, n=466; `PMID:37650911` NitroxWin, n=316, 96% good/very good). ProNitrox (`PMID:40719777`, n=360, 3–6 mo, rarely >2 yr) and GAE cases (`PMID:36573629`, `PMID:42342687`) suggest months-long tolerability in severe/recurrent infections, but **no formal chronic DILI or slit-lamp cataract data** exist. Qualitative CNS activity (`PMID:36573629`, glioma `PMID:25074541`) lacks human `Kp,uu,brain`. Chronic use risks **AMR** on an AWMF S3 reserve drug (100% *E. coli* susceptibility; `PMID:37650911`, `PMID:29111434`).

## 5. Risk Matrix

| Dimension | Finding | Severity | Evidence |
| :--- | :--- | :--- | :--- |
| **Target / Novelty** | Zero NNMT data; 14-HA nitroarene `LE_dock ≈ 0.62` inflation risk | **HIGH** | EuropePMC `0`; `CHEMBL1454910`; `PMID:34424711` |
| **Chronic Ocular Safety** | **Withdrawn Ireland (1973)**: rat cataracts on prolonged dosing | **CRITICAL** | ChEMBL Warning `3992`; `MONDO:0005129`; WHO `CL12.pdf` |
| **PK / `Cmax,u`** | ~99% Phase II conjugation; `t1/2 ~1.2–2 h`; `Cmax,u 24–47 nM` | **CRITICAL** | `PMID:30184207`; `PMC4262220`; Forstner 2018 |
| **Off-Target Selectivity** | **MetAP2 `55 nM`**, TDP1 `398 nM`, Prelamin-A `891 nM`, BRD4 `980 nM`, 11 GPCRs | **CRITICAL** | `PMID:21088277`; `PMID:30529546`; `PMID:37468498` |
| **NNMT Aging Biology** | Endothelial NNMT safeguards aging (`LMNA–HSP`); MetAP2 synergy | **HIGH** | `PMID:43017801` (2026); `PMID:21088277` |
| **Alerts / Chelation** | Aromatic nitro (3 alerts); `Cu/Fe/Mn/Mg` chelation & ROS artifacts | **HIGH** | `CHEMBL1454910`; `PMID:7793877`; `PMID:21899946` |
| **hERG / QT** | `AC50 = 28.0 µM` (>590× at `47 nM`; **11.8×** at `0.5 mg/L`) | **LOW–MOD** | `CHEMBL240`; `PMID:37468498` |
| **AMR Stewardship** | S3 reserve uUTI drug (100% *E. coli* susc.); resistance/dysbiosis risk | **HIGH** | `PMID:37650911`; `PMID:29111434`; `PMID:40719777` |
| **IP / FTO** | `APL-1501` ER/prodrug IP held by Asieris; `NCT06435039` terminated | **HIGH** | `US12152048B2`; `WO2022028321A1`; CT.gov `APL-1202` |
| **BBB / DILI Gaps** | Unmeasured human `Kp,uu,brain` and chronic hepatic/ocular rates | **MODERATE** | `PMID:36573629`; `PMID:25074541`; `PMID:40581150` |

## 6. Recommendation & Optional Falsification Gate

**Deprioritize nitroxoline (`BROAD_03045`)** for chronic or pulse geroprotective NNMT repurposing; prioritize non-nitro, selective oral NNMT probes (e.g., **`CHEMBL5220889`**, cellular `IC50 = 12 nM`, `PMID:36288465`). Only if evaluated strictly as a *de-novo fragment seed* (for `-NO₂` replacement and `8-OH` capping), run a minimal enzymatic gate: human NNMT (`P40261`) LC-MS MNA assay ± EDTA/metal controls plus MetAP2 (`CHEMBL3922`) & BRD4 (`CHEMBL1163125`) counter-screens; abort unless metal-independent NNMT `IC50 < 500 nM` (prior probability `<10%`).