# Tier 1 Primary Audit: Mebendazole (`BROAD_02683` / `CHEMBL685`) vs. 15-PGDH (`CHEMBL1293255`)

## 1. Executive Verdict & Regimen Classification
- **Overall Audit Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen & Safety Classification:** **`INTERMITTENT_PULSE_ONLY`** *(unsuitable for chronic daily geroprotective dosing without hematologic/hepatic monitoring and biochemical validation)*
- **Summary:** Mebendazole (`CHEMBL685`, PubChem CID `4030`, CAS `31431-39-7`) is an FDA-approved oral benzimidazole anthelmintic (`max_phase = 4.0`, `black_box_warning = 0`) with strong consensus docking (`-10.014 kcal/mol`) and low structural similarity (`max_tanimoto = 0.2429`) to known 15-PGDH inhibitors. However, there is **zero published experimental evidence** linking mebendazole to human 15-PGDH (`UniProt: P15428`, `PGDH_HUMAN`) inhibition, **no MD stability data (`md_verdict: null`)**, very low/erratic human oral bioavailability (`~10–22%`), high plasma protein binding (`90–95%`), and known chronic-dosing risks (neutropenia/agranulocytosis, hepatotoxicity) linked to its primary **tubulin inhibitor** pharmacology.

---

## 2. Structural Fit & Target Novelty
- **Target Context:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH` / `HPGD`, `UniProt: P15428`, `CHEMBL1293255`) is a validated "gerozyme" that degrades PGE2; small-molecule 15-PGDH inhibition promotes muscle regeneration and counteracts sarcopenia and osteoarthritis (`PMID:43176735`, `PMID:42228536`, `PMID:43097690`, `PMID:42000627`).
- **Docking & Novelty:**
  - Consensus score `-10.014 kcal/mol` (Conf1 `-10.223 kcal/mol`, Conf2 `-9.806 kcal/mol`), `14` contacts (`3` polar) engaging `SER138_A, LEU139_A, MET143_A, GLN148_A, PRO183_A, GLY184_A, PHE185_A, ILE190_A, LEU191_A, NAD302_A` (catalytic/cofactor pocket).
  - `max_tanimoto = 0.2429` relative to known ChEMBL `CHEMBL1293255` inhibitors (e.g., `CHEMBL590265` `IC50 = 31.0 nM`, `CHEMBL599406` `IC50 = 51.0 nM`, `CHEMBL610221` `IC50 = 60.0 nM`, `CHEMBL599407` `IC50 = 274.0 nM`).
  - **PubMed & ChEMBL Novelty Check:** Pre-fetched PubMed and EuropePMC searches found **0 publications** demonstrating direct 15-PGDH enzymatic inhibition or modulation by mebendazole (`PMID:40862737`, `PMID:35721972`, `PMID:32124955` discuss general oncology/repurposing rather than 15-PGDH enzyme assays). ChEMBL lists **0 bioactivities** for `CHEMBL685` on `CHEMBL1293255`.

---

## 3. ChEMBL Pharmacology & Off-Targets
- **Primary Annotated Mechanism (`CHEMBL685`):** **Tubulin inhibitor** (`CHEMBL2364704`, `CHEMBL2364705`).
- **Recorded Human Bioactivities (ChEMBL):** Only one human assay record below 50 uM: `Cytochrome P450 1A2` (`CHEMBL3356`, `AC50 = 3981.07 nM` / `~3.98 uM`).
- **Implication:** Any 15-PGDH activity is unverified; furthermore, systemic concentrations high enough to engage low-potency off-targets risk on-target mammalian microtubule disruption in rapidly dividing tissues (bone marrow, GI epithelium).

---

## 4. Human Oral Bioavailability, PK & Dose Realism
- **Oral Absorption (`%F`) & First-Pass Metabolism:** Oral bioavailability is poor (`~10–22%`, typically `~17–20%`) due to very low aqueous solubility and extensive hepatic CYP-mediated first-pass metabolism into inactive amino/hydrolyzed metabolites (`PMID:43093735`, `PMID:40871089`). Elimination half-life `t1/2` is `~3–6 h`; fecal excretion predominates (`2–5%` urinary).
- **Food Effect & Formulation:** Co-administration with a high-fat meal increases systemic AUC and `Cmax` multi-fold (`Tmax ~2–4 h`). Solubility-enhanced prodrugs and nano-formulations are under active study to overcome poor exposure (`PMID:43093735`, `PMID:40871089`).
- **Clinical `Cmax` (Total & Unbound) vs. Predicted Affinity:**
  - MW = `295.29 g/mol`; Plasma Protein Binding = `90–95%` (unbound fraction `fu ≈ 0.05–0.10`).
  - **100 mg oral dose:** Total `Cmax` generally `<= 30 ng/mL` (up to `~37 ng/mL`, `~102–125 nM` total) -> **unbound `Cmax ≈ 5–12 nM`**.
  - **500 mg single chewable dose:** Mean total `Cmax ≈ 14 ng/mL` (`~47 nM`) fasted -> **unbound `Cmax ≈ 2.4–4.7 nM`**; fed (high-fat meal) mean total `Cmax ≈ 56.2 ng/mL` (`~190 nM`) -> **unbound `Cmax ≈ 9.5–19 nM`**.
  - **High-dose chronic oncology/echinococcosis regimens** (`NCT01837862`, `PMID:43184826`, or cimetidine-boosted): Total `Cmax` can reach `100–500 ng/mL` (`~339–1693 nM`) -> **unbound `Cmax ≈ 17–169 nM`**.
  - **PK-Affinity Gap:** While `-10.014 kcal/mol` nominally maps to ~double-digit `nM` affinity, docking scores typically overpredict true biochemical `IC50`/`Ki` by 10–100x. Standard oral doses yield low-nanomolar unbound plasma levels (`~2.4–19 nM`), likely insufficient unless sub-50 nM biochemical potency is confirmed or fed/enhanced-exposure regimens are used.

---

## 5. Clinical Safety & Regimen Assessment
- **Short-Term vs. Chronic Profile:** Single-dose or 3-day anthelmintic regimens have minimal systemic toxicity (mostly mild GI upset). Conversely, **prolonged or high-dose systemic therapy** (required to sustain systemic `Cmax` for tissue targets) triggers FDA label Warnings & Precautions for:
  - **Hematologic Toxicity:** Dose/duration-dependent neutropenia, agranulocytosis, and rare bone marrow aplasia (CBC monitoring mandated for prolonged/high-dose use).
  - **Hepatotoxicity (DILI):** Reversible transaminase elevations and rare acute hepatitis (`PMID:31643915`, LiverTox), requiring baseline and periodic LFT monitoring.
  - **Other Risks:** Severe cutaneous reactions (SJS/TEN) when combined with metronidazole; rare glomerulonephritis on prolonged high-dose therapy; contraindicated in infants `<1 year` (convulsions).
- **Classification Rationale (`INTERMITTENT_PULSE_ONLY`):** Because mebendazole is a tubulin-binding agent with documented marrow suppression and hepatotoxicity during chronic systemic dosing, it is **not** a safe `CHRONIC_DAILY_CANDIDATE` for healthy aging populations. Any repurposing for 15-PGDH/tissue regeneration would strictly require an **intermittent pulse** strategy and prior verification of nanomolar potency (`IC50 << 100 nM`) to maintain a safety margin over tubulin toxicity.

---

## 6. Lab & Regulatory Access
- **CAS:** `31431-39-7` (`PubChem CID 4030`).
- **Clinical/OTC Status:** **Prescription-only (`Rx`)** in the US (Emverm 100 mg chewable; generic tablets), Canada, and most of Europe (not OTC).
- **Lab Supply:** Widely available as a low-cost analytical/pharmacopeial reference standard (Sigma-Aldrich / Merck USP & EP standards, VETRANAL) for **in vitro biochemical validation only** (e.g., recombinant human 15-PGDH `IC50` assay).

---

## 7. Recommended Next Experimental Gate
1. Run MD simulation (`>=100 ns`) on the `15-PGDH` (`P15428`) + `NAD+` + mebendazole complex to verify binding-mode stability (`md_verdict`).
2. Perform a recombinant human `15-PGDH` (`CHEMBL1293255`) enzymatic `IC50`/`Ki` assay (benchmarking against a positive control such as `CHEMBL590265`, `IC50 = 31.0 nM`) before considering cellular PGE2 or pulse-dosing studies.