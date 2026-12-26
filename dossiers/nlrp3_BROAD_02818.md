# Tier 1 `primary_audit` Dossier: MK-7622 (`BROAD_02818`) vs. Human NLRP3 (`CHEMBL1741208`)

**Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Classification:** `REJECTED_CLINICAL_SAFETY` *(unsuitable for chronic daily or intermittent clinical repurposing against NLRP3; discontinued Phase 2 M1 muscarinic ago-PAM with dose-limiting cholinergic toxicity and CNS convulsion liability)*  
**Audit Date:** 2026-12-26 | **Target:** NACHT, LRR and PYD domains-containing protein 3 (`NLRP3`, `CHEMBL1741208`, UniProt `Q96P20`)

---

## 1. Executive Summary

**MK-7622** (`CHEMBL4078588`, PubChem CID `46207733`, CAS `1227923-29-6`) is Merck’s discontinued, first-in-class, CNS-penetrant **M1 muscarinic acetylcholine receptor positive allosteric modulator with intrinsic agonism (ago-PAM; cooperativity α = 511)**, terminated in Phase 2 (`NCT01852110`) for Alzheimer’s disease due to futility. Computational screening flagged MK-7622 as a stable, structurally novel binder (`max_tanimoto = 0.1979`, consensus docking `−9.652 kcal/mol`, MD RMSD `1.362 Å`, MD interaction `−40.59 kcal/mol`) in the canonical NACHT/CRID3 allosteric pocket of NLRP3.

Although **literature novelty against NLRP3 is genuinely high** (zero experimental NLRP3 data), **MK-7622 fails clinical repurposing on safety and therapeutic-window grounds**:
- **Zero selectivity margin over primary M1 toxicity:** Even the optimistic thermodynamic docking estimate (`Kd ≈ 84.1 nM`) is **4.4× to 64.7× weaker** than human M1 PAM potency (`IP = 1.3–19 nM`, `[³H]PT-1284 Ki = 8.0 nM`).
- **Clinical MTD already reached at 45 mg QD:** Phase 2 testing produced significantly excess cholinergic adverse events (**21.0% vs. 8.3%**, *P* = 0.006), diarrhea (**15.1% vs. 5.8%**), AE discontinuations (**16.0% vs. 5.8%**), and SAE discontinuations (**5.0% vs. 0.0%**), leading trialists to conclude higher doses are precluded (`PMID:29955661`).
- **Preclinical seizure/convulsion ceiling:** M1-dependent convulsions occur in rats at **`fCmax,plasma = 550 nM`** / **`fCmax,brain = 130 nM`** (`PMID:28598634`) and in WT (not M1-KO) mice (`PMID:29581537`, `PMID:39197083`). If true NLRP3 `IC50` is a realistic 1–10 µM, target engagement sits **above the convulsion threshold**.
- **Not a classic hERG/DILI/cytotoxicity failure:** `hERG IC50 = 60 µM`, Vero-6 cytotoxicity `> 20 µM`, and Phase 2 labs/ECGs showed no DILI or QT signal; rejection is driven specifically by **on-target M1 ago-PAM cholinergic toxicity, seizure risk, and lack of approved/OTC access**.

---

## 2. Compound Identity & Physicochemical Profile

