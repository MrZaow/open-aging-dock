# Tier 1 Primary Audit: Sarafloxacin (`BROAD_03891`) × Soluble Epoxide Hydrolase (`EPHX2` / `sEH`, `CHEMBL2409`)

## Executive Summary & Verdict

- **Verdict:** **`REJECTED_CLINICAL_SAFETY`**
- **Regimen Classification:** **`REJECTED_CLINICAL_SAFETY`** (disqualified for both chronic daily and intermittent pulse human aging regimens)
- **Screening Artifact:** Docking consensus **-11.09 kcal/mol** (`conf1: -11.378`, `conf2: -10.801`; `max_tanimoto = 0.1899`) lacks any experimental support (`0` ChEMBL `CHEMBL2409` records across sarafloxacin and 8 fluoroquinolone analogs; `0` EuropePMC/PubMed novelty hits) and omits both catalytic oxyanion-hole tyrosines (`Tyr383`, `Tyr466`, UniProt `P34913`).
- **Translational Blocker:** Sarafloxacin is **never approved for humans** (historical veterinary poultry fluoroquinolone, Abbott `SaraFlox`, voluntarily withdrawn from the US market on **April 30, 2001** over food-safety/antimicrobial resistance concerns). The BroadHub `"Launched"` annotation reflects discontinued veterinary use, not human regulatory approval (`CHEMBL37858`: `max_phase = 2.0`, `first_approval = null`, `oral = false`; `0` ClinicalTrials.gov studies).
- **Decisive Safety & PK Disqualifiers:** (1) Severe fluoroquinolone class FDA **Boxed Warnings** (tendinopathy/tendon rupture, peripheral neuropathy, CNS toxicity, myasthenia gravis exacerbation, aortic aneurysm/dissection) disproportionately harming elderly populations; (2) **~70–89% unabsorbed oral fraction** exposing colonic flora, yielding a JECFA microbiological ADI of only **0–0.33 µg/kg/day (~23 µg/day for a 70 kg adult)**—**4,300× to 35,000× below** Phase I oral doses (100–800 mg); (3) **complete in vitro blockade of human hepatic uptake transporters OATP1B1 (109.55%) and OATP1B3 (115.57%) at 10 µM** (`PMID:23571415`); and (4) **poor, saturable human oral absorption** with unbound `Cmax,u` far below typical unoptimized micromolar hits and orders of magnitude less potent than picomolar clinical sEH inhibitors (`GSK2256294`, `EC5026`).

---

## 1. Chemical Identity, Regulatory Status & Commercial Access

| Parameter | Verified Value | Source |
| :--- | :--- | :--- |
| **Name / Codes** | Sarafloxacin (`A-56620`, `BROAD_03891`, `SaraFlox®`) | Task JSON; Abbott / WHO FAS 41 |
| **CAS Numbers** | **`98105-99-8`** (free base); **`91296-87-6`** (HCl salt) | PubChem / Vendor records |
| **Identifiers** | `PubChem CID 56208` · `CHEMBL37858` (base) · `CHEMBL542157` (HCl) | ChEMBL API; PubChem |
| **Formula / MW** | `C20H17F2N3O3` / **385.37 g/mol** (HCl: `421.83 g/mol`) | ChEMBL (`CHEMBL37858`) |
| **InChIKey** | `XBHBWNFJWIASRO-UHFFFAOYSA-N` (base); `KNWODGJQLCISLC-UHFFFAOYSA-N` (HCl) | ChEMBL API |
| **Canonical SMILES** | `O=C(O)c1cn(-c2ccc(F)cc2)c2cc(N3CCNCC3)c(F)cc2c1=O` | Verified 100% match to `CHEMBL37858` |
| **Physchem / QED** | `ALogP 2.38`, `TPSA 74.57 Å²`, `HBD 2`, `HBA 5`, `RTB 3`, `Ro5 = 0`, `QED 0.72` | ChEMBL (`CHEMBL37858`) |
| **Human Approval** | **None.** `max_phase = 2.0`, `first_approval = null`, `oral = false`; `0` trials | ChEMBL; ClinicalTrials.gov |
| **Veterinary History** | US FDA **withdrawn April 30, 2001** (Federal Register Vol. 66, No. 83; `NADA 141-017` WSP, `21 CFR 520.2095`; `NADA 141-018` Injection, `21 CFR 522.2095`) due to *Campylobacter* resistance risk. EU CVMP set food-residue MRLs (Annex I, Reg. `1568/98`), **not** human approval. | US Federal Register; EMEA/CVMP |
| **Lab / OTC Access** | **Research/analytical standard ONLY** (e.g., Merck/Sigma-Aldrich VETRANAL®). **Not OTC, not a human Rx generic.** | Sigma-Aldrich / Regulatory |

---

