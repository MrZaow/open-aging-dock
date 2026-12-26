# Tier 1 Primary Audit — Eravacycline (`BROAD_01656`) vs. NLRP3 (`CHEMBL1741208`)

**Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Fit Classification:** `REJECTED_CLINICAL_SAFETY` *(unsuitable for `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` aging-target repurposing)*  
**Target:** NACHT, LRR and PYD domains-containing protein 3 (NLRP3), `CHEMBL1741208`, UniProt `Q96P20` (1,036 aa)  
**Candidate:** Eravacycline (TP-434; Xerava®), `CHEMBL1951095`, PubChem CID `54726192`, DrugBank `DB12329`  
**Primary Ground:** Last-resort, IV-only hospital fluorocycline antibiotic (`NDA211109`) with poor oral absorption (`%F ~28%` human, `1.7%` rat; failed IV-to-oral Phase 3 cUTI), poor BBB penetration, strong MDR-resistance/dysbiosis risk, mammalian mitoribosome (OXPHOS) toxicity, emerging real-world hypofibrinogenemia/coagulopathy (`22.6%` cohort; FAERS ROR `73.74`) and hyperbilirubinemia (`61.5%`), high-MW/high-TPSA non-drug-like NLRP3 docking hit (`LE = 0.23 kcal/mol/HA`), and zero experimental NLRP3 binding validation.

---

## 1. Chemical Identity, Physicochemistry & Access

| Attribute | Verified Value | Source |
| :--- | :--- | :--- |
| **Free Base CAS / UNII** | `1207283-85-9` / `07896928ZC` | Wikidata `Q15410941`; NCIT `C171907` |
| **Dihydrochloride CAS / UNII** | `1334714-66-7` / `WK1NMH89VJ` *(API in Xerava®)* | Wikidata `Q27292680`; NCIT `C169957`; FDA `NDA211109` |
| **Formula / MW** | `C27H31FN4O8` / `558.56 Da` *(diHCl salt: `631.5 Da`)* | ChEMBL `CHEMBL1951095`; FDA `NDA211109` |
| **InChIKey** | `HLFSMUUOKPBTSM-ISIOAQNYSA-N` | ChEMBL `CHEMBL1951095` |
| **ALogP / TPSA** | `0.29` / `193.73 Å²` | ChEMBL `CHEMBL1951095` |
| **HBD / HBA / RotB / HA** | `6` / `10` / `5` / `40` (`2` Lipinski Ro5 violations) | ChEMBL `CHEMBL1951095` |
| **QED** | `0.22` (ChEMBL) / `0.2589` (task pipeline) | ChEMBL / Task JSON |
| **Regulatory & Access** | Rx-only, **IV hospital drug** (`NDA211109`, approved `2018-08-27`, Tetraphase Pharmaceuticals); 50 mg & 100 mg eq. base vials (`NDC 71773-050-05`, `71773-100-05`); **no ANDA generics, not OTC** | Drugs@FDA; FDA label (`effective_time 2026-11-04`) |

Eravacycline is a synthetic C7-fluoro, C9-pyrrolidinoacetamido sancycline derivative (third-generation fluorocycline) approved strictly for complicated intra-abdominal infections (cIAI) in adults (`PMID:31944332`). It is **not** available OTC or as a cheap generic; newer MDR-reserve IV antibiotics carry substantially higher acquisition costs (2–60× older generic comparators depending on indication; `PMID:33594649`). Research-grade chemical powder (free base `1207283-85-9` / diHCl `1334714-66-7`) is available solely for laboratory use. *Note:* The task SMILES encodes the diketo tautomer, whereas ChEMBL canonicalizes the tautomerically equivalent dienol form.

---

## 2. Novelty & ChEMBL Pharmacology Audit