| Property | Value | Source |
| :--- | :--- | :--- |
| Name / Code | MK-7622 (`BROAD_02818`, `MK7622`) | PubChem / ChEMBL |
| Identifiers | CAS `1227923-29-6` \| CID `46207733` \| `CHEMBL4078588` \| DrugBank `DB12897` \| UNII `57R7D1Q49R` | PubChem / ChEMBL |
| InChIKey | `JUVQLZBJFOGEEO-GOTSBHOMSA-N` | PubChem / ChEMBL |
| SMILES | `Cc1ccc(Cc2cc3c(=O)n([C@H]4CCCC[C@@H]4O)cnc3c3ccccc23)cn1` | ChEMBL / Task |
| Formula / MW | `C25H25N3O2` / `399.49 Da` (PubChem: `399.5`) | ChEMBL / PubChem |
| Lipophilicity | `XLogP3 = 4.0` \| `ALogP = 4.32` \| measured HPLC `LogD = 2.6` | PubChem / ChEMBL / `PMID:30034595` |
| Polarity & H-Bonds | `TPSA = 65.8 Å²` (ChEMBL `68.01`) \| `HBD = 1` \| `HBA = 4` (ChEMBL `5`) \| `RotB = 3` | PubChem / ChEMBL |
| Ring / Drug-likeness | `4` aromatic rings \| `30` heavy atoms \| `0` Ro5 violations \| `QED = 0.5211` | ChEMBL / Task |
| pH-Dependent Solubility | Eq. pH `<4`: **`6,000 µg/mL` (`15.0 mM`)**; Kin. pH `2`: **`191 µM`**; Kin. pH `7`: **`17 µM`**; Eq. pH `8–10`: **`<1.0 µg/mL` (`<2.5 µM`)** | `CHEMBL4196115` (`PMID:30034595`) |

*Chemical class:* Fused tricyclic `benzo[h]quinazolin-4(3H)-one` bearing a `(1S,2S)-2-hydroxycyclohexyl` group and a `(6-methylpyridin-3-yl)methyl` substituent (2 defined stereocenters; charge 0 at neutral pH, basic pyridine driving strong acid solubility).

---

## 3. Target Novelty & Structural Binding Audit (NLRP3)

- **PubMed & EuropePMC novelty:** PubMed `"MK-7622"[All Fields]` returns **8 articles total** (`0` linking MK-7622 to NLRP3/inflammasome). EuropePMC `("MK-7622" OR "MK7622" OR "1227923-29-6") AND (NLRP3 OR inflammasome OR pyroptosis OR "IL-1beta" OR "caspase-1")` returns **1 hit**: `PMID:41583906` (`PMC12828075`, *MedComm* 2026), a broad 580k-char review on neuro-immune crosstalk mentioning NLRP3 (`14` hits) separately in microglial inflammation, with `0` standard-regex `MK-7622` hits in the body XML. No experimental NLRP3 binding, ATPase, ASC speck, or IL-1β/pyroptosis data exist for MK-7622.
- **Chemotype novelty:** EuropePMC yields **0 hits** for `("benzo[h]quinazolin" OR "benzoquinazolin") AND (NLRP3 OR inflammasome)` (broader `quinazolinone AND NLRP3 AND inhibitor` returns `93` hits, largely unrelated scaffolds such as Mdivi-1 acting indirectly via Drp1). `max_tanimoto = 0.1979` vs. known NLRP3 inhibitors. ChEMBL similarity search (`≥40%`) returned **20 analogs** with **0 tested/active on `CHEMBL1741208`**.
- **Binding-site & reference comparison:** Human NLRP3 (`Q96P20`, 1,036 aa) contains the FISNA (`140–210`) and NACHT (`220–536`) domains, structurally solved with CRID3/MCC950 and related inhibitors (`PDB:7ALV`, 2.835 Å; `PDB:7PZC`, 3.9 Å; `PDB:8RI2`, 2.8 Å; active disk `PDB:8EJ4`, 3.4 Å). Docking contacts (`ALA227, ALA228, PRO352, MET408, ILE411, ARG578, LEU628, GLU629, TYR632, ASP662`) map directly onto the **canonical Walker A/NACHT–HD1/HD2/WHD allosteric CRID3 pocket**, with favorable MD stability (`1.362 Å` mean RMSD; `−40.59 kcal/mol`). For reference, **MCC950/CRID3** (`CHEMBL3183703`, CID `9910393`) inhibits human macrophage/THP-1 NLRP3 at **`IC50 = 5.0–8.1 nM`** (`pChEMBL 8.09–8.30`). Note that MK-7622's planar 4-aromatic-ring core (`MW 399.5`) carries a known risk of docking score over-estimation by `10–100×` relative to experimental `IC50`.

---

## 4. Primary & Off-Target Pharmacology (`CHEMBL4078588`)

