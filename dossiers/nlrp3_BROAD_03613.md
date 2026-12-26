# Primary Translational Audit — Prulifloxacin (`BROAD_03613`) vs. NLRP3 (`CHEMBL1741208`)

**Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Classification:** `REJECTED_CLINICAL_SAFETY` (Disqualified for both `CHRONIC_DAILY_CANDIDATE` and `INTERMITTENT_PULSE_ONLY` aging/NLRP3 repurposing)  
**Target:** Human NACHT, LRR and PYD domains-containing protein 3 (`NLRP3`, `CHEMBL1741208`, UniProt `Q96P20`, 1,036 aa; NACHT domain aa 220–536)

---

## 1. Executive Summary

Prulifloxacin (`NM441`, `CHEMBL422648`, CAS `123447-62-1`) is an oral broad-spectrum fluoroquinolone **prodrug** launched in Japan and select European countries (e.g., Italy, Austria; *Unidrox*, *Quisnon*, *Prixina*) — **not FDA-approved** in the United States (OpenFDA label lookup: `404 Not Found`). Although docking and molecular dynamics (`consensus = -9.45 kcal/mol`, `MD RMSD = 1.205 Å`, `E_int = -48.65 kcal/mol`) place prulifloxacin into the canonical MCC950/CRID3 allosteric cleft of the NLRP3 NACHT domain, **the candidate fails translational auditing on three independent, decisive grounds**:

1. **Fatal Prodrug / Target-Species Mismatch:** Docking and MD were executed on intact **prulifloxacin** (bearing a 5-methyl-2-oxo-1,3-dioxol-4-ylmethyl promoiety, `MW 461.47`) — specifically a single enantiomer (`[C@@H]`) rather than the marketed `(RS)-` racemate. In vivo, esterases — principally **paraoxonase-1 (PON1)** — rapidly and quantitatively cleave prulifloxacin during intestinal absorption, portal transit, and hepatic first-pass to **ulifloxacin** (`NM394`/`AF3013`, `CHEMBL345937`, `MW 349.39`). **Intact prulifloxacin is undetectable in systemic circulation**, yielding `Cmax,u,parent ≈ 0 nM` (`Cmax,u,parent / Kd → 0`).
2. **Disqualifying Class & Compound-Specific Safety Liabilities:** Systemic fluoroquinolones carry **FDA Boxed Warnings** (updated 2016/2018) and **EMA Article 31 restrictions** (`EMEA/H/A-31/1452`, reinforced in June 2023) for disabling, potentially irreversible tendinopathy/tendon rupture, peripheral neuropathy, CNS toxicity, myasthenia gravis exacerbation, and aortic aneurysm/dissection, plus mitochondrial/genotoxicity risks and chronic microbiome collapse/AMR selection. Compound-specifically, **prulifloxacin ranks #1 (tied with norfloxacin) among 12 fluoroquinolones for GABA<sub>A</sub> receptor antagonism** (seizure risk) and competitively inhibits **antioxidant HDL-associated PON1 (`Ki ≈ 1 µM`)**, directly opposing longevity biology.
3. **Zero Direct Experimental NLRP3 Evidence:** Both `CHEMBL422648` and `CHEMBL345937` have **0** bioactivity entries against `CHEMBL1741208` in ChEMBL, and **0** full-text PMC articles co-mention prulifloxacin/ulifloxacin and NLRP3.

*Note on rigor:* Unlike moxifloxacin or sparfloxacin, prulifloxacin/ulifloxacin carries **minimal hERG/QTc liability** (`12.3%` hERG block at `335 µM`; human max mean ΔΔQTcI `3.97 ms`). Rejection rests squarely on non-cardiac disabling toxicities, CNS/PON1 off-targets, AMR/microbiome harm, and the prodrug artifact.

---

## 2. Chemical Identity, Stereochemistry & Structure-Based Assessment

