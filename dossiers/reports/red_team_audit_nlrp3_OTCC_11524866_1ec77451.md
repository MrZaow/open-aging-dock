<!-- task_key=red_team_audit:nlrp3_OTCC_11524866 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=@MrZaow (gemini-pro) -->

# Tier 4 Red-Team Audit: Erinacerin A (`OTCC_11524866`) → Human NLRP3 (`Q96P20` / `CHEMBL1741208`)

**Audit Verdict:** `NEEDS_COUNTER_SCREEN`  
**Prior Verdict Challenged:** `UNCERTAIN_NEEDS_DATA` (*"provisional `INTERMITTENT_PULSE_ONLY` pending validation"*)  
**Regimen / Phase Reclassification:** **Not `OTC/Nutra` ready and not yet `INTERMITTENT_PULSE_ONLY` human-use ready.** Reclassify strictly as an **unvalidated preclinical natural-product docking hit** requiring identity/chiral confirmation and a gating counter-screen panel before any longevity triage.

---

## 1. Executive Red-Team Challenge to `prior_verdict`

The prior assessment correctly identified the core evidence vacuum (zero NLRP3 `IC50`, zero human PK, zero safety data, no off-the-shelf vendor supply), but **missed five decision-critical medicinal chemistry and translational liabilities** (and one overlooked rescue mechanism):