| Target / Assay | Species | Metric & Value | Source |
| :--- | :--- | :--- | :--- |
| **M1 mAChR (`CHEMBL216`) PAM** | Human (CHO) | **`IP = 19 nM`** (`PMID:30034595`); **`IP = 1.3 nM` (α = 511)** (`PMID:31990455`); **`EC50 = 63 nM`** (`pChEMBL 7.20`) | `CHEMBL4196115`, `CHEMBL4017487`, `PMC6986443` |
| M1 mAChR PAM (cross-species) | Rat / Mouse / Dog / Rhesus | `IP = 14 / 6.7 / 1.4 / 3.8 nM` | `CHEMBL4196115` (`PMID:30034595`) |
| M1 `[³H]PT-1284` binding / `Kb` | Human (CHO) | **`Ki = 8.0 nM`** (`pChEMBL 8.10`); `Kb = 948 nM` (allosteric site) | `CHEMBL4017487`, `CHEMBL4196115` |
| M1 direct agonism (no ACh) | Human (CHO) | `EC50 = 407 nM` (`PMID:31990455`); `EC50 > 2,000 nM` (`62%` max at 13 µM, `CHEMBL4017487`) | `PMC6986443`, `CHEMBL4017487` |
| M2–M5 mAChR selectivity | Human (CHO) | No effect on M2/M3/M4 up to `100 µM` (`PMID:29955661`); M5 tested | `CHEMBL4196115`, `PMC6021552` |
| Striatal IP1 2× / Scopolamine rev. | Mouse (in vivo) | **`Cb,u = 4.0 nM`** (IP1, sc); **`Cb,u = 24 nM`** (`Cp = 2.4 µM`, ip) | `CHEMBL4017487`, `CHEMBL4196115` |
| **PDE4** (unknown origin) | — | **`IC50 = 2.1 µM`** (`pChEMBL 5.68`) *(off-target anti-inflammatory / GI risk)* | `CHEMBL4196115` (`PMID:30034595`) |
| **5-LOX (`CHEMBL215`)** | Human | **`IC50 = 4.4 µM`** (`pChEMBL 5.36`) *(weak leukotriene inhibition)* | `CHEMBL4196115` (`PMID:30034595`) |
| **CYP2C9 (`CHEMBL3397`)** | Human | `IC50 = 13.3 µM` (`pChEMBL 4.88`, weak reversible) | `CHEMBL4196115` (`PMID:30034595`) |
| CYP3A4 induction | Human hep. | Tested `0.1–10 µM` (mRNA/activity; value undisclosed in public ChEMBL) | `CHEMBL4196115` (`PMID:30034595`) |
| **hERG (`CHEMBL240`)** | Human | **`IC50 = 60 µM`** (`pChEMBL 4.22`; low QT risk) | `CHEMBL4196115` (`PMID:30034595`) |
| **Rat convulsions** (45 mg/kg PO) | Rat | **`fCmax,p = 550 nM`**, **`fCmax,b = 130 nM`** (`Kp,uu = 0.24`) | `CHEMBL4017487` (`PMID:28598634`) |
| SARS-CoV-2 cytoprotection | Vero-6 | `IC50 > 20 µM` (no overt cytotoxicity at 10 µM) | `CHEMBL4651402` |

*Note on polypharmacology:* Weak micromolar PDE4 (`2.1 µM`) and 5-LOX (`4.4 µM`) inhibition are intriguing secondary anti-inflammatory hits, but unlikely to engage at tolerated human nM exposures.

---

## 5. Oral Bioavailability, PK & Delivery Check

