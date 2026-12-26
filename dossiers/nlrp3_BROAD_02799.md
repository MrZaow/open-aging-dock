# Tier 1 Primary Audit: Mizolastine (`BROAD_02799`) vs. NLRP3 (`CHEMBL1741208`)

**Verdict:** `REJECTED_CLINICAL_SAFETY` | **Regimen Classification:** `REJECTED_CLINICAL_SAFETY` (unsuitable for chronic daily or pulse systemic geroscience repurposing; bench-only probe/scaffold analoging requires hERG de-risking)

---

## 1. Executive Summary

Mizolastine (Mizollen; `SL 85.0324`; CAS `108612-45-9`; `CHEMBL94454`) is a launched second-generation H1 antihistamine (EU/UK/Asia, **not US FDA-approved**) that scores strongly in consensus docking (`-9.596 kcal/mol`) inside the canonical MCC950/CRID3 NACHT allosteric pocket of human NLRP3 (`Q96P20`). It is **structurally and pharmacologically novel against NLRP3** (`max_tanimoto = 0.175`; **0 direct NLRP3 hits** in EuropePMC/ChEMBL). However, mizolastine is **rejected for clinical repurposing** due to:

1. **Sub-30× hERG Safety Margin & TdP Label Liability:** Potent HEK293 hERG (`KCNH2`, `CHEMBL240`) inhibition (`IC50 = 350–441 nM`, `PMID:11082114`, `CHEMBL1154013`) yields a **Redfern margin of only `19.9×–27.0×`** at standard 10 mg QD unbound `Cmax` (`fu ≤ 0.02`, `Cmax,u = 13.0–17.6 nM`), falling below the `30×` threshold and collapsing to **`5.0×–13.7×`** under CYP3A4 DDI, hepatic impairment, or dose escalation. The US FDA Caprelsa (vandetanib) label explicitly lists *mizolastine* among drugs that prolong QTc and/or induce Torsades de pointes.
2. **Severe Free-Exposure / Potency Mismatch:** High albumin binding (`>98%`) caps `Cmax,u` at `~9–18 nM`, producing a **28×–386× deficit** against realistic virtual-screening hit potencies (`0.5–5 µM`).
3. **Hepatotoxicity & Contraindications:** Documented acute cytolytic liver injury (`PMID:11910997`, `PMID:15646539`) and contraindications in cardiac disease, arrhythmias, hypokalemia, hepatic impairment, and with erythromycin/ketoconazole (`PMID:18020585`) make it inappropriate for older, polypharmacy-exposed aging cohorts.
4. **Docking Tautomer Artifact & Zero BBB Exposure:** The docked SMILES encodes the non-canonical `4(1H)-pyrimidinone` tautomer rather than `4(3H)-pyrimidinone`, and rat brain:plasma ratio is `0.0` (`CHEMBL1154013`), blocking CNS inflammasome applications.

---

## 2. Compound Identity, Tautomer Audit & Docking Assessment

| Property | Value / Source |
| :--- | :--- |
| **Identifiers** | CAS `108612-45-9` (`PMID:7612054`, Wikidata) · `CHEMBL94454` · PubChem `65906` · DrugBank `DB12523` · ChEBI `31857` · ATC `R06AX25` |
| **InChIKey / Formula / MW** | `PVLJETXTTWAYEW-UHFFFAOYSA-N` · `C24H25FN6O` · `432.50 Da` (free base) |
| **Physchem (ChEMBL)** | `aLogP = 3.41` · `LogD (pH 7.0) = 1.96` (`CHEMBL1158373`) · `TPSA = 70.05 Å²` · HBD `1` / HBA `6` · RTB `5` · `ArRings = 4` · Ro5 `0` · `QED = 0.5234` |
| **Docked SMILES (Task)** | `CN(c1nc(=O)cc[nH]1)C1CCN(c2nc3ccccc3n2Cc2ccc(F)cc2)CC1` (**`4(1H)-pyrimidinone` tautomer**) |
| **Canonical SMILES (ChEMBL)** | `CN(c1nccc(=O)[nH]1)C1CCN(c2nc3ccccc3n2Cc2ccc(F)cc2)CC1` (**`4(3H)-pyrimidinone` tautomer**; matches IUPAC `PMID:7903309`) |
| **Docking Metrics** | Consensus `-9.596 kcal/mol` (`conf1: -9.63`, `conf2: -9.562`) · 11 contacts / 2 polar · MD: pending (`null`) |