- **Direct NLRP3 Novelty — HIGH (Zero Prior Evidence):** Pre-fetched PubMed novelty returned `0` hits. Independent EuropePMC queries returned `46` co-mention hits for `eravacycline AND (NLRP3 OR inflammasome OR pyroptosis OR IL-1beta)` and `9` for inhibitor phrasing; inspection confirmed **no experimental study** showing eravacycline directly binds or inhibits NLRP3 (hits are broad AMR/infection reviews such as `PMID:39062497`, `PMID:40447846`, and `PMID:39877071`). ChEMBL `CHEMBL1741208` contains `1,334` NLRP3 `IC50` records and **0 records** for `CHEMBL1951095`.
- **Adjacent Non-Antibiotic Repurposing:** Recent studies report eravacycline disrupts anti-IFN-γ autoantibody–cytokine complexes (`PMID:42031327`, 2026), impairs mitochondrial respiration in differentiated thyroid cancer cells (`PMID:42068240`, 2026), and downregulates mutant p53/POLK in PDAC models (`PMID:42418827`, 2026). Legacy tetracyclines (e.g., minocycline) indirectly suppress NF-κB/NLRP3 neuroinflammation (`PMID:42435091`, 2026), distinct from direct NACHT-domain binding.
- **Canonical Pharmacology (`CHEMBL1951095`, 66 records):** Only one curated molecular mechanism exists: **bacterial 70S ribosome inhibitor** (`CHEMBL2363135`), *E. coli* coupled transcription/translation **`IC50 = 620 nM` (`pChEMBL = 6.21`)** (`CHEMBL1949621`, `PMID:22148514`). No curated mammalian GPCR, kinase, ion-channel, or protease off-target `IC50`/`Ki` values appear in ChEMBL.
- **NLRP3 Benchmark Potencies (`CHEMBL1741208`):** Selective sulfonylurea tool inhibitor **CRID3/MCC950 (`CHEMBL3183703`)**: `IC50 = 5.0–8.1 nM` (`pChEMBL = 8.09–8.30`). Oral Phase 2 inhibitor **dapansutrile (`CHEMBL3989943`)**: `IC50 = 1,000 nM` (`pChEMBL = 6.00`).

---

## 3. Structural Docking & SAR Skepticism

Docking scores: **consensus `-9.351 kcal/mol`** (`conf1: -9.594`, `conf2: -9.109`), `14` contacts (`6` polar), `max_tanimoto = 0.1667`. Contact residues (`ALA227_A, ALA228_A, PRO352_A, ILE411_A, PHE575_A, ARG578_A, SER626_A, LEU628_A, GLU629_A, ASP662_A`) map to the canonical **ADP-adjacent NACHT–LRR allosteric cleft** crystallized with potent sulfonylurea inhibitors in PDB **`7ALV`** (`2.84 Å`, `PMID:34687713`), **`7PZC`** (`3.9 Å`, CRID3, `PMID:35114687`), and **`8ETR`** (`3.5 Å`, GDC-2394, `PMID:36279149`), vs. active ATP-bound disk **`8EJ4`** (`3.4 Å`, `PMID:36442502`).

**Critical Med-Chem Caveats:**
1. **Size/Polarity Inflation & Poor Ligand Efficiency:** At `40` heavy atoms, **`LE = 9.351 / 40 = 0.234 kcal/mol/HA`** (well below the `≥0.30` medicinal-chemistry threshold). Large, poly-enolic, polar scaffolds (`10` HBA, `6` HBD, `TPSA = 193.7 Å²`) routinely score `-8.5` to `-10 kcal/mol` via nonspecific electrostatic/hydrogen-bonding terms in empirical docking functions without genuine binding affinity.
2. **Missing Specificity Clamp:** High-affinity CRID3/MCC950 analogs anchor an anionic sulfonylurea into the Walker A motif sandwiched between basic residues including `ARG578` (`PMID:35114687`). Eravacycline lacks this pharmacophore; its β-diketone/enol chelate motifs preferentially bind divalent cations (`Mg²⁺`/`Ca²⁺`) and ribosomal RNA.
3. **MD Status:** Unverified (`md_verdict = null`; no stability or MM/GBSA confirmation).

---

## 4. Human PK, Oral Bioavailability & Free-Concentration Analysis

| PK Parameter / Regimen | Total `Cmax` | `fu` (Protein Binding) | Unbound `Cmax,u` | `AUC0–12` / `Cavg,u` | Key Notes / Source |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **IV `1 mg/kg q12h`, Day 1** | `2,125 ng/mL` (`3.80 µM`) | `0.10–0.21` (`79–90%` bound) | **`380–799 nM`** | `4,305 ng·h/mL` / `64–135 nM` | FDA `NDA211109` Sec. 12.3 (healthy adults, 60-min inf.) |
| **IV `1 mg/kg q12h`, Day 10 SS** | `1,825 ng/mL` (`3.27 µM`) | `0.10–0.21` (`79–90%` bound) | **`327–686 nM`** | `6,309 ng·h/mL` / `94–198 nM` | FDA `NDA211109` (~45% accumulation; **`t1/2 = 20 h`**, **`Vss = 321 L`**) |
| **IV `1 mg/kg` single (microdialysis)** | — | Direct unbound ISF | — | `fAUC0–12 = 251 ng·h/L` / **`37.4 nM`** (plasma) | `PMID:43062011` (`n=10`); muscle `52.1 nM`, subcutis `25.7 nM` |
| **IV `1.5 mg/kg q24h` (ChEMBL)** | `~1,900 ng/mL` (`3.40 µM`) | `0.21` (`79%` bound) | **`~714 nM`** (`340` at `fu=0.10`) | *`7.9` µg·h/mL†* | `CHEMBL3868582` / `PMID:27469981` (`CL = 17.8 L/h`, `t1/2 = 10 h`) |
| **PO `100 mg q12h` (ChEMBL)** | `~160 ng/mL` (`286.5 nM`) | `0.21` (`79%` bound) | **`28.6–60.2 nM`** | *`3.1` µg·h/mL†* | `CHEMBL3868582` / `PMID:27469981` (**`%F = 28%`**) |
| **Rat PO `10 mg/kg`** | — | — | — | `AUClast = 295 ng·h/mL` | `PMID:22148514` (**`%F = 1.7%`**, `t1/2 = 6.9 h` PO / `4.0 h` IV) |

