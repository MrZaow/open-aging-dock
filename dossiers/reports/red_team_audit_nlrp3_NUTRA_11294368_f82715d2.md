<!-- task_key=red_team_audit:nlrp3_NUTRA_11294368 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# OpenAgingLab Tier 4 Red-Team Audit — Withanolide A (`nlrp3_NUTRA_11294368`)

## 1. Executive Verdict: **`DOWNGRADE_RISK`** (Prior: `UNCERTAIN_NEEDS_DATA`)

The prior assessment (`UNCERTAIN_NEEDS_DATA`, `INTERMITTENT_PULSE_ONLY`) significantly **understates** four disqualifying or severely degrading liabilities identified in this audit:

1. **Human PK is no longer "unverified" — it fails free-concentration potency by 2–5 orders of magnitude.** Four independent human PK studies (`PMID:38122911`, `PMID:39963957`, `PMID:40792075`, `PMID:40748423`) place oral withanolide A (`WA`) `Cmax,total` at **`2.56–4.70 ng/mL` (`5.44–9.99 nM`)** even after a supraphysiologic **`185 mg`** total-withanolide dose. Accounting for confirmed high plasma protein binding (`PMID:30284738`, `PMID:30403672`), estimated human **`Cmax,u` is `~0.11–1.00 nM`**.
2. **The "pathway precedent via withaferin A" breaks down chemically and experimentally.** `WA` (`CHEMBL445041`) and withaferin A (`WFA`, `CHEMBL517080`) are constitutional isomers with distinct ring A/B stereoelectronics. In head-to-head assays, `WFA` is **10×–200× more potent** (`PMID:17150968`, `PMID:27209361`). Critically, **Mondal et al. (2026, `PMID:42186057`)** directly tested `WA` alongside `WFA` on neutrophil NLRP3/caspase-1 pyroptosis and attributed the activity to **`WFA`, not `WA`**.
3. **High structural-alert & docking-artifact risk.** ChEMBL flags **6 structural alerts** on `CHEMBL445041`, including **Glaxo `I6 Epoxides` (priority 8)**, **Dundee `Three-membered heterocycle` (priority 4)**, and **MLSMR `vinyl michael acceptor1` (priority 3)**. Rigid C28 steroidal lactones (`0` aromatic rings, `2` rotatable bonds) routinely inflate rigid-receptor docking scores (`-9.62 kcal/mol`, no MD validation `md_verdict: null`) against the closed NLRP3 NACHT pocket (`PDB:7PZC`), which geometrically requires an acidic sulfonylurea anchoring `Arg351`/`Arg578` as in `CRID3`/`MCC950` (`CHEMBL3183703`).
4. **HILI & regulatory risk is materially stronger than generic "idiosyncratic" language.** **NIH LiverTox assigns ashwagandha Likelihood Score `B`** ("likely cause of clinically apparent liver injury"), `PMID:37756041` documented single-ingredient acute-on-chronic liver failure (**3/3 deaths** in underlying CLD), rat biodistribution concentrates `WA` in **liver (#2 organ) and worst in brain (#6/6)** (`PMID:30284738`), and European regulators escalated restrictions (**Denmark 2023 ban**, **France ANSES April 2024**, **Germany BfR 2024**, **EU HoA Article 8** review).

**Regimen classification:** **Chronic daily OTC/botanical use: `REJECTED_CLINICAL_SAFETY`** (liver/endocrine liability + zero validated free-drug coverage + co-delivered reactive `WFA`). **Purified `WA` single-agent: `INTERMITTENT_PULSE_ONLY` (preclinical research tool only; downgraded pending direct NLRP3 binding + thiol-reactivity counter-screens).**

---

## 2. Compound Identity, Physicochemical Profile & ChEMBL Structural Alerts

| Property | Verified Value | Source |
| :--- | :--- | :--- |
| Name / Task ID | Withanolide A / `NUTRA_11294368` | Task JSON; `CHEMBL445041` |
| CAS Number | `32911-62-9` | Vendor records (Sigma/Cayman/MCE) |
| ChEMBL ID / Max Phase | `CHEMBL445041` / `null` (preclinical) | ChEMBL API |
| InChIKey | `DXWHOKCXBGLTMQ-SFQAJKIESA-N` | ChEMBL API |
| Formula / MW | `C28H38O6` / **`470.61 Da`** | ChEMBL API *(PubChem HTTP 429)* |
| AlogP / TPSA / Arom. Rings | `3.50` / `96.36 Å²` / `0` | ChEMBL API |
| HBD / HBA / Rot. Bonds / Heavy | `2` / `6` / `2` / `34` | ChEMBL API |
| Ro5 Violations / QED / NP-likeness | `0` / `0.47` / `3.68` | ChEMBL API |
| Comparator: Withaferin A | `CHEMBL517080` (`C28H38O6`, `470.61 Da`, `max_phase=1.0`, `AlogP 3.35`, `QED 0.49`) | ChEMBL API |
| Benchmark: CRID3 / MCC950 | `CHEMBL3183703` (`C20H24N2O5S`, `404.49 Da`) | ChEMBL API |

**Key chemical correction:** Secondary summaries sometimes erroneously claim `WA` lacks a Michael acceptor. Direct inspection of the verified SMILES confirms `WA` **retains** the ring-A **`Δ2-en-1-one` (`C2=C3-C1=O`)** electrophilic enone, a **`6α,7α-epoxide`**, a `5α-OH`, a `20β-OH`, and an `α,β-unsaturated δ-lactone`. All six **ChEMBL structural alerts** on `CHEMBL445041` reflect reactive/electrophilic motifs:
- **Glaxo (priority 8):** `I6 Epoxides, Thioepoxides, Aziridines` (`C1[O,S,N]C1`)
- **Dundee (priority 4):** `Three-membered heterocycle` (`*1[O,S,N]*1`)
- **MLSMR (priority 3):** `vinyl michael acceptor1` (`[#6]-[CH1]=C-C(=O)[#6,#7,#8]`), `epoxide, aziridine, thioepoxide`, `Ketone`, and `Ester`

---

## 3. Target Novelty, NLRP3 SAR & Docking Artifact Audit

- **Target:** Human NLRP3 (`UniProt:Q96P20`, `NLRP3_HUMAN`; `CHEMBL1741208`, **`2,478` bioactivities**).
- **Direct NLRP3 database coverage:** **`0` bioactivity records** for `CHEMBL445041` (or `CHEMBL517080`) across human (`CHEMBL1741208`), mouse (`CHEMBL3779755`), mouse Nlrp3/Pycard (`CHEMBL4630757`), mouse NLRP3-NEK7 (`CHEMBL5482982`), and rat (`CHEMBL6195757`).
- **Literature novelty audit:** Of 5 EuropePMC `TITLE_ABS` hits linking `"withanolide A"` and `NLRP3`, **none** provide an isolated cell-free or cellular `IC50`/`Ki` for `WA` on NLRP3:
  - **`PMID:42186057` (Mondal et al., 2026, *J Leukoc Biol*):** Tested `Withania somnifera` extracts and individual constituents including `WA` (`WL`), withanoside IV (`WT`), withanone (`WO`), and `WFA` on neutrophil NLRP3/caspase-1 pyroptosis, NETosis, and apoptosis; **concluded `WFA` was primarily responsible** (no independent `WA` potency reported).
  - **`PMID:43196431` (Cai et al., 2026, *FEBS Open Bio*):** Tested **`WFA`** only in `Nlrp3-/-` BMDMs and LPS-challenged mice.
  - **`PMID:26770181` (Kim et al., 2015, *Immune Netw*):** Tested **`WFA`** only in *H. pylori*-stimulated BMDCs.
  - **`PMID:39721456` (2025) & `PMID:33862643` (2022):** Crude multi-component plant extracts (*Datura stramonium* / *W. somnifera*), not pure `WA`.
  - **`PMID:42448410` (2026):** Broad multi-target review listing `WA` alongside curcumin/EGCG/celastrol.
- **Why `WFA` does NOT validate `WA`:** `WFA` (`4β-OH, 5β,6β-epoxide, Δ2-en-1-one, 27-OH`) is a prototypical promiscuous covalent thiol modifier targeting IKKβ `Cys179` (`PMID:25159986`), vimentin Cys (`PMID:17584610`), β-tubulin `Cys303` (`PMID:24297176`), and HSF1/proteostasis (`PMID:22050377`). In matched ChEMBL/literature comparisons, `WA` (`5α-OH, 6α,7α-epoxide, 20β-OH`) loses **10×–200×** potency:
  - **NF-κB/IL-6 promoter (L929sA, `CHEMBL1156424`, `PMID:17150968`):** `WFA IC50 = 250 nM` (`95%` efficacy) vs **`WA IC50 = 50,000 nM` (`50 μM`) — 200× weaker.**
  - **BV-2 microglial NO / Nrf2-HO-1 (`PMID:27209361`):** `WFA` is **10× more potent** than `WA`.
  - **HSF1 / heat-shock response (`CHEMBL3232757`, `PMID:24625088`):** `WA` inactive (`FC = 0.0`); NCI-H929 cytotoxicity `IC50 > 10 μM`.
  - **Hepatotoxicity cytotoxicity (`CHEMBL1147148`, 2007):** `WFA` exhibits potent HepG2 and Hep3B cytotoxicity (`IC50 = 0.06 μg/mL ≈ 127.5 nM`).
- **Structural docking skepticism (`-9.62 kcal/mol`, no MD):** `PDB:7PZC` (`3.9 Å`, human NLRP3 decamer + `CRID3`) and `PDB:7ALV` (`2.835 Å`) show the inactive NACHT pocket locks NBD/HD1/WHD/HD2/LRR around `CRID3`'s central acidic sulfonylurea sandwiched between `Arg351` and `Arg578`. Neutral, apolar `WA` (`MW 470.61 Da`, `0` formal charge, `0` aromatic rings, `16%` larger MW than `CRID3`) lacks this polar anchor and displays high risk of **hydrophobic contact inflation**; active NLRP3 (`PDB:8EJ4`, `3.4 Å`) undergoes large-scale domain rotation that static docking cannot validate.

---

## 4. Quantitative PK, Free-Concentration Math (`Cmax,u` vs Potency) & Delivery

**Oral bioavailability & ADME:** Rat absolute oral **`%F = 5.2%`** (i.v. `2 mg/kg` `Cmax = 85.53 ± 6.54 ng/mL`; p.o. `25 mg/kg` `Cmax = 48.04 ± 5.78 ng/mL`; `t1/2 = 2.23 h`; `PMID:30284738` & `PMID:39599622`). Despite high passive PAMPA permeability, oral exposure is severely restricted by low solubility/first-pass clearance (CYP3A4 oxidative metabolism and potential P-gp efflux in the withanolide scaffold; `PMID:33424246`). **High PPB** is confirmed by equilibrium dialysis (`PMID:30284738`) and HSA spectroscopy (`PMID:30403672`), though exact `%` unbound is not reported in the abstract (conservatively modeled across **`fu = 0.02–0.10`**, typical of high-PPB lipophilic steroidal lactones). **Tissue distribution (`PMID:30284738`)**: `Clung > Cliver > Ckidney ≈ Cspleen > Cheart > Cbrain` (**brain lowest**, **liver #2 highest** — unfavorable for neuro-NLRP3 and unfavorable for hepatotoxicity).

**Note on Speers et al. (2024, `PMID:39599622`):** The frequently cited upper human `Cmax` of `49.5 ng/mL` applies to **`WFA`**, **NOT `WA`**! Rathi & Kim (2025, `PMID:40792075`, `PMC12337022`) proves this directly in a 4-way randomized crossover human trial (`185 mg` total withanolides/dose — **6×–12× typical OTC doses**):

| Study / Formulation (Dose) | `WA Cmax` (ng/mL) | `WA Cmax,total` (nM) | Est. `WA Cmax,u` (`fu=0.05` [range `0.02–0.10`]) | `WA t1/2` (h) | Co-delivered `WFA Cmax` (ng/mL / nM) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Rat i.v. pure `WA` `2 mg/kg` (`PMID:30284738`) | `85.53` | `181.74` | `9.09 [3.63–18.17]` nM | `2.21` | N/A |
| Rat p.o. pure `WA` `25 mg/kg` (`%F=5.2%`) | `48.04` | `102.08` | `5.10 [2.04–10.21]` nM | `2.23` | N/A |
| Rat p.o. WSE `500 mg/kg` (`PMID:35268576`) | `7.283` | `15.48` | `0.77 [0.31–1.55]` nM | — | `124.42 / 264.37` |
| Human WSE `500 mg` / ≥7.5 mg tot. (`PMID:38122911`) | `2.926 ± 1.317` | **`6.22`** | **`0.31 [0.12–0.62]` nM** | — | `2.833 / 6.02` |
| Human **WS-2.5** `185 mg` tot. (`PMID:40792075`) | `2.927 ± 0.059` | **`6.22`** | **`0.31 [0.12–0.62]` nM** | `4.03` | `5.860 / 12.45` |
| Human **WS-5** `185 mg` tot. (`PMID:40792075`) | `2.560 ± 0.032` | **`5.44`** | **`0.27 [0.11–0.54]` nM** | `3.83` | `4.133 / 8.78` |
| Human **WS-10** `185 mg` tot. (`PMID:40792075`) | `2.871 ± 0.071` | **`6.10`** | **`0.31 [0.12–0.61]` nM** | `3.76` | `2.786 / 5.92` |
| Human **WS-35** `185 mg` tot. (`PMID:40792075`) | `4.700 ± 0.225` | **`9.99`** | **`0.50 [0.20–1.00]` nM** | `10.76` | **`49.050 / 104.23`** |

*`MW = 470.61 Da`. `WS-35` apparent `t1/2` extension (`10.76 h`) suggests glycoside-hydrolysis flip-flop kinetics, yet `WFA` spikes **10.4× higher than `WA`** (`104.2 nM` total — approaching HepG2 cytotoxicity `127.5 nM`!). Note `NCT06171724` (OHSU Shoden PK in older adults, n=11) was **TERMINATED** (protocol reapproval delay) and `NCT07008300` (n=0) was **WITHDRAWN** (time/budget).*

**Free-drug coverage gap (`Cmax,u` vs potency):**
- **Vs `WA` validated NF-κB `IC50` (`50,000 nM`, `CHEMBL1156424`):** Standard OTC `500 mg` WSE (`Cmax,u = 0.31 nM`) is **`160,837×` below `IC50`** (`8,042×` even on *total* plasma). Even `WS-35` at `185 mg` (`Cmax,u = 0.50 nM`) is **`100,130×` below `IC50`**.
- **Vs hypothetical direct NLRP3 potencies (at `WS-35` peak `Cmax,u = 0.50 nM`):** Shortfall of **`2,003×`** vs `1 μM`, **`200×`** vs `100 nM`, and **`76×`** vs `CRID3` SPR `Kd = 38 nM` (`CRID3` cellular `IC50 = 5–8.1 nM` in human MDMs/THP-1, `1,300 nM` whole blood).
- **Delivery workarounds:** Standardizing to high-glycoside extracts (`WS-35`, Zenroot `1.5%` `PMID:40748423`) amplifies total withanolides (`2.1×`–`268×` AUC) **but disproportionately floods systemic circulation with cytotoxic `WFA`** (`49.05 ng/mL`). True `WA`-selective exposure would require **purified `WA`** in phytosome/lipid-nanoparticle, amorphous solid dispersion, or sublingual/IV delivery — **still unresolved** without solving BBB/liver partitioning and the reactive enone/epoxide liabilities.

---

## 5. Clinical Safety, Off-Targets & Regulatory Landscape

- **Hepatotoxicity (Critical):** **NIH LiverTox Score `B`** (likely cause of clinically apparent liver injury). Björnsson et al. (`PMID:31991029`): 5 Iceland/US DILIN cases, cholestatic/mixed (`R = 1.4–3.3`), latency 2–12 weeks. **Philips et al. (2023, `PMID:37756041`)**: 23 cases (8 single-ingredient, adulteration excluded), 5 CLD, 3 ACLF with **3/3 fatalities**; portal eosinophil/lymphocyte inflammation. Note small RCTs (`PMID:33338583`, n=80/8 wks; `PMID:41458530`, n=40/180 d) are severely underpowered to detect idiosyncratic HILI (`~1:1,000–1:10,000`). Reactive CYP intermediates (`PMID:41502355`) + `#2` liver accumulation (`PMID:30284738`) + `WA` Michael acceptor/epoxide alerts provide strong mechanistic plausibility.
- **Endocrine & Reproductive:** Raises **testosterone** (`+15.7%` in males, `PMID:41458530`), lowers cortisol (`-3.27 μg/dL`, `PMID:42858054`), modulates **thyroid axis / thyrotoxicosis** (`PMID:41502355`), and carries **abortifacient/reproductive concerns** cited by Denmark DTU. GR/MR signaling was profiled in `PMID:30929949` (`CHEMBL4340528`).
- **Cardiovascular (hERG/QT), CYP & Genotoxicity:** **No experimental `hERG` patch-clamp or Ames/genotoxicity data** were found for purified `WA` in ChEMBL/EuropePMC (only *in silico* predictions on analogs such as withametelin showing medium hERG risk, `PMID:33424246`). **Glaxo `I6 Epoxide` alert** warrants mandatory Ames/micronucleus screening before any chronic dosing.
- **European Regulatory Restrictions:** **Denmark banned** ashwagandha supplements (2023, DTU Food); **France ANSES (April 2024)** and **Germany BfR (2024)** issued formal precautionary advisories excluding liver/thyroid/cardiac/hyperandrogenic patients and pregnancy; **EU HoA** prioritized *W. somnifera* under **Article 8 of Regulation (EC) No 1925/2006**.

---

## 6. Lab Access, OTC Reality & Patent/FTO

- **Purified `WA` (`CAS:32911-62-9`) is NOT cheap OTC:** Sigma-Aldrich `74776-10MG` (`~$974` list / `$730.50`), PhytoLab `PHL80556-10MG` (`€564`), USP `1719500-15MG` (`CHF 559`), Cayman (`$54/500 μg`, `$102/1 mg`, `$575/10 mg`), MedChemExpress (`$110/1 mg`, `$450–$628/10 mg`, `$1,440/50 mg`).
- **Commercial OTC ashwagandha** (KSM-66 ≥5%, Sensoril ≥10%, Shoden ≥35% glycosides) is inexpensive but **heterogeneous, unstandardized for `WA` specifically, and co-delivers toxic/reactive `WFA`**.
- **Patent/FTO note:** Pure `WA` is a public-domain natural product (no composition-of-matter IP), creating weak commercial incentive for pharma-grade safety/PK trials; only novel semi-synthetic non-reactive analogs or proprietary delivery formulations would be patentable (unverified freedom-to-operate against existing *Withania* formulation patents).

---

## 7. Red-Team Risk Matrix

| Dimension | Finding | Severity | Evidence |
| :--- | :--- | :---: | :--- |
| **Target Validation** | `0/2,478` ChEMBL human NLRP3 records; Mondal 2026 assigns neutrophil NLRP3 blockade to `WFA`, not `WA`; `WFA` is 10×–200× more potent | **Critical** | `CHEMBL1741208`; `PMID:42186057`; `PMID:17150968`; `PMID:27209361` |
| **Free-Drug PK Margin** | Rat `%F = 5.2%`; human `Cmax,total = 2.56–4.70 ng/mL` (`5.44–9.99 nM`) → est. `Cmax,u = 0.11–1.00 nM` (`10^5×` below `50 μM` NF-κB `IC50`) | **Critical** | `PMID:30284738`; `PMID:38122911`; `PMID:40792075`; `PMID:30403672` |
| **Chemical Alerts & SAR** | 6 ChEMBL alerts (`6α,7α-epoxide`, `Δ2-en-1-one` Michael acceptor, δ-lactone); high docking-artifact risk vs `CRID3` pocket | **High** | `CHEMBL445041`; `PDB:7PZC`; `CHEMBL3183703` |
| **DILI / HILI & TD** | LiverTox Score **`B`**; fatal ACLF (3/3 CLD deaths); liver `#2` tissue; Denmark ban, ANSES/BfR warnings, EU Art. 8 | **Critical** | `PMID:31991029`; `PMID:37756041`; `PMID:30284738`; `PMID:41502355` |
| **CNS / BBB Exposure** | Brain is **lowest** of 6 measured organs (`Cbrain` last) despite passive PAMPA permeability | **High** | `PMID:30284738` |
| **Co-constituent Confounding** | High-glycoside `WS-35` pushes `WFA` to `49.05 ng/mL` (`104.2 nM`), near HepG2 `IC50 = 127.5 nM` | **High** | `PMID:40792075`; `CHEMBL1147148` |
| **Endocrine / hERG / Genotox** | Testosterone `+15.7%`, thyrotoxicosis risk; **no experimental hERG or Ames data** for pure `WA` + epoxide alert | **Moderate–High** | `PMID:41458530`; `PMID:41502355`; `CHEMBL445041` |
| **Lab / OTC Accessibility** | Pure `WA` `$575–$974 / 10 mg`; crude OTC extracts lack `WA`-specific standardization | **Moderate** | `CAS:32911-62-9`; Sigma/Cayman/MCE |

---

## 8. Gatekeeping Criteria Before Any Reconsideration

Do **not** advance crude ashwagandha extracts for NLRP3 aging indications. Purified `WA` (`CAS:32911-62-9`) should only re-enter consideration if **all** four gating experiments pass: (1) direct cell-free recombinant human NLRP3 (`UniProt:Q96P20`) ATPase/SPR/CETSA `Kd < 100 nM` plus `Nlrp3-/-` BMDM/THP-1 pyroptosis `IC50 < 200 nM` (benchmarked to `CRID3`); (2) kinetic GSH/cysteine thiol-trapping reactivity assay (quantify covalent promiscuity of `Δ2-en-1-one` + `6α,7α-epoxide`); (3) **human `fu`**, CYP/BSEP inhibition, primary human hepatocyte cytotoxicity, hERG patch-clamp, and Ames/micronucleus; and (4) non-reactive analog optimization or `WFA`-free formulation achieving `Cmax,u > 3× IC50` with acceptable liver margin.