| Property | Prulifloxacin (Docked Prodrug) | Ulifloxacin (Circulating Active Metabolite) |
| :--- | :--- | :--- |
| **Identifiers** | `CHEMBL422648` · PubChem `CID 65947` · UNII `J42298IESW` · `NM441` | `CHEMBL345937` · `NM394` · `AF3013` |
| **CAS Number** | **`123447-62-1`** | **`112984-60-8`** |
| **ATC / Status** | `J01MA17` · Rx-only (JP, IT, AT, etc.); **not US FDA-approved** | Active metabolite (ChEMBL max phase 2.0 standalone) |
| **InChIKey** | `PWNMXPDKBYZCOO-UHFFFAOYSA-N` | `SUXQDLLXIBLQHW-UHFFFAOYSA-N` |
| **Formula / MW** | `C21H20FN3O6S` / **`461.47 Da`** (HA = 32) | `C16H16FN3O3S` / **`349.39 Da`** (HA = 24) |
| **ALogP / PSA (Å²)** | `2.64` / `109.13` | `1.87` / `74.57` |
| **HBD / HBA / RTB** | `1` / `9` / `4` | `2` / `6` / `2` |
| **QED (ChEMBL)** | `0.63` (input: `0.627`) | `0.86` |
| **Stereochemistry** | Input SMILES specifies single `[C@@H]` enantiomer; clinical drug is **`(RS)-` racemate** | Racemic `(RS)-` formed in vivo (`PMID:8709168`) |

- **Novelty vs. NLRP3 Ligands:** Input `max_tanimoto = 0.1579` reflects genuine scaffold novelty relative to diarylsulfonylurea inhibitors (`MCC950`/`CRID3`, `CHEMBL3183703`).
- **Binding-Site Verification:** The 10 contacted residues (`ALA227_A`, `ALA228_A`, `PHE410_A`, `ILE411_A`, `LEU413_A`, `ARG578_A`, `GLN624_A`, `LEU628_A`, `GLU629_A`, `ASP662_A`) faithfully map to the **canonical inactive NLRP3 NACHT allosteric (CRID3/MCC950) pocket** bridging Walker A (`Ala227/228`), HD1 (`Phe410/Ile411/Leu413`), and HD2 (`Arg578/Glu629/Asp662`), structurally resolved in PDB `7PZC` (3.9 Å cryo-EM, NLRP3 decamer + CRID3) and PDB `7ALV` (2.835 Å X-ray, NACHT + inhibitor).
- **Docking Thermodynamics & Artifact:** Converting AutoDock Vina scores for intact prulifloxacin gives:
  - Consensus (`-9.45 kcal/mol`): `Kd = 118.3 nM` at `298 K` (`219.3 nM` at `310 K`); `LE = 0.295 kcal/mol/HA`; `pKd = 6.93`; `LLE = pKd - ALogP = 4.29`.
  - Conf1 (`-9.893 kcal/mol`): `Kd = 56.0 nM` (`298 K`) / `106.9 nM` (`310 K`).
  - Conf2 (`-9.008 kcal/mol`): `Kd = 249.5 nM` (`298 K`) / `449.3 nM` (`310 K`).
  - Crucially, the lipophilic **5-methyl-2-oxo-1,3-dioxol-4-ylmethyl (medoxomil-like) promoiety** adds `+112.08 Da` (`8` heavy atoms), `+34.56 Å²` PSA, and masks the basic piperazine NH (`HBD 2 → 1`). Because this moiety is cleaved before reaching systemic circulation (`PMID:40261681`, `PMID:9105546`), the predicted pose, contacts (`16` total, `3` polar), and `MD` stability (`RMSD 1.205 Å`, `E_int -48.65 kcal/mol`) **cannot be transferred to circulating ulifloxacin without re-docking and re-simulating `CHEMBL345937`** (both enantiomers).

---

## 3. Literature Novelty & Secondary Pharmacology (`ChEMBL` / `EuropePMC`)