1. **Unassigned Stereochemistry (Racemate) & Regioisomer Verification:** Natural erinacerin A (`PMID:16141599`, Yaoita et al. 2005) was isolated as a **racemate** at the quaternary C-2 chroman carbon, yet the docked SMILES omits stereochemistry and no MD simulation exists (`md_verdict: null`, `md_rmsd_mean_A: null`). Furthermore, Kobayashi et al. (`PMID:24833262`) had to revise the originally assigned lactone carbonyl regioisomer of close analog **hericenone B** (`CHEMBL521489` vs `CHEMBL3634688`), warranting NMR/synthetic confirmation of the docked regioisomer (`C=O` *meta* to `-OMe`).
2. **Electrophilic β,β-Dimethyl Enone (Hindered Michael Acceptor):** The side chain `-CH2-C(=O)-CH=C(CH3)2` is an α,β-unsaturated ketone. Steric hindrance at the β,β-dimethyl terminus tempers indiscriminate reactivity relative to unsubstituted exocyclic enones (e.g., **oridonin**, `CHEMBL1164920`), yet still creates dual risk: **(a) false-positive thiol trapping / Signal 1 priming blockade** (Keap1/Nrf2, NF-κB/IKKβ, GSH depletion) mimicking NLRP3 inhibition, and **(b) reactive-metabolite / chronic DILI liability**—especially salient because **MCC950** (`CHEMBL3183703`) suffered clinical hepatotoxicity in Phase II rheumatoid arthritis development. *Overlooked upside:* if erinacerin A selectively and covalently engages NLRP3 **Cys279** like oridonin (`PMID:29959312`), target-residence kinetics (`kinact/KI`) could rescue its otherwise unfavorable unbound `Cmax` math.
3. **Cross-Class Antiplatelet Liability:** The closest ChEMBL structural neighbor, **hericenone B** (`CHEMBL521489`, Tanimoto `0.638`, retaining the exact 5-methoxy-chroman-enone motif without the *N*-phenethyl lactam), selectively inhibits **collagen-induced platelet aggregation** (integrin α2/β1 → arachidonic acid pathway) in both rabbit and human platelets (`PMID:20637576`), flagging potential bleeding/antiplatelet off-target risk.
4. **Cholinergic & Polypharmacology Flags:** Deep-learning/docking analysis (`PMID:38617639`, *ACS Omega* 2024) and patent `WO2014098306A1` specifically flag erinacerin A as a putative **acetylcholinesterase (AChE) inhibitor** (donepezil/galanthamine-like docking profiles), introducing unscreened cholinergic risk. Related erinacerins inhibit α-glucosidase at micromolar levels (`PMID:25565282`) and show cancer-cell cytotoxicity (`PMID:32753025`).
5. **Misclassification as `OTC/Nutra`:** Although *Hericium erinaceus* (Lion's Mane) mushroom extracts are widely sold OTC (17 ClinicalTrials.gov records for `"Hericium erinaceus"`, e.g., `NCT04065061`, `NCT07405632`, `NCT06870136`), **pure erinacerin A has `0` clinical trials**, is not standardized in commercial supplements (`PMID:43030099`), and is only accessible via custom total synthesis or trace fungal isolation.

---

## 2. Chemical Identity, Physicochemical Profile & Structural Alerts

| Property | Erinacerin A (`OTCC_11524866`) | `MCC950` (`CHEMBL3183703`) | `Dapansutrile / OLT1177` (`CHEMBL3989943`) |
| :--- | :--- | :--- | :--- |
| **Identifiers** | CAS `870193-54-7`; PubChem CID `11524866`; KNApSAcK `C00031773`; InChIKey `VSETXQQLPHMGQF-UHFFFAOYSA-N` | ChEMBL `CHEMBL3183703` | ChEMBL `CHEMBL3989943` |
| **Formula / MW** | `C27H31NO4` / **`433.55 Da`** (exact `433.2253 Da`; 32 heavy atoms) | `C20H24N2O5S` / `404.49 Da` | `C4H7NO2S` / `133.17 Da` |
| **Lipophilicity** | **~`4.9`** (predicted cLogP; literature SwissADME, unmeasured) | `2.99` (ChEMBL ALogP) | `-0.06` (ChEMBL ALogP) |
| **TPSA / HBD / HBA (N+O)** | **`55.84 Å²`** (Ertl) / `0` / `5` | `108.64 Å²` / `3` / `5` | `57.93 Å²` / `0` / `3` |
| **Rings / Arom. / RotB** | `4` / `2` / `7` (`6` excl. `Ar-OCH3`) | — / `2` / `4` | — / `0` / `2` |
| **Stereochemistry** | **1 chiral center (unassigned; natural racemate)** | Defined | Achiral |
| **Key Alerts** | **β,β-dimethyl enone** (hindered Michael acceptor); high lipophilicity; neutral phenethyl-lactam (CYP/hERG check) | Furan-sulfonylurea (Phase II DILI halt) | β-sulfonyl nitrile (mild covalent/electrophile) |
| **Human NLRP3 `IC50`** | **None (0 experimental values)** | **`5.0–8.1 nM`** (MDM/THP-1, ChEMBL; `PMID:25686105`) | **`1,000 nM` (`1.0 µM`)** (ChEMBL; `PMID:29378952`) |

*Note on direct API lookups:* PubChem REST returned `HTTP 429` during both pre-fetch and follow-up; formula, MW, exact mass, Ertl TPSA, HBD/HBA, ring count, and rotatable bonds were computed directly from the task SMILES (`COc1cc2c(c3c1CCC(C)(CC(=O)C=C(C)C)O3)CN(CCc1ccccc1)C2=O`).

---

## 3. Multi-Source Novelty, SAR & Off-Target Audit

### 3.1 Literature Novelty (EuropePMC / PubMed / ChEMBL)
- **Direct NLRP3 novelty:** **0 / 40** EuropePMC records mentioning `"erinacerin A"` / `"870193-54-7"` / `"VSETXQQLPHMGQF"` report experimental NLRP3, ASC, caspase-1, AIM2, or NLRC4 testing; **0** of **159** *Hericium* + NLRP3 papers isolate erinacerin A as the active NLRP3 ligand.
- **Anti-inflammatory confound (Signal 1 vs Signal 2):**
  - **Erinacerin B** (`PMID:25090632`, *Immunopharmacol. Immunotoxicol.* 2014) inhibited LPS-induced NO and PGE2 in RAW 264.7 macrophages via upstream **NF-κB (p65/p50) and AP-1** phosphorylation blockade—a priming-stage (Signal 1) effect, not proven direct NLRP3 binding.
  - **Erinacerin W** (`PMID:38398564`, *Molecules* 2024) reduced IL-6, IL-1β, and TNF-α in LPS-activated BV2/SH-SY5Y co-culture, again without target deconvolution.
  - **2026 MD screen on iNOS / NF-κB** (`PMID:41977330`, *IJMS* 2026): evaluated 21 erinacerins and 18 erinacines over 100 ns MD. Erinacerin L showed preferential iNOS stability (RMSD `0.185 nm`), whereas **erinacine S** (a diterpenoid, not erinacerin A) emerged as the top dual hit (`ΔGbind = −24.31 ± 0.16` kcal/mol iNOS; `−14.24 ± 0.11` kcal/mol NF-κB). Erinacerin A was *not* the top-ranked neuroinflammatory isoindolinone.

### 3.2 ChEMBL Nearest-Neighbor SAR & Known Off-Targets (`CHEMBL1741208` Context)

| ChEMBL ID / Paper | Tanimoto vs EA | Scaffold Difference | Verified Assay / Potency | Translational Implication |
| :--- | :---: | :--- | :--- | :--- |
| **`CHEMBL521489`** (`PMID:18835171`, `CHEMBL1142502`) | `0.638` | Lactone replaces *N*-phenethyl lactam; **same chroman-enone** | Neuro2a ER-stress protection (≤10 µg/mL); **hericenone B** analog selectively blocks collagen-induced platelet aggregation (`PMID:20637576`) | **High-priority counter-screen: antiplatelet/bleeding** |
| **`CHEMBL3634688/89/90`** (`PMID:26481911`, `CHEMBL3632569`) | `0.562` | Carbonyl regioisomer phthalide; (±), `(S)`, `(R)` | PC12 NGF-mediated neurite outgrowth at 20 µM: `19.96%`, `21.79%`, `17.85%` vs `15.32 ± 0.25%` ctrl; PC12 cytotoxicity tested at 10–20 µM | Confirms natural racemate; modest enantiomeric difference in phenotypic assay |
| **`CHEMBL3394794/801/802`** (`PMID:25565282`, `CHEMBL3392995`) | `~0.48` | Uncyclized geranyl/acidic isoindolinones (erinacerins C–L) | α-Glucosidase `IC50 = 15.5–24.2 µM` (series `5.3–145.1 µM`); A549 `IC50 = 89.7 µM` (`>100 µM` for HeLa; compd 11 A549/HeLa `49.0/40.5 µM`) | GI/metabolic polypharmacology; mild-to-moderate cytotoxicity |
| **Erinacerin P** (`PMID:32753025`) | — | Related *H. erinaceus* isoindolinone | U87 glioma apoptosis `IC50 = 19.32 µg/mL` (Bax/caspase pathway) | Requires non-malignant HepG2/PBMC cytotoxicity counter-screen |
| **Erinacerin A** (`PMID:38617639`, `WO2014098306A1`) | `1.000` | Query molecule | *In silico* **AChE** hit (donepezil/galanthamine-like profile; **no wet `IC50`**) | **High-priority counter-screen: AChE/BuChE** |

*Target benchmark context (`CHEMBL1741208`, 1,334 `IC50` entries, UniProt `Q96P20`, 24 PDBs e.g. `6NPY`, `7ALV`, `7PZC`):* best-in-class non-covalent inhibitor **`NT-0796`** (`CHEMBL5409389`) hits **`IC50 = 0.32 nM`** (human PBMC); **`MCC950`** (`CHEMBL3183703`, `PMID:31086327`) hits **`5.0–8.1 nM`**; natural covalent **Cys279** modifier **`oridonin`** (`CHEMBL1164920`, `PMID:29959312`) hits **`5,180 nM` (`5.18 µM`)**.

---

## 4. Quantitative PK, Free-Concentration Math & Delivery Assessment

**Zero experimental `%F`, `fu,p`, `t1/2`, or human `Cmax` data exist for erinacerin A.** From its physicochemical profile (`MW 433.55 Da`, neutral, `HBD 0`, `TPSA 55.84 Å²`, predicted `cLogP ~4.9`), it satisfies Lipinski Ro5 (`0` violations) and predicts good *passive* membrane/BBB permeability, **but** high lipophilicity creates:
- **Solubility-limited oral dissolution** in the GI tract;
- **Extensive hepatic first-pass metabolism** (likely CYP3A4/2C9 *O*-demethylation, benzylic/phenethyl hydroxylation, enone reduction/epoxidation) plus **Phase II GSH conjugation** on the enone (not direct phenolic glucuronidation/sulfation—erinacerin A lacks free `-OH` groups, unlike phenolic erinacerins!);
- **High plasma protein binding** typical of neutral `cLogP 4.5–5.0` scaffolds (modeled `fu,p = 0.01–0.02`, i.e., 98–99% bound).

**Docking-to-affinity benchmark:** Consensus `-9.409 kcal/mol` translates naively to `Kd ≈ 126.8 nM` at 298.15 K (`RT = 0.5925 kcal/mol`), **but** typical AutoDock-class RMSE (±2.5 kcal/mol) spans **`1.86 nM` to `8.6 µM`** with zero MD stability verification.

**Illustrative One-Compartment Unbound `Cmax` Modeling** (`Cmax,tot ≈ 0.5 × F × Dose / Vd`, `MW 433.55 Da`):

| Dosing Scenario | Modeled `F` / `Vd` / `fu,p` | Est. `Cmax,tot` | Est. **`Cmax,u`** | `Cmax,u / 127 nM` (docking `Kd`) | `Cmax,u / 1 µM` (OLT1177 `IC50`) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **OTC Lion's Mane fruiting body 3 g/day** *(generous 0.01% w/w = 0.3 mg)* | `0.20` / `350 L` / `0.01` | `0.20 nM` (`0.09 ng/mL`) | **`0.002 nM`** | **`0.000016×`** (`63,000×` deficit) | **`0.000002×`** (`500,000×` deficit) |
| **Purified oral 50 mg** *(conservative)* | `0.10` / `700 L` / `0.01` | `8.24 nM` (`3.57 ng/mL`) | **`0.082 nM`** | `0.00065×` (`1,540×` deficit) | `0.00008×` (`12,200×` deficit) |
| **Purified oral 50 mg** *(optimistic)* | `0.30` / `350 L` / `0.02` | `49.4 nM` (`21.4 ng/mL`) | **`0.99 nM`** | `0.0078×` (`128×` deficit) | `0.00099×` (`1,010×` deficit) |
| **Purified oral 500 mg** *(high dose)* | `0.20` / `350 L` / `0.01` | `329.5 nM` (`143 ng/mL`) | **`3.30 nM`** | `0.026×` (`38×` deficit) | `0.0033×` (`303×` deficit) |
| **Lipid/phytosome 200 mg** *(formulation rescue)* | `0.50` / `350 L` / `0.02` | `329.5 nM` (`143 ng/mL`) | **`6.59 nM`** | `0.052×` (`19×` deficit) | `0.0066×` (`152×` deficit) |

*Contrast with clinical benchmark:* **Dapansutrile (`OLT1177`)** (`MW 133.17`, `ALogP -0.06`, `PMID:29378952`, `PMID:33005902`) achieves `Cmax ≈ 32,000 ng/mL` (**`240.3 µM`** single `1,000 mg` oral dose; **`310.9 µM`** Day 8), >100× above its `~1 µM` human MDM `IC50`. For erinacerin A (at `F=0.20`, `Vd=350 L`, `fu=0.01`), hitting `Cmax,u = 1 µM` would require **`~152 g`** oral dose (`~19.3 g` for `127 nM`). **Formulation verdict:** Lipid-based / phytosome / SEDDS delivery could raise `%F` ~2–5×, and sublingual bypasses first-pass extraction, **but neither rescues a 150–500,000× gap** unless potency is genuinely low-nanomolar **or** irreversible covalent Cys279 engagement decouples PD from `Cmax,u`.

---

## 5. Safety, Chronic vs. Pulse Fit & Access / FTO

- **Safety (human & preclinical):** Whole *H. erinaceus* supplements show favorable short-term tolerance (mild GI upset, rare mushroom hypersensitivity, high rodent NOAELs; `PMID:43030099`), **but pure erinacerin A has zero acute/chronic tox, AMES, hERG, CYP inhibition, or DILI data**. Lack of a basic amine mitigates classic hERG liability relative to tertiary amines, yet `cLogP ~4.9` + phenethyl-lactam still warrants patch-clamp hERG testing (`IC50` target `>30 µM` / `>30×` `Cmax,u`). On-target NLRP3 chronic suppression carries theoretical infection-host-defense risk (as seen with upstream IL-1β blockade), while the enone moiety raises chronic idiosyncratic DILI concern alongside the MCC950 class precedent. **Provisional regimen:** Cannot approve `CHRONIC_DAILY_CANDIDATE` *or* `INTERMITTENT_PULSE_ONLY` for human use; **preclinical validation only**.
- **Lab & OTC Access:** Confirmed **CAS `870193-54-7`**. **No reliable off-the-shelf catalog stock** at Sigma-Aldrich, Cayman, or MedChemExpress; requires **custom synthesis** (established routes: `PMID:24833262`, `PMID:28557446`, `PMID:34543031`) or isolation/chiral resolution from *H. erinaceus* fruiting bodies. **Not a cheap generic or OTC pure molecule.**
- **Patent / FTO:** Natural product itself is public domain (`PMID:16141599`, 2005); however, composition/use filings cite erinacerin A in **dementia/AChE (`WO2014098306A1`)** and **oral/food extract compositions (`WO2023043855A1`, `CN118695854A`)**. No NLRP3-use patent was identified in this search (full freedom-to-operate clearance would require formal claims review).

---

## 6. Red-Team Risk Matrix

| Dimension | Finding | Severity | Evidence |
| :--- | :--- | :---: | :--- |
| **Target Validation** | Zero experimental NLRP3 `IC50`, ATPase, SPR, or MD validation; docking error spans `1.9 nM–8.6 µM` | **CRITICAL** | `md_verdict: null`; 0/40 EuropePMC hits; `CHEMBL1741208` |
| **Stereochemistry & Regioisomer** | Natural racemate (unassigned C-2 stereocenter); hericenone B required regioisomer revision | **HIGH** | `PMID:16141599`; `PMID:24833262`; `PMID:26481911` |
| **PK / Free-Concentration Gap** | `0` PK data; modeled `Cmax,u` (`0.002–6.6 nM`) trails `1 µM` by `150–500,000×` unless covalent/low-nM | **CRITICAL** | `MW 433.55`, cLogP `~4.9`; cf. `OLT1177` `240–311 µM` (`PMID:29378952`) |
| **Reactive Structural Alert** | Hindered β,β-dimethyl enone risks nonspecific thiol trapping, GSH clearance, Signal 1 artifact, or DILI | **HIGH** | SMILES motif `-C(=O)CH=C(CH3)2`; cf. oridonin `PMID:29959312` |
| **Off-Target: Antiplatelet** | Closest chroman-enone analog (`CHEMBL521489`, Tanimoto `0.638`) inhibits collagen platelet aggregation | **MEDIUM-HIGH** | `PMID:20637576` (rabbit & human platelets) |
| **Off-Target: AChE / Cytotoxicity** | *In silico* AChE hit; analogs show α-glucosidase (`5.3–145 µM`) and U87/A549 cytotoxicity | **MEDIUM** | `PMID:38617639`; `WO2014098306A1`; `PMID:25565282`; `PMID:32753025` |
| **Safety (hERG / DILI / Immune)** | Zero pure-compound tox; high cLogP (`~4.9`) hERG uncertainty; MCC950 hepatotoxicity class warning | **HIGH** | `CHEMBL3183703`; `PMID:43030099` (extract-only safety) |
| **Supply & OTC Classification** | Misclassified as `OTC/Nutra`; no off-the-shelf vendor stock; custom synthesis required | **HIGH** | 0 CT.gov `"erinacerin"` trials; vendor/CAS `870193-54-7` check |

---

## 7. Gating Counter-Screen & Go/No-Go Criteria

1. **Identity & Chiral Separation:** Resynthesize (`PMID:28557446` / `PMID:34543031`), confirm regioisomer by HMBC/X-ray, and separate `(+)`/`(−)` enantiomers by chiral HPLC. Run 100 ns MD + MM/PBSA on both enantiomers at the NLRP3 NACHT pocket (`7PZC` / `7ALV`) and Cys279 proximity check.
2. **Primary Target & Reactivity Gate:** Human THP-1 / HMDM IL-1β + LDH release with nigericin/ATP; **orthogonal specificity** vs **AIM2**, **NLRC4**, and **NLRP1** + Signal 1 priming control (**NF-κB/TNF-α**, `PMID:25090632`). Synthesize the **saturated ketone (reduced enone)** analog and run **GSH adduct / mass-shift Cys279 intact-MS** assay to distinguish selective covalent binding from nonspecific Michael reactivity.
3. **Off-Target & ADMET Gate:** Direct **AChE/BuChE** `IC50`, **human collagen-induced platelet aggregation** (`PMID:20637576`), HepG2/PBMC viability, **hERG patch-clamp**, **HLM/CYP3A4-2C9** clearance, thermodynamic solubility, and `fu,p`.
4. **Hard Go/No-Go:** **Drop / `DOWNGRADE_RISK`** if non-covalent `IC50 > 50 nM`, if activity vanishes on AIM2/NLRC4 or tracks generic GSH trapping/cytotoxicity, or if AChE/antiplatelet selectivity index `<10×`. Only consider medicinal-chemistry analoging (polarize `cLogP` `<3.5`, remove/tune enone) if enantiomer-selective NLRP3 engagement (`IC50 ≤ 100 nM` or clean covalent `kinact/KI`) is proven.