**Critical Tautomer Flag:** The docked `4(1H)-pyrimidinone` places `N1-H` *para* to `C4=O`, inverting the H-bond donor/acceptor vector relative to the canonical `4(3H)-pyrimidinone` (`N3-H` *ortho* to `C4=O`). Re-docking tautomer-enumerated pH 7.4 states (and basic piperidine protonation microstates) is mandatory before interpreting the 2 polar contacts.

**Binding-Site Context (`Q96P20`, `NLRP3_HUMAN`, 1036 aa):** All 10 reported contact residues map directly to the canonical **NACHT/MCC950 allosteric diarylsulfonylurea pocket** resolved in PDB `7PZC` (3.9 Å cryo-EM decamer + CRID3) and `7ALV` (2.835 Å crystal + NP3-146): **Walker A** (`GLY226`, `ALA227`), **HD1/hydrophobic subpocket** (`MET408`, `PHE410`, `ILE411`), **WHD** (`ARG578`), and **HD2/solvent-edge region** (`LEU628`, `GLU629`, `MET661`, `ASP662`). `ALA227`, `ILE411`, and `ARG578` are core binding anchors for NP3-146 (`PMID:35081900`). **No Tanimoto overlap:** mizolastine's 2-aminobenzimidazole–piperidine–pyrimidinone core (`max_tanimoto = 0.175`) is chemically orthogonal to MCC950/CRID3 (`CHEMBL4288808`).

---

## 3. Target Novelty & Pharmacology Cross-Check

- **Direct NLRP3 Novelty (`CHEMBL1741208`):** EuropePMC `TITLE_ABS:"mizolastine"` + `("NLRP3" OR "inflammasome" OR "caspase-1" OR "pyroptosis" OR "IL-1beta")` returned **`0` hits**; ChEMBL contains **`0` NLRP3 bioactivities** for `CHEMBL94454`. Broader full-text EuropePMC (`n = 13`) reflects only incidental co-mentions (e.g., urticaria guidelines/reviews, ocular SLN reviews), not NLRP3 assays.
- **Adjacent Pathway Activity (Weak / Micromolar):** Mizolastine inhibits **5-LOX-linked leukotriene release** — rat AA-induced paw edema (`-44%` at `0.3 mg/kg` PO, H1-independent; inactive in COX carrageenan up to `50 mg/kg`, `PMID:9541729`), TNBS colitis (`0.03–3 mg/kg` PO, `PMID:9541730`), human nasal polyp LTB4/TNF-α (`0.1–10 µM`, `PMID:12359006`), and basophil/lung mast-cell LTC4 (`IC50 = 3.85 ± 0.28` / `3.92 ± 0.41 µM`; fMLP-LTC4 `1.86 µM`, `PMID:14987304`). It represses NF-κB/AP-1 and TNF-α-induced RANTES in A549 cells via H1-dependent and -independent (non-5-LOX) mechanisms (`PMID:18498541`) and downregulates UVB-induced 5-LOX mRNA at `10 µM` (`PMID:16402861`). **Paradox:** at `EC50 = 4.63 µM`, it **enhanced** IgE-mediated histamine (+80%) and IL-4 release from human basophils (`PMID:14987304`).
- **Class / Scaffold Benchmarks:** Safer second-gen H1 antihistamines already show indirect NLRP3 attenuation (loratadine via NRF2/TXNIP in chondrocytes, `PMID:32801633`; ketotifen in EAE/AKI, `PMID:31463682`, `PMID:38776675`; desloratadine in TLR4/NLRP3 renal injury, `PMID:36709911`). Synthetic benzimidazole thiabendazole analogs (`TBZ-09`, `TBZ-21`, `PMID:28146092`) suppress IL-1β via NLRP3 (note: `PMID:35845091` on benzimidazole NLRP3 neuroprotection was **retracted**, `PMID:36386578`). Reference direct NLRP3 leads achieve far higher potency: **BAL-0028** (`IC50 = 25 nM`, `Kd = 104–123 nM`, `PMID:38417632`), **LMT2368** (`IC50 = 0.8 µM`, `PMID:41155878`), and **TH5487** (`IC50 = 1.62 µM`, `PMID:41991983`).