- **NLRP3 Direct Target Novelty:** **No experimental precedent.**
  - ChEMBL `CHEMBL1741208` activities: **`0`** for prulifloxacin (`CHEMBL422648`), **`0`** for ulifloxacin (`CHEMBL345937`).
  - EuropePMC full-text co-occurrence (`FULL_TEXT:(prulifloxacin OR ulifloxacin) AND FULL_TEXT:(NLRP3)`): **`0` hits**. Broad keyword hits (`12` hits) reflect unrelated reviews citing both terms in separate contexts (e.g., gut–prostate axis, *P. aeruginosa*).
  - *Indirect immunomodulation:* Prulifloxacin modulates human PMN cytokine mRNA (`IL-8`, `IL-1β`, `TNF-α`, `IL-6`, not `IL-10`) in response to *K. pneumoniae* (`PMID:15013040`); ulifloxacin (`AF3013`/`NM394`) potentiates macrophage phagocytosis (`PMID:10933647`) and accumulates intracellularly in human PMNs (`12.3×` intracellular/extracellular ratio at `20 µg/mL`; slow efflux, `PMID:8851603`). No inflammasome-specific assay (ASC speck, caspase-1, GSDMD, or MCC950 competition) exists.
- **Benchmark Potency Comparison on `CHEMBL1741208`:**
  - `CRID3` / `MCC950` (`CHEMBL3183703`): `IC50 = 5.0–8.0 nM` in human monocyte-derived macrophages (`CHEMBL4184214`, `PMID:29338910`).
  - `Dapansutrile` / `OLT1177` (`CHEMBL3989943`): `IC50 = 1,000 nM` in human MDM (`CHEMBL5532640`, `PMID:37639823`).
- **Primary Antibacterial & Human Off-Target Pharmacology:**
  - *P. aeruginosa* DNA gyrase supercoiling `IC50 = 1.21 µg/mL` (`3.46 µM` for `NM394`); topoisomerase IV decatenation `IC50 = 21.1 µg/mL` (`60.4 µM`) (`PMID:12621742`). Global enteric `MIC50/MIC90 ≤ 0.03 / ≤ 0.06 µg/mL` (`PMID:19114678`).
  - **Recombinant human PON1 (rePON1):** Competitive inhibition `Ki ≈ 1 µM` (`PMID:40784488`, *Chem Biol Interact* 2025) — top-2 hit out of 1,409 NMPA-approved drugs, 2–3× more potent than 2-hydroxyquinoline.
  - **hOCT1 (`SLC22A1`):** Competitive inhibition `Ki = 136 ± 33 µM`; no inhibition of hOCT2 or hOCT3 (`PMID:23545524`).
  - **Novartis secondary panel (`PMID:37468498`, `CHEMBL5291721`):** `AC50 > 30,000 nM` across 20+ human targets including `KCNH2` (hERG), `DRD1/2`, `SLC6A2/3/4`, `OPRK1/M1/D1`, `HTR1A/2C/3A`, `CHRM1/3`, `ESR1`, `ACHE`, `ADRA2A/B/C`, `MAOA`, `HRH2`, and `PDE3A/4D`.
  - **PubChem qHTS (`CHEMBL1201862`):** Galactocerebrosidase `707.9 nM`, Prelamin-A/C splicing `12,589.3 nM`, VDR `50,118.7 nM`, USP1/UAF1 `63,095.7 nM` (unvalidated HTS flags; HDAC6 inactive: `-2.0%` to `-3.5%`, `CHEMBL4808148`).
  - **AstraZeneca DMPK (`CHEMBL3301361`):** HLM `CLint = 15.49 mL/min/g`; rat hepatocytes `CLint = 69.18 µL/min/10^6 cells` (consistent with rapid esterase clearance of parent).

---

## 4. Quantitative Human Oral PK & Free-Concentration Analysis