| Species / System | Dose / Route | `%F` | `CL` (mL/min/kg) | `Vdss` (L/kg) | `t1/2` (h) | Brain / Notes |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| Rat (SD) | 10 PO / 2 IV mg/kg | **56%** | 18.9 | 0.94 | 1.3 | CSF/`fu,p` = `0.5`; `Kp,uu = 0.24` (45 mg/kg PO) |
| Dog (Mongrel) | 3 PO / 1 IV mg/kg | **76%** | 4.5 | 2.4 | 8.7 | Convulsions ND at 15 mg/kg PO SDD |
| Rhesus monkey | 1 PO / 0.5 IV mg/kg | **40%** | 7.6 | 1.2 | 1.8 | qEEG & scopolamine reversal (`PMID:29563325`) |
| Human in vitro | Microsomes / MDR1 | — | `CLint = 15` | — | — | `Papp = 33×10⁻⁶ cm/s`, **efflux ratio `ER = 1.6`** |
| **Human (Phase 1/2)** | **1–70 mg PO; 45 mg QD** | **NR*** | **NR*** | **NR*** | **~25 h** | **`Tmax = 2–4 h`**; CSF entry & qEEG PD confirmed (`PMID:29955661`) |

*\*NR = Not publicly reported in open-access literature.* Absolute human `%F`, numerical human total/unbound `Cmax` at 45 mg QD, human `fu,p`, and exact CYP/UGT/SULT metabolic fraction (`fm`) are **not disclosed** in open-access records (`PMID:29563325` and `PMID:30034595` are paywalled; `PMID:29955661` confirms exposures matched internal modeling with zero BLQ samples). No phytosome/liposomal delivery is needed: despite poor neutral/alkaline solubility (`<1 µg/mL` at pH 8–10), acid solubility (`6,000 µg/mL` at pH `<4`) and high passive permeability (`ER = 1.6`) drive robust preclinical oral absorption (`%F = 40–76%`). Low mouse `Cb,u / Cp = 24 nM / 2,400 nM = 0.010` combined with rat `Kp,uu = 0.236` back-calculates to an **estimated** rodent `fu,p ≈ 0.042` (~96% bound; **not** a measured human `fu,p`).

---

## 6. Quantitative Free-Concentration Math (`Cmax,u` vs. `Kd` / `IC50`)

Using `ΔG = −9.652 kcal/mol` at 298.15 K (`RT = 0.59248 kcal/mol`), the raw docking-implied `Kd` is:
$$K_d = e^{\Delta G / RT} = e^{-9.652 / 0.59248} = \mathbf{84.1\text{ nM}} \quad (\text{conf1–conf2: } 78.9\text{–}89.7\text{ nM})$$

Because human `Cmax,u` at 45 mg QD is undisclosed, we bracket plausible steady-state unbound plasma exposures (`10–100 nM`, anchored to mouse/rhesus PD `Cb,u = 4–24 nM` and bounded strictly below rat convulsion `fCmax,p = 550 nM`):

| Assumed Human `Cmax,u` | Ratio vs. Raw `Kd` (`84.1 nM`) | Ratio vs. `1 µM` `IC50` | Ratio vs. `5 µM` `IC50` | Ratio vs. `10 µM` `IC50` | M1 & Seizure Liability |
| :---: | :---: | :---: | :---: | :---: | :--- |
| `10 nM` | `0.12×` | `0.010×` | `0.002×` | `0.001×` | ~M1 `Ki` (`8 nM`); sub-therapeutic NLRP3 |
| `24 nM` | `0.29×` | `0.024×` | `0.005×` | `0.002×` | ≈Mouse cognition `Cb,u`; GI AE zone |
| `50 nM` | `0.59×` | `0.050×` | `0.010×` | `0.005×` | >2.6× M1 `IP` (`19 nM`); cholinergic AEs |
| `100 nM` | `1.19×` | `0.100×` | `0.020×` | `0.010×` | >5× M1 `IP`; only **5.5× below** rat convulsion `fCmax,p` (`550 nM`) |

**Key translational gap:** Reaching `Cmax,u ≥ 1 µM` for a realistic NLRP3 `IC50` (1–10 µM) is **1.8× above the rat plasma convulsion threshold (`550 nM`)** and **>50× above human M1 PAM potency**. Even at an optimistic `84.1 nM` `IC50`, M1 over-activation (`α = 511`) drives intolerable cholinergic AEs before full NLRP3 coverage (`<1× IC50`). *(Contrast: `hERG IC50 = 60 µM` gives `109×` margin even at `550 nM` and `600–2,500×` at `24–100 nM`.)*

---

## 7. Clinical Safety, Toxicology & Phase 2 Evidence (`NCT01852110`)