### Primary & Off-Target ChEMBL / Literature Potency Matrix

| Target (`ChEMBL ID`) | Readout | Potency | Assay / Citation |
| :--- | :--- | :--- | :--- |
| Histamine H1 (`CHEMBL231`) | `Ki` / `Kd` / `IC50` | `2.7 nM` / `1.1 nM` / `47 nM` | CHO `[3H]`-pyrilamine (`CHEMBL1154013`); GP cerebellum (`PMID:7612054`) |
| **hERG / Kv11.1 (`CHEMBL240`)** | **`IC50`** (HEK293 patch) | **`350 ± 76 nM` – `441 nM`** | `PMID:11082114` (`τ_off = 72.4 s`), `CHEMBL1135758`/`1154013` |
| hERG / Kv11.1 (`CHEMBL240`) | `IC50` (*Xenopus*) / SPD `AC50` / `Ki` | `3.4 µM` / `3.34 µM` / `7.26 µM` | `PMID:11082114`; `CHEMBL5291721`; dofetilide (`CHEMBL1154013`) |
| NLRP3 (`CHEMBL1741208`) | Experimental activity | **None (0 records)** | Untested in ChEMBL & EuropePMC |
| Muscarinic M1 (`CHEMBL216`) | `Ki` vs. SPD `AC50` | `>10 µM` vs. **`11.0 nM`*** | `CHEMBL1154013` (`PMID:1360807` neg. in humans) vs. `CHEMBL5291721`* |
| CYP3A4 (`CHEMBL340`) / CYP2D6 (`CHEMBL289`) | `IC50` / `Ki` | `>5 µM` / `>20 µM` (`~100 µM` HLM) | `CHEMBL1154013`; `PMID:10597902` (weak perpetrator) |
| PDE3A (`CHEMBL241`) / PDE4D (`CHEMBL288`) | SPD `AC50` | `6.1 µM` / `13.0 µM` | `CHEMBL5291721` (`PMID:37468498`) |
| HTR2B (`CHEMBL1833`) / ADRA2A (`CHEMBL1867`) | SPD `AC50` | `17.0 µM` / `23.0 µM` | `CHEMBL5291721` (`PMID:37468498`) |
| S16 Schwann viability (`CHEMBL612545`) | qHTS `Potency` | `128.2 nM` | `CHEMBL1201862` (unannotated direction; verify AID) |

*\*Flagged anomaly: Novartis SPD (`CHEMBL5291721`, `PMID:37468498`) reports inverted `CHRM1 AC50 = 11.0 nM` and `HRH1 >30 µM`, contradicting classic pharmacology (`Ki = 2.7 nM` H1, `>10 µM` M1) and negative human anticholinergic testing (`PMID:1360807`); likely assay artifact, requires QC check.*

---

## 4. Human Oral PK, Free-Concentration Math & Delivery Assessment