Following oral dosing (`600 mg` prulifloxacin = `454.3 mg` ulifloxacin molar equivalent), the prodrug undergoes rapid presystemic hydrolysis by intestinal/portal/hepatic esterases — predominantly **paraoxonase (PON1)** (`PMID:9531524`, `PMID:40261681`, `PMID:15456336`). **Exact human absolute `%F` is not reported** in the retrieved public PK publications; however, steady-state urinary recovery of unchanged ulifloxacin (`Fe = 21.2%`, `96.3 mg / 454.3 mg`, `PMID:30151791`) provides a strict lower bound on absorption, while the large fecal fraction represents unabsorbed prodrug/drug plus biliary excretion of ulifloxacin and its acyl glucuronide (`PMID:9105548`, `PMID:30151791`). Negligible Phase I CYP metabolism occurs. Plasma protein binding of ulifloxacin is `~45%` (`fu = 0.55`; literature range `41–59%`, `fu = 0.41–0.59`).

| PK Parameter (Human, `600 mg` PO) | Normal Renal Function | Severe Renal Impairment | Primary Source |
| :--- | :--- | :--- | :--- |
| **Intact Prulifloxacin `Cmax,u`** | **~0 nM (undetectable)** | ~0 nM (presystemic cleavage) | `PMID:9105546`, `PMID:19995094` |
| **Ulifloxacin Single-Dose `Cmax` (Mean ± SD)** | `1.561 ± 0.635 µg/mL` (`4.47 µM`) | `2.402 ± 1.433 µg/mL` (`6.87 µM`) | `PMID:30151791` (`PMC6131124`) |
| **Ulifloxacin Single-Dose `Cmax,u` (`fu = 0.55`)** | **`2.46 µM` (`2,457 nM`)** | `3.78 µM` (`3,781 nM`) | Calculated (`MW 349.39`) |
| **Ulifloxacin Steady-State `Cmax,ss` (D7 QD)** | `1.960 ± 0.992 µg/mL` (`5.61 µM`) | `1.554 ± 0.786 µg/mL` (`300 mg` QD) | `PMID:30151791` |
| **Ulifloxacin Steady-State `Cmax,u,ss` (`fu = 0.55`)** | **`3.09 µM` (`3,085 nM`)** | — | Calculated (`MW 349.39`) |
| **Ulifloxacin `AUC∞` / `AUCτ,ss`** | `8.04` / `9.83 h·µg/mL` (`28.1 µM·h`) | **`27.08 h·µg/mL` (`2.67×`, `p=0.0045`)** | `PMID:30151791` |
| **Ulifloxacin `Cavg,u,ss` (`AUCu,τ / 24 h`)** | **`0.64 µM` (`645 nM`)** | Elevated / prolonged | Calculated (`fu = 0.55`) |
| **Median `tmax` / Terminal `t1/2`** | `1.25 h` (0.5–6) / `9.21 h` (7.8–11.1; 10–12 h `PMID:12705176`) | `1.00 h` / **`14.63 h` (10.5–21.9)** | `PMID:30151791`, `PMID:12705176` |
| **Urinary Recovery `Fe` (D7, unchanged)** | `21.2 ± 7.8%` (`96.3 mg`) | `7.6 ± 6.8%` (`17.3 mg`) | `PMID:30151791` |
| **Tissue / BBB / Intracellular** | ~5× plasma in target organs (`PMC6131124`); PMN ratio `12.3×` (`PMID:8851603`); CNS/CSF exposure causes clinical class encephalopathy/seizure risk | Reduced clearance amplifies CNS risk | `PMC6131124`, `PMID:8851603`, `PMID:19430173` |