Merck Protocol MK-7622-012 (`NCT01852110`, N = 240 randomized, 239 treated; 15→30→45 mg QD PO adjunct to donepezil/AChEI, mild-to-moderate AD, 24 wk) **terminated early at Stage 1 interim analysis for futility** (Wk 12 ADAS-Cog11 Δ = `+0.18` [`−1.00` to `1.37`, *P* = 0.762]; Wk 24 ADCS-ADL Δ = `+0.06` [`−2.42` to `2.54`]; `PMID:29955661`):

| Safety Endpoint (14-Day Window) | MK-7622 45 mg (N = 119) | Placebo (N = 120) | Diff (95% CI) / Notes |
| :--- | :---: | :---: | :--- |
| Any AE / Serious AE (SAE) | `83 (69.7%)` / `9 (7.6%)` | `71 (59.2%)` / `4 (3.3%)` | `+10.6%` / `+4.2%`; **0 deaths** |
| **Discontinued due to AE / SAE** | **`19 (16.0%)` / `6 (5.0%)`** | **`7 (5.8%)` / `0 (0.0%)`** | **`+10.1% (2.3–18.5)` / `+5.0% (1.8–10.6)`** |
| **Any cholinergically related AE** | **`25 (21.0%)`** | **`10 (8.3%)`** | **`+12.7% (3.8–21.9)`, *P* = 0.006** |
| Diarrhea | `18 (15.1%)` | `7 (5.8%)` | `+9.3% (1.6–17.6)`; 1× margin in rats too\* |
| Hyperhidrosis / Urinary incont. | `5 (4.2%)` / `6 (5.0%)` | `0 (0.0%)` / `0 (0.0%)` | `+4.2%` / `+5.0%` |
| Headache / Rhinorrhea / Wt ↓ | `11 (9.2%)` / `7 (5.9%)` / `6 (5.0%)` | `6 (5.0%)` / `1 (0.8%)` / `2 (1.7%)` | Rhinorrhea `+5.0% (0.6–10.9)` |
| Bradycardia / AV block | `1 (0.8%)` / `0 (0.0%)` | `0 (0.0%)` / `0 (0.0%)` | No group BP/HR/ECG shift (`PMID:38305989`) |
| Malignancy SAEs (numerical) | `3 (2.5%)`† | `0 (0.0%)` | †Lung, cholangiocarcinoma, prostate (small N, 24 wk; non-causal) |
| Drug-related SAE | `1 (0.8%)` | `0 (0.0%)` | Bipolar I disorder; stroke, NPH, fatigue/mental status also led to DC |

*\*Preclinical monotherapy diarrhea:* Even **without** AChEI co-therapy, oral MK-7622 caused diarrhea in rats at **2/6 (3 mg/kg), 3/6 (10 mg/kg), and 6/6 (30 mg/kg)** — a **1× efficacy-to-diarrhea margin** (`PMID:31990455`), proving M1 agonism alone suffices.  
*Preclinical CNS seizures:* Severe M1-dependent convulsions in rats at 45 mg/kg PO (`fCmax,b = 130 nM`, `32.5×` mouse striatal IP1 / `5.4×` mouse scopolamine reversal; `PMID:28598634`) and WT mice at 100 mg/kg IP (`PMID:29581537`, `PMID:39197083`, `PMID:35571495`).  
*DILI / hERG / GHS:* No DILI, hematology, chemistry, or QTc signal in Phase 2 (`hERG IC50 = 60 µM`). **ECHA C&L GHS inventory** (35 reports, 1 notification; PubChem CID `46207733`) flags **Danger: `Acute Tox. 2` (`H300`), `STOT SE 1` (`H370`), `STOT RE 2` (`H373`)** — conservative hazard labeling typical of potent experimental cholinergic/CNS APIs rather than demonstrated human lethality at 45 mg.

---

## 8. Commercial Access, OTC/Generic Status & Patent/FTO Note