*†Data-curation flag:* `CHEMBL3868582` lists `AUC` values `7.9` and `3.1` labeled `ng·h/mL`, an apparent **1,000× unit-conversion error** for `µg·h/mL` given `Cmax = 3.40 µM` (`1,900 ng/mL`).

- **Oral Delivery Failure:** Poor human oral bioavailability (`%F = 28%`; rat `1.7%`) stems from high `TPSA` (`193.7 Å²`), `6` HBD, `MW = 558.6 Da`, **P-gp efflux** (FDA label 12.3), and GI cation chelation. In pivotal **IGNITE2 (`NCT01978938`)**, IV-to-oral eravacycline failed non-inferiority vs. levofloxacin in cUTI (as did IV IGNITE3, `NCT03032510`; FDA label Sec. 14.2), aborting oral commercialization. Reformulation (phytosome/liposomal/sublingual) would **not** resolve systemic antibacterial toxicity or antibiotic stewardship barriers.
- **Metabolism, Excretion & DDI:** Eliminated via **CYP3A4 and FMO-mediated oxidation** (not major UGT/SULT glucuronidation/sulfation), with `[14C]` mass balance recovering `34%` in urine (`20%` unchanged) and `47%` in feces (`17%` unchanged; `PMID:30559132`, FDA label 12.3; `Vss = 217–321 L`). Strong CYP3A inducer rifampin lowers AUC `35%` (`+54% CL`, necessitating `1.5 mg/kg q12h`); itraconazole raises AUC `32%` (`-32% CL`). Eravacycline is a **P-gp, OATP1B1, and OATP1B3 substrate**, but does **not** inhibit or induce major CYPs (`1A2, 2B6, 2C8, 2C9, 2C19, 2D6, 3A4/5`) or inhibit BCRP, BSEP, OATP1B1/3, OAT1/3, OCT1/2, or MATE1/2-K. Severe hepatic impairment (Child-Pugh C) doubles AUC (`+110.3%`); ESRD has negligible effect (`-4.0%`).
- **Tissue & BBB/CNS Penetration:** Excellent pulmonary/soft-tissue partitioning (ELF/free-plasma `AUC0–12 = 4.0` in HAP/VAP patients, `PMID:42580605`; model ratio `8.26`, `PMID:39878492`; muscle/plasma `1.55`, `PMID:43062011`). **Poor BBB penetration** (`MW > 550`, `TPSA = 194 Å²`, P-gp substrate); intracranial CRAB infections required *intrathecal* salvage dosing (`2–5 mg/day`, `PMID:42266956`).
- **Free-Concentration Math (`Cmax,u` vs. Potency):** Nominal `exp(−9.351 / RT)` at `298.15 K` gives `139.8 nM` (`92.8–210.4 nM` across poses), **strictly an empirical scoring transform, not true ΔG**. Realistic false-positive/weak-repurposing potency (`IC50 = 1–10 µM`) yields **`Cmax,u / IC50 = 0.03–0.69×`** at approved IV SS (`327–686 nM`) and **`0.003–0.06×`** orally (`28.6–60.2 nM`) — insufficient for sustained target engagement. Critically, **on-target bacterial 70S ribosome `IC50 = 620 nM`** lies *inside* the IV `Cmax,u` range (`0.53–1.11×`), guaranteeing antimicrobial/mitochondrial exposure before any plausible NLRP3 blockade.

---

## 5. Clinical Safety, Toxicology & Regimen Fit Assessment