### Explicit Free-Concentration (`Cmax,u` vs. `Kd` / Off-Targets) Math
- **Parent prodrug (docked species):** `Cmax,u,parent ≈ 0 nM` vs. predicted `Kd = 118.3 nM` (`298 K`) → **`Cmax,u / Kd ≈ 0` (invalidated by presystemic hydrolysis)**. Even hypothetical bypass delivery (e.g., lipid/sublingual) would face instantaneous plasma esterase/PON1 cleavage and extreme systemic toxicity.
- **Active metabolite (ulifloxacin) — *if* potency were hypothetically preserved (unverified):** `Cmax,u,ss = 3,085 nM` (26× above parent `Kd`; `3.1×` above dapansutrile `IC50` of `1,000 nM`; `386×` above MCC950 `IC50` of `8 nM`). **However, ulifloxacin lacks the medoxomil group and has 0 measured NLRP3 activity**, so no free-coverage claim is valid.
- **Safety Margins vs. Measured Off-Targets:**
  - `hERG / Cmax,u,ss`: `>335 µM / 3.09 µM` = **`>109×`** (safe; `12.3%` max block at `335 µM`).
  - `hOCT1 Ki / Cmax,u,ss`: `136 µM / 3.09 µM` = **`44×`** (low systemic DDI risk at steady state, higher in enterocytes/liver).
  - `rePON1 Ki / prulifloxacin`: **`Ki ≈ 1 µM`** — relevant pre-systemically in gut/portal blood where prodrug transits and highlights an undesirable anti-HDL/pro-oxidative off-target (`PMID:40784488`).

---

## 5. Clinical Safety, DDI & Regulatory Matrix

| Safety / Regulatory Domain | Evidence & Quantitative Risk | Severity | Key Citations |
| :--- | :--- | :--- | :--- |
| **Musculoskeletal (Tendon/Ligament)** | FDA Boxed Warning (systemic FQs) & EMA Art. 31 (`EMEA/H/A-31/1452`): disabling, irreversible tendinitis/Achilles rupture (elevated in elderly, renal impairment, corticosteroids); confirmed in 2025 FAERS disproportionality study (40,485 reports). | **CRITICAL** | OpenFDA FQ label; `PMID:36986665`, `PMID:40400906`, `PMID:43090190` |
| **CNS / GABA<sub>A</sub> / Seizures** | **Prulifloxacin ≈ norfloxacin = #1 most potent GABA<sub>A</sub> (`[3H]muscimol`) inhibitor of 12 FQs**; convulsion risk potentiated by NSAIDs (4-biphenylacetic acid). Peripheral neuropathy & geriatric encephalopathy warnings. | **CRITICAL** | `PMID:19430173`, OpenFDA FQ label, `PMID:36986665` |
| **Aortic Aneurysm / Dissection** | FDA 2018 safety warning/boxed warning for systemic FQs: increased risk of aortic rupture/dissection in elderly/vascular-risk cohorts (exact population targeted for anti-aging). | **HIGH** | `PMID:34583637` |
| **Mitochondrial / Genotoxicity** | FQ-associated multisystem toxicity (FQMT) via mitochondrial injury/ROS; eukaryotic topoisomerase II interference & cytogenetic DNA damage. | **HIGH** | `PMID:42846278`, `PMID:42653462` |
| **Microbiome & AMR Stewardship** | Potent broad-spectrum bactericidal drug (`MIC90 ≤ 0.06 µg/mL`); chronic dosing causes severe dysbiosis, *C. albicans* overgrowth, and resistance selection. | **CRITICAL** | `PMID:19114678`, `PMID:42654769` |
| **Cardiac Repolarization (hERG / QTc)** | `AF3013` HEK293 hERG: `12.3 ± 3.3%` block at `335 µM` (vs. ciprofloxacin `47.6%`, moxifloxacin `IC50 = 74.7 µM`). Human 5-day TQT-style trial (n=48): max mean QTcI `+3.97 ms` vs. moxifloxacin `+12.0 ms`. Rabbit TdP model negative. | **LOW** | `PMID:14512100`, `PMID:19995094`, `PMID:15018156`, `PMID:37468498` |
| **DILI / Acute Toxicity / Myasthenia** | Rare FQ hepatotoxicity/dysglycemia; EMA PSUSA myasthenia gravis exacerbation warning; oral `LD50 > 5,000 mg/kg` (mouse/rat/dog), IV `NM394 LD50 = 226–238 mg/kg` (rat). | **MODERATE–HIGH** | `PMID:8709168`, EMA Art. 31 / PSUSA |
| **DDIs & Renal Accumulation** | Minimal CYP metabolism (low CYP-mediated DDI vs. ciprofloxacin/theophylline); divalent cation chelation reduces GI absorption; NSAID convulsion synergy; severe RI causes `2.67× AUC` spike. | **HIGH (Elderly/NSAID)** | `PMID:30151791`, `PMID:19430173`, `PMID:23545524` |