- **Regulatory/OTC status:** **NOT FDA/EMA-approved**, **NOT OTC**, **NOT a cheap generic** (discontinued 2016).
- **RUO Vendor Access:** Available exclusively as a research chemical (PubChem CID `46207733` lists **87 sources** including MedChemExpress [`HY-15618`], TargetMol [`T15942`], Glixx Labs [`GLXC-10825`], AKos [`AKOS028113668`], AbMole, Adooq BioScience, Combi-Blocks, Biosynth, Biorbyt, Aladdin Scientific, AbaChemScene; synonym catalog code `CS-5442`).
- **IP / FTO:** PubChem links **160 patents** (e.g., `US-10221175-B2`, `US-10307409-B2`, `US-20110224198-A1`), indicating dense legacy Merck/allosteric-M1 patent coverage.

---

## 9. Translational Recommendation (Probe vs. Drug)

MK-7622 is **rejected for clinical repurposing** (`REJECTED_CLINICAL_SAFETY`) for aging/NLRP3 indications due to unseparable high-cooperativity M1 ago-PAM toxicity, CNS convulsion ceiling, and lack of approved access. Only as an **academic *in vitro* hit-validation probe** (0.1–10 µM in purified NLRP3 ATPase / LPS+nigericin THP-1 IL-1β assays alongside MCC950) would testing be justified — strictly to assess whether the `benzo[h]quinazolin-4(3H)-one` core merits *de novo* SAR engineering to **abolish M1R potency/agonism**.

## 10. Verified References

- `PMID:29955661` (`PMC6021552`, `DOI:10.1016/j.trci.2018.03.004`) Voss T et al., *Alzheimers Dement (N Y)* 2018, 4:173–181; `NCT01852110`
- `PMID:30034595` (`PMC6047034`, `DOI:10.1021/acsmedchemlett.8b00095`) Beshore DC et al., *ACS Med Chem Lett* 2018, 9:652–656 (`CHEMBL4196115`)
- `PMID:29563325` (`DOI:10.1124/jpet.117.245894`) Uslaner JM et al., *J Pharmacol Exp Ther* 2018, 365:556–566
- `PMID:28598634` (`DOI:10.1021/acs.jmedchem.7b00597`) Davoren JE et al., *J Med Chem* 2017, 60:6649–6663 (`CHEMBL4017487`)
- `PMID:29581537` (`PMC6006294`, `DOI:10.1038/s41386-018-0033-9`) Moran SP et al., *Neuropsychopharmacology* 2018, 43:1763–1771
- `PMID:29701957` (`PMC6146057`, `DOI:10.1021/acschemneuro.8b00131`) Rook JM et al., *ACS Chem Neurosci* 2018, 9:2274–2285
- `PMID:31990455` (`PMC6986443`, `DOI:10.1002/prp2.560`) Mandai T et al., *Pharmacol Res Perspect* 2020, 8:e00560
- `PMID:31711626` (`PMC6941416`, `DOI:10.1016/j.tips.2019.10.007`) Moran SP et al., *Trends Pharmacol Sci* 2019, 40:1006–1020
- `PMID:35571495` (`PMC9069568`, `DOI:10.1042/ns20210004`) Dwomoh L et al., *Neuronal Signal* 2022, 6:NS20210004
- `PMID:38305989` (`PMC10994193`, `DOI:10.1007/s10286-024-01016-5`) Palma JA, *Clin Auton Res* 2024, 34:31–44
- `PMID:39197083` (`PMC11413853`, `DOI:10.1021/acschemneuro.4c00508`) Engers JL et al., *ACS Chem Neurosci* 2024, 15:3421–3433
- `PMID:41583906` (`PMC12828075`, `DOI:10.1002/mco2.70497`) Guo X et al., *MedComm* 2026, 7:e70497
- `PMID:42376914` (`DOI:10.1021/acschemneuro.6c00229`) Nguyen HTM et al., *ACS Chem Neurosci* 2026, 17:2641–2659
- `PMID:29754948` (`PMC6427922`, `DOI:10.1016/j.bmcl.2018.05.009`) Bertron JL et al., *Bioorg Med Chem Lett* 2018, 28:2175–2179 (`CHEMBL4118174`)