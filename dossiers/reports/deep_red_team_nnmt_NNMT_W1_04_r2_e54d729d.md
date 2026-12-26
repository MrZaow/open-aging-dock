<!-- task_key=deep_red_team:nnmt_NNMT_W1_04:r2 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# OpenAgingLab Tier 6 Deep Red-Team Dossier — `NNMT_W1_04` (`nnmt_NNMT_W1_04`, Round 2)

**Verdict:** `DOWNGRADE_RISK` (downgrade from `PROMISING_NOVEL`)  
**Target:** Human Nicotinamide *N*-methyltransferase (`NNMT`, `CHEMBL2346486`, UniProt `P40261`, 264 aa)  
**Candidate:** `NNMT_W1_04` — **6-methoxy-2-methyl-1*H*-indole-3-carboxamide**  
**SMILES:** `COc1ccc2c(C(=O)N)c(C)[nH]c2c1` | **Formula:** `C11H12N2O2` | **MW:** `204.228 g/mol` (NCI CACTUS verified)  
**InChIKey:** `FNADDVCQIKFEHA-UHFFFAOYSA-N` | **InChI:** `1S/C11H12N2O2/c1-6-10(11(12)14)8-4-3-7(15-2)5-9(8)13-6/h3-5,13H,1-2H3,(H2,12,14)`  
**Physicochemical profile:** 15 heavy atoms (fragment-sized), 2 fused aromatic rings, 0 stereocenters, 2 rotatable bonds, HBD = 2 functional groups (3 donor protons: indole `NH` + primary amide `NH2`), HBA = 2 (`O-Me`, `C=O`), Ertl `TPSA = 68.11 Å²`, `QED = 0.7794`, `SA = 2.03`, `max_tanimoto = 0.2979` (vs NNMT active set).

> **Data-integrity note:** Prior round cited `CID:0`, but PubChem REST returned `HTTP 429` both in pre-fetch and live lookup; novelty is corroborated by **0 exact hits** in ChEMBL (by InChIKey), EuropePMC, and Google Patents, not by a verified PubChem `CID:0` confirmation. In addition, the prior note *"sans 2-COOH NMDA"* reflects an off-target template/filter annotation artifact unrelated to NNMT SAR. Note also that the `MW` is `204.228 g/mol` (not `232.24` seen in secondary web summaries).

---

## 1. Executive Red-Team Summary

`NNMT_W1_04` is a chemically tractable, unvalidated **fragment-sized (204 Da, 15 HA) neutral indole-3-carboxamide** with **no direct patent block identified** across Google Patents, EuropePMC, or ChEMBL. However, it **cannot remain `PROMISING_NOVEL`** because five converged translational, structural, and safety liabilities remain unresolved:

1. **Mechanistic & structural mismatch vs. crystallographic templates (`9GVW`/`9GVM`):** Both AstraZeneca PDB structures (`9GVW` / `9GVM`, `PMID:40209950`) host small basic **`sp²` pyridine turnover inhibitors** anchored by a 2.76–2.83 Å H-bond to catalytic **`TYR20_A`** and positioned 3.31–3.63 Å from `SAH` sulfur (`SD`) for enzymatic *N*-methylation trapping. `NNMT_W1_04` lacks a nucleophilic pyridine nitrogen (indole `N1-H` lone pair delocalized, non-basic) and **misses all four conserved catalytic/cage tyrosines (`TYR20_A`, `TYR24_A`, `TYR25_A`, `TYR242_A`)** in its docked contact list (`residues`).
2. **Inflated docking Ligand Efficiency without MD or wet validation:** `consensus_kcal = -8.736 kcal/mol` on 15 heavy atoms yields **`LE = 0.582 kcal/mol/HA`**, suspiciously high for a planar neutral fragment lacking the `TYR20` anchor or SAM-pocket extension. Zero MD (`md_verdict: null`), zero IC50/Ki, and zero cellular data exist.
3. **Paralog cross-reactivity hazard (`INMT`, `CHEMBL2131`):** Human indolethylamine *N*-methyltransferase (`INMT`) shares **~53% sequence identity (~67% similarity)** with NNMT and *naturally binds indole substrates*. Introducing an indole core into an NNMT program carries direct INMT/PNMT selectivity risk (`PMID:41982718`, `PMID:41008295`).
4. **Steep unbound `Cmax,u` / dose requirement & metabolic bioactivation (DILI):** Without turnover trapping, realistic fragment potency (`Ki` ≈ 5–100 µM) drives multi-µM `Cmin,u` and multi-mg/kg oral exposure, activating **6-methoxyindole *O*-demethylation → 6-hydroxyindole → quinone-imine / 2,3-epoxide** bioactivation risk plus GPCR (`5-HT2B`, `MT1/MT2`), `AhR`, and kinase/COX off-target liabilities seen in ChEMBL analogs (`sim = 0.51–0.64`).
5. **Assay interference & chronic aging translational uncertainty:** Indole UV/fluorescence interferes with coupled fluorescence NNMT assays; first-in-human oral NNMT inhibitor data (`AZD4248`, `NCT07024823`) will not complete primary readout until `2027-01-29`.