## 2. Target Novelty, ChEMBL Pharmacology & Structural Binding Assessment

- **PubMed / EuropePMC Novelty:** **`0` hits** for `"sarafloxacin" AND ("epoxide hydrolase" OR "EPHX2" OR "sEH")` (both pre-fetched PubMed and live EuropePMC search). Broad keyword overlaps (`7` hits for `fluoroquinolone AND "soluble epoxide hydrolase"`) reflect unrelated medicinal chemistry reviews (halogen bioisosterism, fracture healing, multi-target concepts) rather than any fluoroquinolone sEH inhibition.
- **ChEMBL `CHEMBL2409` (`EPHX2`, 5,243 total activities):**
  - `CHEMBL37858` (sarafloxacin) & `CHEMBL542157` (sarafloxacin HCl): **`0` records** on `CHEMBL2409`.
  - **Class-wide absence:** `0` `CHEMBL2409` records for 8 representative fluoroquinolones checked: ciprofloxacin (`CHEMBL8`), ofloxacin (`CHEMBL4`), levofloxacin (`CHEMBL33`), difloxacin (`CHEMBL542414`), temafloxacin (`CHEMBL2107495`), norfloxacin (`CHEMBL9`), enrofloxacin (`CHEMBL15511`), and moxifloxacin (`CHEMBL1200735`).
- **Benchmark Human sEH Inhibitors vs. Sarafloxacin Pharmacophore:**
  - Authentic clinical/tool sEH inhibitors (`GSK2256294` `CHEMBL3818875`, max_phase `2.0`, `IC50 = 0.027 nM` / `pChEMBL 10.57`, `NCT02006537`, `NCT03318783`, `PMID:26620151`; `EC5026` / `BPN-19186` `CHEMBL4752759`, `Ki < 0.05–0.06 nM`, `IC50 = 0.4 nM` / `pChEMBL 9.40`, `NCT06438471`, `NCT07142044`, `PMID:33550801`; `t-AUCB` `CHEMBL242459`, `IC50 = 0.5–2.0 nM`) are **non-antibacterial 1,3-disubstituted urea or amide transition-state mimics**.
  - On UniProt `P34913` (human bifunctional epoxide hydrolase 2), C-terminal hydrolase catalysis relies on nucleophile **`Asp335`**, proton donor **`Tyr466`**, proton acceptor **`His524`** (with `Asp496` stabilizing the relay), and epoxy-positioning/oxyanion-hole **`Tyr383`**. Urea/amide inhibitors form a signature bifurcated H-bond network engaging **both `Tyr383`/`Tyr466` and `Asp335`**.
  - Sarafloxacin is a **zwitterionic 6-fluoro-1-(4-fluorophenyl)-4-oxo-7-piperazin-1-ylquinoline-3-carboxylic acid** (`max_tanimoto = 0.1899`) lacking this transition-state mimic. Its docked contacts (`ASP335_A, ASP496_A, LEU408_A, LEU428_A, LEU499_A, MET419_A, PHE267_A, PHE387_A, PRO268_A, TRP336_A`) touch the catalytic base/acid floor (`Asp335`, `Asp496`, `Trp336`) and lipophilic wall, but **miss `Tyr383`, `Tyr466`, and `His524` entirely** — consistent with a false-positive electrostatic/hydrophobic pose inside an amphipathic pocket.
- **Verified Primary & Off-Target ChEMBL Bioactivities:**
  - **Primary (Antibacterial, `CHEMBL1123369`, mouse systemic model):** *E. coli* Juhl MIC `0.05 µg/mL` (PO `ED50 = 4.3 mg/kg`, SC `0.6 mg/kg`); *S. aureus* NCTC 10649 MIC `0.12 µg/mL` (PO `6.5 mg/kg`, SC `1.6 mg/kg`); *P. aeruginosa* 5007 MIC `0.39 µg/mL` (PO `21.4 mg/kg`, SC `1.6 mg/kg`).
  - **Human Hepatic Transporters (`CHEMBL3039007`, `PMID:23571415`, `doi:10.1124/mol.112.084152`):** At `10 µM` (CHO uptake assay, sodium fluorescein), **`CHEMBL542157` strongly inhibits `OATP1B1` (`CHEMBL1697668`: `109.55%`) and `OATP1B3` (`CHEMBL1743121`: `115.57%`)** — major DDI and hyperbilirubinemia/statin-myopathy liability.
  - **Other Human qHTS Hits (`CHEMBL542157`, `CHEMBL1201862`):** Prelamin-A/C splicing `2,238.7 nM` (`pChEMBL 5.65`), `TDP1` `14,581–23,715 nM`, `HSD17B4` `25,118.9 nM`, `KDM4E`/`JMJD2E` `25,118.9 nM`, `ALDH1A1` `25,118.9 nM`, `HPGD` `28,183.8 nM`, `VDR` `100,000 nM`. Inactive on `HDAC6` (`CHEMBL1865`, `-10.78%/5.36%`) and `SAMHD1` (`CHEMBL4523507`, `-3.55%` at `5 µM`).
  - **DrugMatrix Safety Panel (`CHEMBL37858`, `CHEMBL1909046`):** `264` total entries; the `200` retrieved rows — including **`hERG` / `KCNH2` (`CHEMBL240`, 2 entries)** — report `"Inhibition < 50% @ 10 uM and thus dose-reponse curve not measured"`.