---

## 6. Clinical Trial Landscape & Access

- **ClinicalTrials.gov (6 sampled; 8 retrieved via v2 API):** Strictly short-course **antibiotic** indications — AECB/COPD (`NCT01710488`, `NCT02157571`), traveler's diarrhea/gastroenteritis (`NCT00392574`, `NCT00448422`), chronic bacterial prostatitis (`NCT03201796`, `NCT02130713`), acute UTI (`NCT02439632`, `NCT01231737`). **Zero trials for NLRP3, sterile inflammation, or aging.**
- **Commercial / OTC / Generic Access:** Patent originated by Nippon Shinyaku (`JP1294680`, 1989). Available strictly as **Rx-only** generic/branded tablets (`600 mg`) in Japan, Italy, Austria, China, and select non-US markets; **not approved and not marketed OTC or Rx in the US** (`OpenFDA 404`). Chemical research standards (`CAS 123447-62-1` and `112984-60-8`) exist for in vitro tool studies only.
- **Alternative Formulation Check:** Phytosome/liposomal/sublingual formulations **do not rescue** this candidate — they cannot suppress systemic esterase hydrolysis or mitigate irreversible fluoroquinolone musculoskeletal, CNS, aortic, mitochondrial, or microbiome toxicities.

---

## 7. Final Recommendation

**Do NOT advance prulifloxacin (`BROAD_03613`) into wet-lab NLRP3 validation or aging repurposing.** It is **`REJECTED_CLINICAL_SAFETY`** owing to disabling class toxicities (FDA Boxed Warnings / EMA Article 31), #1-ranked GABA<sub>A</sub> receptor antagonism among 12 FQs, competitive rePON1 inhibition (`Ki ≈ 1 µM`), AMR/microbiome destruction, and a fundamental **prodrug docking artifact** (`Cmax,u,parent ≈ 0 nM`). Should the team wish to explore the thiazeto-quinoline scaffold academically as a **non-antibacterial chemical probe**, the active metabolite **ulifloxacin (`CHEMBL345937`)** would require de novo stereospecific re-docking and complete elimination of both bacterial DNA gyrase activity and mammalian GABA<sub>A</sub>/mitochondrial/collagen liabilities — an effort far less attractive than advancing dedicated NLRP3 chemotypes (`CRID3`/`MCC950` analogs or `dapansutrile`-class inhibitors, `PMID:42515785`).

*Selected Verified References:* `PMID:30151791` (`PMC6131124`), `PMID:12705176`, `PMID:15456336`, `PMID:16360331`, `PMID:16441207`, `PMID:19207096`, `PMID:21300527`, `PMID:9531524`, `PMID:9105546`, `PMID:9105548`, `PMID:40261681`, `PMID:40784488`, `PMID:19430173`, `PMID:14512100`, `PMID:19995094`, `PMID:15018156`, `PMID:23545524`, `PMID:37468498`, `PMID:12621742`, `PMID:19114678`, `PMID:8851603`, `PMID:10933647`, `PMID:15013040`, `PMID:8709168`, `PMID:36986665`, `PMID:34583637`, `PMID:40400906`, `PMID:42846278`, `PMID:42653462`, `PMID:43090190`, `PMID:42654769`, `PMID:29338910`, `PMID:37639823`, `PMID:42515785`.