| Safety / Tox Domain | Evidence & Quantitative Risk | Severity |
| :--- | :--- | :--- |
| **Boxed Warning / Genotox / QTc** | **No FDA Boxed Warning**; genotoxicity battery negative (mammalian cell, clastogenicity, in vivo rat micronucleus); **negative TQT study** (`NCT01941446`, `1.5 mg/kg` IV single dose, FDA label 12.2) | **Low** |
| **Coagulopathy / Hypofibrinogenemia** | **`22.6%` (7/31)** developed fibrinogen `<2.0 g/L` (median onset 4 d, nadir 8 d, D-dimer ↑; `PMID:43043403`); severe `<35 mg/dL` case (`PMID:42181451`); FAERS (`PMID:42618637`, `n=158`): fibrinogen ↓ **`ROR = 73.74` (42.95–126.60)**, `n=29` in 299 total OpenFDA reports; `PMID:42327540` | **HIGH** |
| **Hepatobiliary / Hyperbilirubinemia / DILI** | Early LiverTox (`PMID:31643186`): low transaminase rises, no confirmed DILI. **2026 ICU cohort (`PMID:41635481`, `n=48`):** total bilirubin `≥42 µmol/L` in **`61.5%` (eravacycline) vs. `20.0%` (tigecycline)**; FAERS hypertransaminasemia **`ROR = 58.42`** (`n=10`), lactic acidosis **`ROR = 57.80`** (`n=11`); Child-Pugh C AUC `+110.3%` | **HIGH** |
| **Mitochondrial / Immune OXPHOS Toxicity** | Third-gen tetracyclines bind human **55S mitoribosomes**; tigecycline inhibits OXPHOS complexes I/III/IV and T-cell proliferation at `5–10 µM` (`PMID:40312422`); eravacycline directly impairs respiration in DTC cells (`PMID:42068240`). Unfavorable for chronic aging/immunosenescence | **HIGH** |
| **Repeat-Dose Preclinical & Class Toxicity** | 13-week rat/dog/monkey: **marrow hypocellularity, pancytopenia, lymphoid depletion (spleen/thymus/nodes), GI toxicity, histamine response, irreversible bone discoloration** (FDA 13.2). Phase 3 cIAI (`n=520`): infusion-site `7.7%`, nausea `6.5%`, vomiting `3.7%`, acute pancreatitis/necrosis `<1%` (`n=11` FAERS). Tooth discoloration, enamel hypoplasia, bone-growth inhibition, pseudotumor cerebri, CDAD, anaphylaxis | **HIGH** |
| **Carcinogenicity / Repro / Fertility** | Carcinogenicity **not conducted** (class rat tumors: oxytetracycline adrenal/pituitary, minocycline thyroid). Male rat sperm count/motility ↓ & testicular lesions above `0.65 mg/kg/d` (`~1.5×` AUC). Embryo-fetal toxicity & placental transfer (`6.3–8.6×` AUC) | **Moderate–High** |
| **AMR / Microbiome Stewardship** | Broad-spectrum reserve antibiotic active vs. CRE, CRAB, VRE, ESBLs (`FDA Sec. 1.2 / 5.7`, `PMID:41575374`). Chronic/pulse sterile-inflammation dosing is **ethically and clinically unacceptable** due to MDR selection and gut dysbiosis | **Disqualifying** |

*Note on Phase 3 Efficacy Context:* `IGNITE1` (`NCT01844856`, cIAI: `191/220 = 86.8%` vs. ertapenem `198/226 = 87.6%`) and `IGNITE4` (`NCT02784704`, cIAI: `177/195 = 90.8%` vs. meropenem `187/205 = 91.2%`) support short **4–14 day IV** courses solely for severe MDR bacterial infections—not multi-year geroprotection. Ongoing trials (`NCT06794541`, `NCT05537896`, `NCT06440304`, `NCT02135302`, `NCT02135276`, `NCT01989949`) are exclusively infectious-disease/PK studies.

---

## 6. Final Verdict & Actionable Disposition

**Disposition: `REJECTED_CLINICAL_SAFETY`** (do **not** advance eravacycline to chronic/pulse translational aging studies).
- Every translational gate fails: IV-only reserve antibiotic, poor oral/BBB permeability (`%F ~28%`, P-gp, `TPSA 194 Å²`), severe antimicrobial-stewardship conflict, human 55S mitoribosome/OXPHOS liability, emerging hypofibrinogenemia (`22.6%`; FAERS `ROR 73.74`) and hyperbilirubinemia (`61.5%`), lack of generic/OTC access, poor docking `LE` (`0.23`), and zero NLRP3 bioactivity data.
- **Strictly Optional Mechanistic Note:** If tested purely in vitro as a scaffold probe (recombinant NLRP3 NACHT ATPase/DSF + THP-1 IL-1β with OXPHOS/viability counter-screen alongside `CHEMBL3183703` MCC950), any genuine hit would require de novo redesign into a non-antibacterial chemically modified tetracycline (CMT) lacking the C4-dimethylamino ribosomal pharmacophore—an inferior starting point compared with proven oral sulfonylurea/pyrazole NLRP3 scaffolds (`CHEMBL3183703`, `CHEMBL3989943`).