---

## 3. Quantitative Human & Preclinical Pharmacokinetics + Free-Concentration Math

Human oral data derive from Abbott's unpublished Phase I single-dose escalation study (Granneman 1985, healthy male volunteers aged 20–39 y, summarized in **WHO Food Additives Series 41 / JECFA 50th Meeting, 1998**, INCHEM `v041je03`). Because human plasma protein binding (`fu`) is not publicly reported in that monograph, unbound exposure uses a sensitivity window (`fu = 0.50–0.70`, anchored by duck in vitro mean binding of `39.3%`, range `24.5–56.1%`, i.e., `fu ≈ 0.61`, `PMID:28183350`).

| Regimen / Species | Oral `%F` / Abs. | `Tmax` | Total `Cmax` | Est. `Cmax,u` (`fu = 0.61` [0.50–0.70]) | `t1/2` | Metabolism / Notes |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Human 100 mg PO** (`n=6`, WHO FAS 41) | **27–34%** | 1.5–4 h | 140 ng/mL (**363 nM**) | **221 nM** [182–254 nM] | **9 h** | Saturable absorption; 3'-oxo & ethylenediamine metabolites in urine; major unabsorbed fraction |
| **Human 200 mg PO** (`n=6`, WHO FAS 41) | < 27–34% | 1.5–4 h | 180 ng/mL (**467 nM**) | **284 nM** [234–327 nM] | **9 h** | Sub-proportional exposure; no IV `%F` baseline |
| **Human 400 mg PO** (`n=5`, WHO FAS 41) | Declining | 1.5–4 h | 240 ng/mL (**623 nM**) | **378 nM** [311–436 nM] | **10 h** | ~70% colonic fraction assumed by JECFA ADI formula |
| **Human 800 mg PO** (`n=5`, WHO FAS 41) | **11–13%** | 1.5–4 h | 350 ng/mL (**908 nM**) | **551 nM** [454–636 nM] | **11 h** | Only **2.5× `Cmax` increase** for **8× dose** |
| **Pigs PO / IM** (`PMID:11696079`) | **42.6% PO** / 81.8% IM | — | — | — | 3.4 h IV / 7.2 h PO | Moderate mammalian oral `%F` |
| **Broilers PO** (`PMID:11696079`) | **59.6%** | — | — | — | 2.5–3.9 h | Poultry target species |
| **Muscovy ducks** 10 mg/kg PO (`PMID:28183350`) | **97.6%** | 0.44 h | 2.03 µg/mL (**5.27 µM**) | **3.20 µM** | 6.1 h IV / 8.2 h PO | Mean in vitro PPB **39.3%** |