| PK Parameter | Verified Human Value (10 mg PO QD) | Primary Source |
| :--- | :--- | :--- |
| **Oral Bioavailability (`%F`)** | **50–65%** (tablet ~65%); **no advanced formulation needed** | `PMID:15312146`, `PMID:11510627` |
| **Absorption (`Tmax`) / Linearity** | **0.8–1.5 h**; linear PK up to `75 mg` SD | `PMID:8803528`, `PMID:1354949`, `PMID:10209699` |
| **Plasma Protein Binding (`fu`)** | **`>98%` to serum albumin (`fu ≤ 0.02`)** | `PMID:11510627` |
| **Distribution (`Vd`) / BBB** | `1.0–1.4 L/kg` (`Vλ2 = 89.6 L` IV); **rat B/P = `0.0`** (non-CNS) | `PMID:11510627`, `PMID:9408856`, `CHEMBL1154013` |
| **Metabolism & Excretion** | Extensive **hepatic glucuronidation & sulfation** + minor CYP3A4; no major active metabolite; **84–95% feces**, 8–15% urine | `PMID:11510627`, `PMID:15312146` |
| **Clearance / Half-Life (`t1/2β`)** | `CL/F = 6.02 L/h` (`CL_IV = 4.9 L/h`); **`7.3–17.1 h`** (`12.9 h` IV); SS day 2–3 | `PMID:11510627`, `PMID:9408856` |
| **Special Populations** | Renal impairment: **`t1/2β +47%`**; Cirrhosis: **`AUC +50%`**; Elderly: similar PK | `PMID:11510627`, `PMID:8056991` |
| **Pharmacogenetics (`n=24`)** | `UGT1A1*6`, `CYP3A5*3`, `ABCB1 C3435T`: no significant PK impact | `PMID:29702735` |
| **Skin Blister Fluid (`10 mg`)** | `Cmax = 21.8 ng/mL` (`50.4 nM`, `tmax = 10 h`, 5.7% of plasma) | `PMID:8803528` |

### Unbound Concentration (`Cmax,u`) vs. Target & hERG Safety Math (`MW = 432.50`)

- **10 mg QD (`Cmax,total = 280–380 ng/mL` = `647–879 nM`):** At `fu = 0.02`, **`Cmax,u = 13.0–17.6 nM`** (`6.5–8.8 nM` if `fu = 0.01`).
  - *PK/PD internal validation:* Human wheal/flare `IC50` is `21.1–43.9 ng/mL` total (`48.8–101.5 nM`, `PMID:11180025`) = **`1.0–2.0 nM` unbound** (`fu = 0.02`), precisely matching `H1 Kd = 1.1 nM` / `Ki = 2.7 nM` (`Cmax,u / H1 Ki = 4.8–6.5×`).
- **vs. Hypothetical NLRP3 `IC50`:** Even at an optimistic `100 nM`, `Cmax,u / IC50 = 0.13–0.18×` (**5.7–7.7× short**). At typical hit potencies of `0.5–5 µM`, `Cmax,u / IC50 = 0.0026–0.035×` (**28×–386× short**).
- **vs. hERG `IC50` (`350 nM`, HEK293, `PMID:11082114`):**

| Exposure Scenario | `Cmax,total` | `Cmax,u` (`fu = 0.02`) | `hERG(350 nM) / Cmax,u` | Redfern (`≥30×`) |
| :--- | :---: | :---: | :---: | :---: |
| 10 mg QD (lower study mean, `280 ng/mL`) | `647 nM` | `13.0 nM` | **`27.0×`** (`54.1×` if `fu=0.01`) | **FAIL** at `fu=0.02` |
| 10 mg QD (`380 ng/mL`, `PMID:8803528`) | `879 nM` | `17.6 nM` | **`19.9×`** (`39.8×` if `fu=0.01`) | **FAIL** at `fu=0.02` |
| 2× exposure (CYP3A4 DDI / cirrhosis) | `1.29–1.76 µM` | `25.9–35.1 nM` | **`10.0×–13.5×`** | **FAIL (High Risk)** |
| 4× exposure (`40 mg` QD, chase NLRP3) | `2.59–3.51 µM` | `51.8–70.3 nM` | **`5.0×–6.8×`** | **FAIL (Severe TdP Risk)** |

*Delivery note:* Formulation optimization (liposomal/phytosome/sublingual) would **not** fix this liability because oral `%F` is already `50–65%`; increasing systemic `Cmax,u` directly worsens cardiac repolarization risk.

---

## 5. Comprehensive Clinical Safety & Regulatory Table