---

## 2. Structural & Mechanistic Audit vs. PDB `9GVW` / `9GVM`

Direct mmCIF coordinate extraction from RCSB PDB (`PMID:40209950`, Åkerud et al., *J Biol Chem* 2025, `PMCID:PMC12140953`) defines the exact experimental binding pockets (`chain A`, `≤ 4.5 Å` heavy-atom cutoff):

| Structure / Candidate | Ligand (Heavy Atoms) | Max Span (Å) | Min Dist to `SAH SD` (Å) | Catalytic `TYR20_A` Contact | Additional `TYR24/25/242_A` Contacts | Residues Matching `NNMT_W1_04` Set |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **PDB `9GVW`** (1.241 Å) | `A1IPO` (`4-methoxy-2,3-dimethyl-pyridine`, 10 HA) | `6.09` | `3.63` (`C5`) | **Yes (`2.83 Å`, N6–OH)** | `TYR24` (3.49 Å), `TYR242` (3.49 Å) | 5/10 (`LEU164, SER201, SER213, TYR204, ALA198, ALA247` = 6/10) |
| **PDB `9GVM`** (1.67 Å) | `A1IPM` (`1,4-dimethyl-6-(methylamino)pyridine-3-carboxamide`, 13 HA) | `7.28` | `3.31` (`C10`) | **Yes (`2.76 Å`, N2–OH)** | `TYR24` (3.41 Å), `TYR25` (3.98 Å), `TYR242` (3.52 Å) | **10/10** (subset of `9GVM`'s 14 residues) |
| **`NNMT_W1_04`** (docked only) | 6-methoxy-2-methyl-1*H*-indole-3-carboxamide (15 HA) | ~8–9 Å (bicyclic) | Not reported | **Missing** | **All 3 missing** | `ALA168, ALA198, ALA247, ASP167, ASP197, LEU164, SER201, SER213, TYR203, TYR204` |

**Red-Team interpretation:** All 10 reported contact residues map cleanly to `9GVM`'s NAM-substrate cavity, confirming the docking box was placed in the right pocket. However, omitting `TYR20_A` and `TYR24/25/242_A` indicates an **atypical displaced pose**, likely driven by aromatic/hydrophobic packing against `LEU164/TYR203/TYR204` plus polar contacts to `SER201/SER213/ASP167/ASP197`. Critically, unlike `A1IPO`/`A1IPM` or `JBSNF-000088`, `NNMT_W1_04` **cannot** act as a slow-turnover substrate yielding a charged pyridinium dead-end inhibitor (`PMID:40209950`). Its binding energy must come purely from reversible non-covalent affinity, making the `-8.736 kcal/mol` (`LE = 0.582`) score a prime candidate for **AutoDock/Vina planar-heterocycle scoring inflation**. Note also that the closest sub-nM non-macrocyclic NNMT inhibitors in ChEMBL (`CHEMBL4553052`, `Ki = 0.19 nM`, `PMID:31589440`; `CHEMBL5194905`, `IC50 = 1.10 nM`, `PMID:35904556`; `CHEMBL5408922`, `Ki = 1.20 nM`, `PMID:37523719`) achieve potency by **bridging both the NAM and SAM/linker sub-pockets** (MW ~450–600 Da), whereas `NNMT_W1_04` occupies only the NAM fragment sub-pocket.

---

## 3. Patent / Freedom-to-Operate (FTO) & Prior-Art Analysis

| Source / Patent Family | Scope / Chemical Class | Overlap with `NNMT_W1_04` | FTO Status |
| :--- | :--- | :--- | :--- |
| **Exact compound queries** (`FNADDVCQIKFEHA-UHFFFAOYSA-N`, `6-methoxy-2-methyl-1H-indole-3-carboxamide`) | Google Patents, EuropePMC (0 hits), ChEMBL exact (0 hits), SureChEMBL API (404) | No exact disclosure found | Clear (preliminary; pending Markush check) |
| **Eli Lilly `WO2021025975A1`** (`PMID:33859793`, `CHEMBL4706725`) | Pyrimidine-5-carboxamide NNMT inhibitors (T2D/metabolic) | Different monocyclic core; shares primary carboxamide bioisostere only | Low direct risk |
| **AstraZeneca `WO2025149628A1`** (`PCT/EP2025/050559`, linked to `AZD4248` / `NCT07024823`) | Piperidine-based NNMT inhibitors (CKD/AKI/heart failure) | Distinct scaffold class (`sp³` piperidine linker vs flat indole) | Low direct risk |
| **Sanofi / Jubilant series** (`JBSNF-000088`, `PMID:29483571`; cpd 12, `PMID:29433927`) | 6-methoxynicotinamide (`CHEMBL4206972`) & nicotinamide/tricyclic analogs | Shares `6-OMe` + `3-CONH2` pharmacophore vector on pyridine vs indole | Low–moderate (conceptual analog) |
| **Macrocyclic-to-small-molecule series** (`CHEMBL5194905`, `PMID:35904556`, `CHEMBL5137077`) | `1.1 nM` NNMT inhibitor containing a **2-methyl-azaindole carboxamide** cap + 1-(4-Cl-benzyl)-5-Me-indole | Conceptual overlap with indole/azaindole-carboxamide capping motif; much larger (tri-domain) molecule | Moderate prior-art context |
| **Unpublished / Markush filings** (non-NNMT patents) | Broad `1H-indole-3-carboxamide` genera in FAAH, antiviral, CB1/CB2, kinase patents + 18-mo PCT blind spot | Unverified without substructure index (SciFinder/Reaxys/Orbit) | **Mandatory gate** |

**FTO Conclusion:** No exact `PATENT_BLOCK` was found; `NNMT_W1_04` itself appears novel (`C11H12N2O2`, no CAS identified). However, if hit-to-lead elaborates it with an `N1`-benzyl or piperidine/pyrrolidine linker toward the SAM pocket, it rapidly approaches **`CHEMBL5194905` (`PMID:35904556`)** and **`WO2025149628A1`** chemical space—requiring pre-expansion Markush clearance.

---

## 4. ChEMBL Close-Analog Selectivity & Off-Target Flags

ChEMBL similarity search against `COc1ccc2c(C(=O)N)c(C)[nH]c2c1` returned:
- **`≥ 70%` Tanimoto:** **`0` molecules** (also `0` for `5-MeO` regioisomer at `≥ 85%`!).
- **`≥ 60%` Tanimoto:** **`1` molecule** (`CHEMBL363063`, `63.6%`).
- **`≥ 50%` Tanimoto:** **`19` molecules** (top bioactivity-bearing hits below).
- **Substructure `2-methyl-1H-indole-3-carboxamide`:** `822` compounds (dominated by aminoalkylindole/CB and kinase series).

| ChEMBL ID | Tanimoto | Scaffold Difference vs `NNMT_W1_04` | Verified Bioactivity / Liability | Source |
| :--- | :---: | :--- | :--- | :--- |
| **`CHEMBL363063`** | `63.6%` | `3-(3,4,5-triOMe-benzoyl)` replacing `3-CONH2` | **3–4 nM** cytotoxicity (NUGC-3, MKN-45, MES-SA); combretastatin/tubulin-site series | `PMID:15293996` (`CHEMBL1138678`) |
| **`CHEMBL4129911`** | `56.1%` | Regioisomeric `3-Me, 2-COOH` indole | `IC50 = 3.7 µM` (*R. prowazekii* MetAP) | `PMID:29551481` (`CHEMBL4118110`) |
| **`CHEMBL183977`** | `55.3%` | `6-SO2Me`, `3-(4-OMe-benzoyl)` indole | **`COX-1 IC50 = 3.5 µM`; `COX-2 IC50 = 1.09 µM`** (NSAID class flag) | `PMID:15324899` (`CHEMBL1137849`) |
| **`CHEMBL4087155`** | `53.2%` | Ring-extended `β/γ-carboline-CONH2` | `IC50 > 10 µM` (HL-60, PC-3, SGC-7901) | ChEMBL |
| **`CHEMBL104637`** | `52.3%` | `des-6-OMe`, `3-(4-OMe-benzoyl)` indole | **`IC50 = 27 nM`** mouse vas deferens contraction; CB1 `-12%` (aminoalkylindole class) | `PMID:7636873` (`CHEMBL1128746`) |
| **`CHEMBL3646845`** | `51.0%` | Carboline-pyrimidine-`CONH2` | **`JAK2 IC50 = 170 nM`** (kinase hinge-binder liability) | `CHEMBL3638719` (2014) |
| **`CHEMBL1329684`** | `50.0%` | `O1` benzofuran bioisostere | `29–35 µM` SMN/unchecked (inconclusive); `IMPA1` inactive | ChEMBL |

**Key NNMT Reference Benchmarks (`CHEMBL2346486`, 406 IC50/Ki/Kd rows across 15 docs):**
- **`CHEMBL4206972` (`JBSNF-000088`, 6-MeO-NAM):** `IC50 = 1.39–2.37 µM` (`CHEMBL5214992` / `CHEMBL4184280` / `CHEMBL5223061`; `1.8 µM` hNNMT, `2.8 µM` cyno, `5.0 µM` mouse; `PMID:29483571`); deuterated analog `CHEMBL4207500` `IC50 = 922.1 nM`.
- **`5-amino-1MQ`:** `IC50 ≈ 1.2–2.1 µM` (`PMID:29155147`), selective vs HNMT/COMT/PRMT3/DNMT1.
- **Bisubstrate / peptide-derived leads:** `CHEMBL4553052` `Ki = 0.19 nM` (`PMID:31589440`), `CHEMBL5194905` `IC50 = 1.10 nM` (`PMID:35904556`), `CHEMBL5408922` `Ki = 1.20 nM` (`PMID:37523719`), uncompetitive probes (`PMID:36288465`), non-SAM-mimetic bisubstrates (`PMID:41982718`).

**Additional Class Selectivity Risks (not captured by Tanimoto `<0.30`):**
- **INMT (`CHEMBL2131`, 112 activities) & PNMT:** Close structural paralogs (~53% identity NNMT↔INMT) sharing the SAM fold and `ASP197`/`GLU185` catalytic geometry; INMT natively methylates indoles (tryptamine/serotonin) and metalloids.
- **Tryptamine/Melatonin/Tryptophan axis:** `6-OMe` + `2-Me` + `3-CONH2` indole requires counter-screening at **MT1/MT2**, **5-HT family (mandatory `5-HT2B` agonist exclusion for chronic valvular fibrosis)**, **AhR**, and **IDO1/TDO2**.

---

## 5. Free-Concentration (`Cmax,u`), PK & Clinical Translation Math

Human NNMT kinetics follow a rapid-equilibrium ordered mechanism (SAM binds first, then NAM; **`Km(NAM) = 430 µM`** at pH 7.5, 37 °C; **`105 µM`** at pH 8.6, 37 °C — UniProt `P40261`, `PMID:21823666`). For a **reversible, non-turnover NAM-competitive** inhibitor, Cheng-Prusoff apparent affinity is:

$$K_{i,\text{app}} = K_i \left(1 + \frac{[\text{NAM}]}{K_m}\right) \approx 1.12\text{–}1.70 \times K_i \quad (\text{at } [\text{NAM}] = 50\text{–}300\ \mu\text{M})$$

Achieving **80% sustained trough target engagement** (`TE = [I]_u / ([I]_u + K_{i,app})`) requires `Cmin,u ≈ 4 × Ki,app`, and at a realistic oral peak-to-trough ratio (`Cmax/Cmin ≈ 4`), `Cmax,u ≈ 16 × Ki,app`:

| Benchmark / Scenario | Assumed `Ki` / `IC50` | `fu` (plasma) | `Cmin,u` for 80% TE | `Cmax,total` (`Cmax/Cmin=4`) | Translational Assessment |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **`JBSNF-000088`** (`MW = 152.15`) — observed mouse 10 mg/kg PO | `IC50 = 1.8 µM` (turnover) | ~0.5–0.9 (hydrophilic) | — | **Observed `Cmax = 3,568 ng/mL` = `23.4 µM`** (`t1/2 ~0.4–0.5 h`, `CL=21 mL/min/kg`, `F~40–43%`) | `Cmax,u ≈ 12–21 µM` (**~7–12× IC50**), yet short `t1/2` requires high/frequent dosing (`PMID:29483571`; cpd 12 at 50 mg/kg PO: ~80% MNA drop at 2 h, `PMID:29433927`) |
| **`NNMT_W1_04` optimistic** (if fragment hits low-µM) | `Ki = 2 µM` | `0.30` (est.) | `9.0–13.6 µM` | **`120–181 µM` (`24.5–37.0 µg/mL`)** | **Unrealistic chronic dose**; high systemic off-target/DILI burden |
| **`NNMT_W1_04` typical fragment** | `Ki = 20 µM` | `0.30` (est.) | `90–136 µM` | **`1.2–1.8 mM` (`245–370 µg/mL`)** | **Non-viable** — fails developability unless potency improves **≥1,000×** to low-nM |
| **Target lead profile** (post-H2L expansion) | `Ki = 10 nM` | `0.30` (est.) | `45–68 nM` | **`0.6–0.9 µM` (`0.12–0.18 µg/mL`)** | **Feasible** oral QD/BID with wide safety margins |

**Clinical landscape & chronic vs. pulse feasibility:** Only one disclosed small-molecule oral NNMT inhibitor is in active clinical trials: AstraZeneca **`AZD4248`** (**`NCT07024823`**, Phase 1, `RECRUITING`, started `2025-06-09`, est. primary completion `2027-01-29`, N=192, CKD/T2D, including **midazolam CYP3A4 & metformin OCT2/MATE1 DDI arms**). No human safety/PK data for chronic NNMT blockade have read out yet. In aging/sarcopenia (`PMID:41108586`) and metabolic disease (`PMID:24717514`), chronic vs. intermittent ("pulse") dosing remains scientifically contested because **NNMT regulates global one-carbon methylation (SAM/SAH ratio), NAD⁺ salvage, and polyamine/1-MNA signaling**, with dual/paradoxical implications across hepatic steatosis, cancer stroma (`PMID:41913584` / `PMID:41980209`), CVD (`PMID:41008588`), and neurodegeneration (Parkinson's context).

---

## 6. Integrated FTO, Safety, Metabolic & Liability Matrix

| Risk Domain | Severity | Specific Evidence / Structural Basis | Required De-Risking Gate |
| :--- | :---: | :--- | :--- |
| **Direct Patent / FTO** | Low–Mod | 0 exact hits (`FNADDVCQIKFEHA-UHFFFAOYSA-N`); competitor IP sits on pyrimidine-5-carboxamides (`WO2021025975A1`), piperidines (`WO2025149628A1`), and bisubstrates/`CHEMBL5194905` | Formal Markush substructure search (SciFinder/Reaxys/Orbit/SureChEMBL) before H2L expansion |
| **Target Engagement & Docking Artifact** | **HIGH** | Missing `TYR20_A`/`TYR24/25/242_A` contacts vs `9GVW`/`9GVM`; no N-methylation turnover mechanism; inflated `LE = 0.582`; no MD | 100–200 ns MD (with `SAH` & `SAM`) + orthogonal SPR/DSF/LC-MS/MS `IC50` & `Ki` (vs `JBSNF-000088`) |
| **Assay Interference (PAINS/Fluo)** | Moderate | 0 PAINS/Brenk alerts, *but* 6-MeO-indole absorbs 270–310 nm / fluoresces 330–360 nm; risk in coupled fluorescence assays | Run orthogonal **LC-MS/MS 1-MNA** + detergent-jump (`±0.01% Triton X-100`) & biosensor kinetics (`PMID:40209950`) |
| **Reactive Metabolite / DILI** | **HIGH** | **6-methoxyindole *O*-demethylation** (CYP1A2/2D6/3A4 soft spot) → `6-OH-indole` → **quinone-imine** / C2–C3 **epoxide**; note: lower pneumotoxicity risk than 3-methylindole (no C3-methyl methyleneindolenine) | HLM/rat hepatocyte stability + **GSH/KCN trapping**, CYP1A2/2D6/3A4/2C9/2C19 IC50/TDI, HepG2/BSEP toxicity |
| **AMES / Genotoxicity** | Low–Mod | Lacks nitro/aniline/alkylating alerts; however, uncharacterized 6-MeO-2-Me-indole-3-CONH2 and epoxide/quinone metabolites require data (2-Me-indole-3-CONH2 SDS flags acute `H301` oral toxicity) | GLP-like **Ames (±S9, TA98/100/1535/1537/WP2)** + *in vitro* micronucleus |
| **hERG / QT Prolongation** | Low (now) / **HIGH (H2L)** | Neutral low-cLogP fragment lacks basic amine, **but** AstraZeneca disclosed **hERG** as the dominant liability in NNMT inhibitor optimization (`AZD4248` discovery) | Automated patch-clamp **hERG IC50** (target `> 30 µM` and `> 30× Cmax,u`), esp. after adding any basic linker |
| **Paralog & Off-Target Selectivity** | **HIGH** | `INMT` (`CHEMBL2131`, 53% id, indole-preferring!), `PNMT`, `HNMT`, `COMT`; analogs hit **COX-1/2 (1–3.5 µM)**, **JAK2 (170 nM)**, tubulin (**3–4 nM**), CB class; `TPSA = 68.1 Å²` permits BBB entry (CNS `5-HT2B`/`MT1/MT2`) | Counter-screen **INMT, PNMT, HNMT, COMT, IDO1/TDO2, AhR, COX-1/2, JAK2, MT1/MT2, 5-HT2B** at 10 µM |
| **Clinical PK / Chronic Methylation** | **HIGH** | `Cmax,u` fails at fragment potency; `AZD4248` `NCT07024823` probes CYP3A4/OCT2/MATE1 DDIs; chronic global SAM/SAH & 1-MNA perturbation uncharacterized in humans | Confirm `fu`, `MDCK-MDR1`, oral PK (`F%`, `t1/2`), plasma `SAM/SAH` & `1-MNA` PD, and test **pulse vs chronic** regimen |

---

## 7. Actionable Recommendation

**Downgrade `NNMT_W1_04` from `PROMISING_NOVEL` to `DOWNGRADE_RISK`.** Retain strictly as a **low-priority, unvalidated fragment seed** (not a standalone translational candidate). Re-promotion requires:
1. Direct biochemical NNMT `IC50 ≤ 1 µM` via **LC-MS/MS 1-MNA** readout (not fluorescence) with **≥ 30× selectivity over INMT (`CHEMBL2131`) & PNMT**, plus 100 ns MD verification of `TYR20_A`/`TYR204_A` stability.
2. Clean **HLM + GSH/KCN trapping** (ruling out 6-OH-indole quinone-imine adducts), **Ames (±S9)**, **hERG (`> 30 µM`)**, and **`5-HT2B`/COX/JAK2/AhR/MT1-MT2** safety panel.
3. Structure-guided elaboration (e.g., `6-F`/`6-OCF3` metabolic block against *O*-demethylation + SAM-pocket vector) to achieve `Ki < 50 nM` while maintaining `hERG` selectivity and clearing Markush FTO against `PMID:35904556` and `WO2025149628A1`.