- **Free-Concentration vs. Hypothetical Affinity & Benchmarks:**
  - The raw docking score (`-11.09 kcal/mol`) maps nominally to `~7.4 nM` (`ΔG = RT ln Kd`, 298 K), which is **purely uncalibrated** and unsupported by any experimental assay.
  - Because `sarafloxacin` lacks a urea/amide transition-state mimic, any real off-target sEH binding would plausibly sit at `≥ 1–10 µM` (if not completely inactive `>100 µM`). Even at the highest single human dose (`800 mg`, where absorption collapses to 11–13%), **`Cmax,u ≈ 551 nM`**, giving `Cmax,u / IC50 = 0.55×` (if `IC50 = 1 µM`) or **`0.055×`** (if `IC50 = 10 µM`) — insufficient for durable target engagement (`>90%` inhibition requires `Cmin,u >> IC50`) compared to `GSK2256294` (`IC50 = 0.027 nM`) and `EC5026` (`Ki < 0.05–0.06 nM`).
  - **Delivery limitation:** Oral absorption in humans is severely limited and non-linearly saturable (`~11–34%`), yet overcoming absorption via a reformulated/liposomal or prodrug derivative would **exacerbate systemic fluoroquinolone toxicity** without solving pharmacophore inadequacy.
  - **BBB / Metabolism:** Fluoroquinolones show variable CNS entry (low radiolabel levels in animal brain; WHO FAS 41) and generally undergo limited CYP biotransformation (with possible phase II glucuronidation at the carboxylic acid and oxidative N-dealkylation/3'-oxo pathways). Sarafloxacin displays relatively low direct CYP1A/3A inhibition compared to ciprofloxacin, though human CYP IC50s are not reported in ChEMBL.

---

## 4. Clinical Safety, Boxed Warnings & Toxicology Matrix

| Safety Domain | Findings & Quantitative Evidence | Risk Level |
| :--- | :--- | :--- |
| **FDA Class Boxed Warnings** | Disabling, potentially irreversible **tendinitis/tendon rupture** (2008; heightened in age ≥60), **peripheral neuropathy** (2013), **CNS effects** (psychosis, anxiety, hallucinations; 2016), **myasthenia gravis exacerbation** (2011), **aortic aneurysm/dissection** (Dec 2018). | **CRITICAL** |
| **Mitotoxicity / ECM Breakdown** | Mammalian **mitochondrial topoisomerase II inhibition** impairs mtDNA replication (`PMID:30169847`, ciprofloxacin), driving ROS, apoptosis, MMP-2/-9 upregulation, and collagen degradation in tendon/aorta. | **HIGH** |
| **Structural Analog Liability** | Closely related Abbott `N1`-aryl fluoroquinolone **temafloxacin** (`Omniflox`) was withdrawn June 1992 after 4 months for **"temafloxacin syndrome"** (immune hemolytic anemia, acute renal failure, hepatic injury, hypoglycemia). | **HIGH** |
| **Preclinical Organ Tox (WHO FAS 41)** | **Articular arthropathy** in young dogs (`125–300 mg/kg/d`, 2 wk; vesicular cartilage lesions at `300 mg/kg/d`) and young adults (`800 mg/kg/d`). **Tubular nephropathy** at high doses. Lowest 90-day dog **NOEL = 5 mg/kg/d** (HED ~`2.7 mg/kg/d` ≈ `189 mg/d` via `Km 20/37`). | **HIGH** |
| **Microbiome & AMR (Chronic)** | Broad-spectrum antibiotic; **~70–89% unabsorbed** in gut. JECFA microbiological **ADI = `0–0.33 µg/kg/d`** (`~23 µg/d` per 70 kg adult; `MIC50 = 0.125 µg/g`) — **~4,300× lower** than a single `100 mg` dose. Severe dysbiosis, *C. difficile*, pan-resistance risk. | **CRITICAL** |
| **Hepatic Transporters / DDI** | **OATP1B1 (`109.55%`) & OATP1B3 (`115.57%`) complete blockade at `10 µM`** (`CHEMBL542157`, `PMID:23571415`); risk of hyperbilirubinemia and severe statin/drug DDIs (exposure margin narrows if locally concentrated in portal blood/liver). | **HIGH** |
| **hERG / QT Prolongation** | DrugMatrix `CHEMBL240`: `<50%` inhibition at `10 µM` (IC50 not reached). However, fluoroquinolones carry class QT/TdP warnings and QSAR alerts. | **MODERATE** |
| **Phototoxicity** | Lacks C-8 halogen (less severe than sparfloxacin/clinafloxacin), yet UVA/UVB absorption generates ROS and retains class photosensitivity risk. | **MODERATE** |
| **Genotox / Carcino / Repro** | In vivo UDS negative; JECFA/FSCJ classify as **non-genotoxic** overall. Negative carcinogenicity in rats (`≤1,500 mg/kg/d`, 104 wk) & mice (`≤3,000 mg/kg/d`, 78 wk early termination from mortality). Non-teratogenic in rats (`≤1,000 mg/kg/d`); maternal/fetotoxicity in rabbits at `75 mg/kg/d`. | **LOW–MOD** |
| **Cytotoxicity (HepG2 / 3T3)** | Comparative fluoroquinolone testing (`doi:10.2478/bvip-2013-0102`, Radko et al. 2013) shows mitochondrial MTT reduction effects mainly upon extended/high-concentration exposure. | **LOW–MOD** |

---

## 5. Final Translation Recommendation

**Do NOT advance `sarafloxacin` (`BROAD_03891`)** to in vitro `EPHX2` screening, MD simulation, or repurposing. It is a **discontinued, never-human-approved veterinary fluoroquinolone** with severe class black-box toxicities in the exact aging demographic targeted by OpenAgingLab, catastrophic chronic gut-microbiome/AMR liability (`>4,300×` above JECFA ADI at minimal dose), complete `OATP1B1/1B3` inhibition at `10 µM`, poor saturable human oral absorption, and zero experimental or pharmacophoric evidence of sEH engagement. For safe `EPHX2` translation, prioritize validated **non-antibacterial urea/amide sEH scaffolds** benchmarked against clinical agents **`GSK2256294`** (`PMID:26620151`) or **`EC5026`** (`PMID:33550801`).