| Safety Domain | Verified Finding & Severity | Source / Citation |
| :--- | :--- | :--- |
| **hERG / QT / TdP** | **HIGH RISK for repurposing:** HEK293 `IC50 = 350–441 nM` (`<30×` margin at `fu=0.02`). Although healthy-volunteer ECGs up to `75 mg` SD / `40 mg` QD showed no mean QTc excess (wide 95% CIs; fast `τ_off = 72.4 s` vs. astemizole `1361 s`), **contraindicated** in cardiac disease, arrhythmias, bradycardia, hypokalemia & with QT drugs. **US FDA Caprelsa label lists mizolastine as QT/TdP-inducing.** FAERS: `QT prolonged` (`12262586`, polypharmacy). | `PMID:11082114`, `PMID:10336575`, `PMID:10444239`, `PMID:18020585`, OpenFDA Caprelsa SPL |
| **CYP3A4 / DDI** | **CONTRAINDICATED** with ketoconazole & erythromycin (↑`Cmax`/`AUC`, unchanged `t1/2β` → first-pass inhibition); Class I/III antiarrhythmics. Increases theophylline `Cmin`/`AUC` & digoxin `Cmax`/`Cmin` (AUC unchanged). Weak CYP perpetrator itself (`IC50 ~100 µM`). | `PMID:11510627`, `PMID:10597902`, `PMID:18020585` |
| **Hepatotoxicity / DILI** | **MODERATE–HIGH CONCERN:** 2 published clinical cases of Mizollen hepatotoxicity; 2 acute cytolytic DILI references indexed (`0%` CT freq; 0 severe/cirrhosis). Contraindicated in hepatic impairment. FAERS: `HEPATITIS CHOLESTATIC` (`n=5`; broad dataset confounded by polypharmacy). | `PMID:11910997`, `PMID:15646539` (`CHEMBL3137667`), `PMID:20014752`, `PMID:18020585`, OpenFDA FAERS |
| **Cytotoxicity / Off-target** | Unannotated S16 Schwann qHTS hit `128.2 nM` (`CHEMBL1201862`); Geminin `6.0–18.8 µM`, TDP1 `10.6 µM`. Common clinical AEs (`10 mg`): drowsiness `7%`, fatigue/dry mouth/appetite `2%`. Basophil histamine/IL-4 enhancement at `4.6 µM` (`PMID:14987304`). | `CHEMBL1201862`, `PMID:18020585`, `PMID:14987304` |
| **CNS / Elderly Use** | Non-sedating at `10 mg` QD (young & elderly 66–77 y; no driving/alcohol/lorazepam impairment); transient sedation at `≥30 mg`. Renal impairment `t1/2 +47%`. | `PMID:8056991`, `PMID:7756096`, `PMID:10444231`, `PMID:1354949` |
| **Genotox / Carc. / Repro.** | Specific Ames/rodent carcinogenicity/teratogenicity values **not retrieved** in open API abstracts (gap noted); review finds no human tumor-growth signal for 2nd-gen antihistamines. | `PMID:10348091` |
| **Regulatory / Market Access** | **NOT US FDA-approved** (`drugsfda` 404). Prescription-only (`Rx`) in Europe/UK (`BNF` ref, Mizollen 10 mg; **not OTC**). Phase 1 generic BE completed in China (`NCT01928316`, Xian-Janssen, 2009). Commercial research powders widely sold; ChEMBL `drug_warnings = 0` (reflects EU launch, not absence of contraindications). | OpenFDA, `NCT01928316`, ChEMBL `CHEMBL94454` |

---

## 6. Translation Recommendation & Next Steps

- **Do NOT advance mizolastine itself** for chronic daily or pulse NLRP3 repurposing (`REJECTED_CLINICAL_SAFETY`). In healthy aging populations, an anti-inflammatory repurposing candidate with zero NLRP3 experimental proof, poor BBB entry, hepatic injury reports, CYP3A4/cardiac contraindications, and a `<30×` hERG margin fails risk–benefit triage — especially when safer approved H1 antihistamines (cetirizine, desloratadine, loratadine) exist.
- **Optional Bench-Only Follow-Up (Low Priority):** Because the benzimidazole–piperidine–pyrimidinone core is novel versus MCC950 (`max_tanimoto = 0.175`), if resources permit, re-dock the **canonical `4(3H)-pyrimidinone` tautomer** and run a single cell-free NLRP3 ATPase / THP-1 IL-1β assay (`≤10 µM`) strictly to test whether the scaffold merits **hERG-attenuating medicinal chemistry** (precedent: `PMID:19553115`) rather than drug repurposing.