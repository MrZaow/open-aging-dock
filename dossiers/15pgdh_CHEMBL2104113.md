# Primary Translational Audit — Cinuperone (`CHEMBL2104113`) vs. 15-PGDH (`CHEMBL1293255`)

## Executive Decision
- **Verdict:** **`REJECTED_CLINICAL_SAFETY`**
- **Regimen Classification:** **`REJECTED_CLINICAL_SAFETY`** *(unsuitable for `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` aging regimens)*
- **Core Finding:** Cinuperone (`HR 375`, CAS `82117-51-9`) is a **discontinued, unapproved Phase 2 butyrophenone antipsychotic** (Hoechst, 1980s) with **zero published link to 15-PGDH** (true literature novelty), **zero ChEMBL bioactivity records**, **zero ClinicalTrials.gov records**, and **zero human PK publications**. Although its docked pose overlays the genuine `SW209415` inhibitor pocket in human 15-PGDH (`PDB:8CVN`), it lacks the key polar catalytic contacts (`HBD = 0`, `TPSA = 36.4 Å²`) and presents **disqualifying CNS (D2/σ/5-HT) and cardiac (hERG/QT/TdP) class liabilities**. Using approved butyrophenones as quantitative surrogates, achieving even the idealized docking-derived `Kd` (`42–81 nM`) would require **26–66× higher total plasma exposure** than levels causing 70–83% striatal D2 occupancy, severe EPS, and hERG-mediated QTc prolongation—directly violating geriatric safety and even **contraindicating Parkinson's disease** neuroprotection where 15-PGDH inhibition is actively pursued (`PMID:42398271`).

---

## 1. Compound Identity, Regulatory Status & Commercial Access

| Field | Verified Value | Source |
| :--- | :--- | :--- |
| **Name / Codes** | Cinuperone (INN); `HR 375`; `4'-fluoro-4-[4-(3-isoquinolyl)-1-piperazinyl]butyrophenone` | PubChem `CID 133832`, ChEMBL `CHEMBL2104113` |
| **CAS / UNII / DSSTox** | **`82117-51-9`** / `072Z5ZP2FI` / `DTXSID30231567` | PubChem, FDA GSRS (`status: approved` = UNII curation only, **not** drug approval) |
| **InChIKey** | `YLCFZLMWTUMGKY-UHFFFAOYSA-N` | ChEMBL & PubChem |
| **Formula / MW** | `C23H24FN3O` / `377.46 Da` (ChEMBL), `377.5 Da` (PubChem) | ChEMBL / PubChem |
| **Physicochemical** | `XLogP = 4.5` (`ALogP = 4.16`), `TPSA = 36.4 Å²`, `HBD = 0`, `HBA = 4–5`, `RotB = 6`, `3` aromatic rings, `28` heavy atoms, `QED = 0.6046`, `Ro5 viol. = 0`, `NP-likeness = -1.52` | PubChem / ChEMBL |
| **Clinical / Regulatory** | `max_phase = 2.0` (ChEMBL); **0 Drugs@FDA / openFDA label records**, **0 ClinicalTrials.gov studies**, discontinued | ChEMBL, openFDA, CT.gov |
| **OTC / Generic Status** | **Not OTC; no human generic drug available.** Specialty research chemical only (51 PubChem SIDs) | openFDA, PubChem |
| **Verified Lab Vendors** | MedChemExpress (`HY-W754019`), Toronto Research Chemicals (`TRC-C182170`, `TRC-C182170-100MG`), AAA Chemistry (`AR-1I2358`), ChemBank/PDSP (`PDSP1_000018`, `PDSP2_000018`), ZINC (`ZINC31425112`) | PubChem SID records |
| **Patent Xrefs (note)** | Hoechst-era `US4590273` plus 163 PubChem-linked PatentIDs (e.g., `WO2007047978A2`, `US10463611B2`, `WO2025031979A1`); formal FTO outside Tier 1 scope | PubChem xref API |

---

## 2. Target Biology & PubMed/EuropePMC Novelty Check

- **Target:** Human 15-hydroxyprostaglandin dehydrogenase `[NAD(+)]` (`HPGD`, `CHEMBL1293255`, UniProt `P15428`, 266 aa; active-site proton acceptor `TYR151`, substrate sites `SER138`, `GLN148`).
- **Aging Relevance:** 15-PGDH ("gerozyme") is upregulated in aged tissues and degrades PGE2. Its inhibition rejuvenates aged skeletal muscle (`PMID:33303683`, *Science* 2021), NMJ synapses (`PMID:37820010`), hematopoietic stem cells (`PMID:40608981`), articular cartilage/OA (`PMID:41308124`, *Science* 2026), BBB integrity in AD/TBI (`PMID:40397680`), and **Parkinson's disease (PD)** models (`PMID:42398271`, *Redox Biol* 2026). **Benchmark clinical agent:** **MF-300** (in human clinical trials for peripheral indications, `PMID:42398271`, `PMID:43176735`).
- **Novelty Verification:**
  - **PubMed & EuropePMC:** Exhaustive queries crossing `(cinuperone OR "HR 375" OR "HR-375" OR "82117-51-9")` and butyrophenone class analogs (`haloperidol`, `azaperone`, `fluanisone`, `droperidol`, `spiperone`, `arylpiperazine`) against `("15-PGDH" OR HPGD OR "15-hydroxyprostaglandin")` returned **0 genuine hits** (apparent `HR 375` hits were false positives such as heart rate 375 bpm, `PMID:33206555`, or wheat transcriptomics, `PMID:28935260`).
  - **ChEMBL & PubChem BioAssay:** **`0` recorded bioactivities** for `CHEMBL2104113` against `CHEMBL1293255` or any other target. Only PubChem `AID 2062` (GLIDA Class A aminergic GPCR ligand curation, `L000773`) lists cinuperone as active—confirming GPCR liability, not oxidoreductase activity.
  - **Verdict on Novelty:** **Novel computationally, but zero experimental evidence** supporting direct binding, enzymatic inhibition, or pathway modulation of 15-PGDH.

---

## 3. Structural Docking Audit vs. Human 15-PGDH Cryo-EM (`PDB:8CVN`)

- **Docking Summary:** `consensus_kcal = -10.061` (`conf1 = -10.141`, `conf2 = -9.981`), `max_tanimoto = 0.2329` (structurally unrelated to known 15-PGDH chemotypes), `contacts = 17`, `polar = 2`.
- **Thermodynamic Ceiling:** Applying ΔG = RT ln(Kd) converts `-10.061 kcal/mol` to an *idealized* `Kd = 42.2 nM` (`298.15 K`) or `81.4 nM` (`310.15 K`). Given standard docking error (±2–3 kcal/mol), plausible true affinity spans **`0.59 µM` (`-8.5 kcal/mol`) to `7.40 µM` (`-7.0 kcal/mol`)**—or inactive—especially because scoring functions over-reward buried lipophilic aromatic bulk (`XLogP = 4.5`).
- **Pocket Overlay (`PDB:8CVN`, 2.4 Å cryo-EM, `SW209415`/`SWL` + `NAI301_A`, `PMID:36774348`):**
  - **True overlap (9/10 contacts):** `ALA140_A`, `GLN148_A`, `GLY184_A`, `ILE190_A`, `LEU139_A`, `LEU191_A`, `MET143_A`, `MET213_A`, plus cofactor (`NAD302_A` vs `NAI301_A`) directly match `SW209415` contacts (<4.5 Å). `ILE194_A` sits adjacent to `SER193_A`.
  - **Critical binding-mode deficit:** Whereas `SW209415` engages catalytic/polar anchors **`SER138_A`, `TYR151_A`, `TYR217_A`, `ASN95_A`, `THR246_A`, and `GLN148_A`**, cinuperone (`HBD = 0`, `polar = 2`) misses **5 of 6** polar anchors, contacting only `GLN148_A`.
- **Benchmark Comparator Gap:** Potent 15-PGDH leads are **>400–800× stronger** than the optimistic docking estimate and possess balanced polarity: e.g., **SW033291** (`CHEMBL4061483`, `CID 3337839`, MW `412.6`, `TPSA = 132 Å²`, `HBD = 1`; **`Ki = 0.1 nM`**, `IC50 = 1.23–2.53 nM`, `PMID:26068857`, `PMID:28398755`, `CHEMBL4049436`/`CHEMBL5726493`/`CHEMBL5726509`) and orally bioavailable **quinoxaline amides** (`CHEMBL5214995`, `IC50 = 1.6–1.7 nM` series, `PMID:36322935`).

---

## 4. Primary & Analog Pharmacology (Verified ChEMBL / PubMed)

Cinuperone itself lacks ChEMBL `Ki/IC50` rows, but **primary papers on HR 375** plus its closest structural neighbor **azaperone** (`CHEMBL340211`, ChEMBL sim `69.8%`, 2-pyridyl replacement) and approved butyrophenones define a classic, promiscuous **CNS aminergic + hERG blocker profile**:

- **Direct Cinuperone (`HR 375`) Data:**
  - **Sigma receptors (brain & spleen):** Competitive displacement of `(+)-[3H]SKF-10047` increasing `Kd` from `62 nM` (`47–91 nM`) to `263 nM` (`204–370 nM`) at `33 nM` HR 375 (`Bmax` unchanged; **Cheng–Prusoff apparent `Ki = 10.2 nM`**) (`PMID:2878399`, Su 1986; brain/spleen correlation `PMID:2898376`, 1988).
  - **Dopamine D2 receptors:** Inhibits `[3H]spiperone` binding (`PMID:2878399`); striatal D2 affinity tracks rodent antipsychotic potency across comparators (`PMID:7800667`, 1994). Nearly inactive at PCP and μ/κ/δ-opioid receptors (`PMID:2878399`).
  - **In vivo rodent/pigeon profiling:** `6 mg/kg IP` HR 375 failed to block PCP/`(+)-SKF 10,047`/AP5 head-weaving or cortical EEG excitation unlike haloperidol/spiperone (`1 mg/kg IP`, `PMID:1685250`, 1991); did not generalize to the 5-HT1A-driven BMY 14802 cue (`PMID:9435153`, 1998).
- **Direct Structural Analog Panel (ChEMBL):**
  - **Azaperone** (`CHEMBL340211`, sim `69.8%`, veterinary tranquilizer, MW `327.4`, `XLogP 3.3`): `D4 Ki = 6.3–6.7 nM`, `5-HT1A Ki = 7.6–8.1 nM`, `5-HT2A Ki = 45.7–62.7 nM`, `σ2 Ki = 50.1–52.0 nM`, `D2 Ki = 52.0–229.1 nM` (`CHEMBL1126960`/`PMID:7902870`, `CHEMBL4680313`/`PMID:33338898`), `D3 Ki = 53.0–89.7 nM`, `5-HT7 Ki = 114.8–120.5 nM`, `σ1 Ki = 342–407.4 nM`, `CYP3A4 6.31 µM`, `CYP2D6 7.94 µM` (`CHEMBL1201862`), **`OATP1B1 88.3%` / `OATP1B3 108.2%` inhibition** (`CHEMBL3039007`).
  - **`CHEMBL4573441`** (5-Cl-2-pyridyl analog, sim `67.3%`): `D4 Ki = 5.1 nM`, `σ2 Ki = 8.4 nM`, `σ1 Ki = 24.6 nM`, `5-HT1A Ki = 34 nM`, `5-HT2A Ki = 46 nM`, `D3 Ki = 86 nM`, `D2 Ki = 287 nM` (`CHEMBL4390638`/`CHEMBL4680313`).
  - **Haloperidol** (`CHEMBL54`, Phase 4): `D2 Ki = 1.5–8.5 nM`, `σ1 Ki = 2.2–3.2 nM`, `α1A Ki = 11.0 nM`, `5-HT2A Ki = 25–166 nM`, **`hERG IC50 = 28.1–32.0 nM`** (mammalian HEK293/CHO: `CHEMBL1135758`/`PMID:12190308`, `CHEMBL1136402`/`PMID:12729675`, `CHEMBL1136167`/`PMID:12873512`) vs `~1.0 µM` (*Xenopus* oocytes; reduced metabolite `2.6 µM`, `PMID:9138706`).
  - **Spiperone** (`CHEMBL111`, **withdrawn**): `hERG IC50 = 2.79–4.80 µM` (`CHEMBL1811766`/`CHEMBL1221281`).

---

## 5. Human PK, Delivery & Free-Concentration Exposure Math

**No human PK parameters (`%F`, `Cmax`, `fu`, `t1/2`) exist in PubMed, EuropePMC, or openFDA for cinuperone.** High lipophilicity (`XLogP = 4.5`, `TPSA = 36.4 Å²`, `HBD = 0`) predicts **high passive BBB and GI membrane permeability**, *extensive* first-pass hepatic extraction/metabolism (butyrophenone carbonyl reduction, N-dealkylation, CYP3A4 oxidation, glucuronidation; cf. haloperidol `PMID:10628896` & azaperone `PMID:8014224`), high `Vd`, and strong plasma protein binding (`fu` estimated **`2–5%`** vs haloperidol `7.5–11.6%`). Delivery hacks (phytosome/liposomal/sublingual) would **not** solve the fundamental CNS/hERG selectivity deficit.

| Parameter | Cinuperone (`HR 375`) | Haloperidol (Human Surrogate, `CID 3559`) | Azaperone (`CID 15443`, sim `69.8%`) | SW033291 (15-PGDH Ref, `CID 3337839`) |
| :--- | :--- | :--- | :--- | :--- |
| **Status / BBW** | Phase 2, discontinued (no FDA) | Phase 4 / **FDA BBW (elderly mortality)** | Veterinary only (no FDA human) | Preclinical tool |
| **Oral Bioavailability (`%F`)** | Not reported (est. moderate, high 1st-pass) | **~60%** (`PMID:10628896` / PubChem) | Vet IM; oral human N/A | Poor/limited (IP tool; quinoxaline improved) |
| **First-Pass / Metabolism** | N/R (expected CR/CYP3A4/UGT) | Glucuronidation > carbonyl red. > **CYP3A4**; `~1%` unchanged urine | CR (azaperol), N-dealkyl., UGT (`PMID:8014224`) | Sulfoxide/CYP liabilities |
| **Plasma Free Fraction (`fu`)** | N/R (est. `0.02–0.05`, `XLogP 4.5`) | **`0.075–0.116`** (`92%` bound, PubChem) | N/R | N/R |
| **`t1/2` / `Vd` (Human)** | N/R (high `Vd` expected) | **`12.9 h` (EM) / `19.1 h` (PM)** (`PMID:12746736`); oral `12–38 h`, `Vd 9.5–21.7 L/kg` | Vet only | Short (sustained release needed, `PMID:35056981`) |
| **Human `Cmax` / `Cmax,u`** | N/R (no human PK published) | `2 mg IV`: **`32 ± 5 nM`** total; **`2.4 ± 0.4 nM` unbound brain ISF** (`PMID:39754528`); calc. plasma `Cmax,u = 2.4–3.7 nM` | N/A | Preclinical `10 mg/kg` IP |
| **Target Potency (15-PGDH)** | **Unknown** (`Kd_dock = 42.2 nM` @ 298 K; `81.4 nM` @ 310 K; est. `0.59–7.4 µM`) | Untested (0 hits) | Untested (0 hits) | **`Ki = 0.1 nM`**, `IC50 = 1.23–2.53 nM` |
| **Key Off-Target / Safety** | **σ `Ki ≈ 10.2 nM`**, D2 active; hERG risk (untested, lipophilic) | **D2 `1.5–8.5 nM`**, **hERG `28.1–32.0 nM`**; QTc `+13.2 ms` (`p = 0.0053`, 10 mg PO) | D4 `6.3 nM`, 5-HT1A `8 nM`, **OATP1B1/1B3 88–108%** | On-target PGE2 tumor/GI risk |

### Explicit Free-Concentration Margin Calculation (Surrogate: Haloperidol `Cmax,u = 2.4–3.7 nM`)
- **Idealized `Cmax,u / Kd_dock`:** `2.4–3.7 nM / 42.2 nM` = **`0.06–0.09`** (`298 K`) | `2.4–3.7 nM / 81.4 nM` = **`0.03–0.05`** (`310 K`).
- **Realistic `Cmax,u / IC50` (if `1 µM` wet-lab):** **`0.0024–0.0037`** (**270–420× underexposed**).
- **Dose Escalation Required for 50% Engagement (even at optimistic `42.2 nM`):** Assuming `fu = 0.02–0.05`, total plasma `Cmax` must hit **`0.84–2.11 µM` (`319–797 ng/mL`)**—**26–66× above** haloperidol's `32 nM` peak concentration that already causes **70–83% striatal D2 occupancy** (`PMID:39754528`).
- **Cardiac hERG Margin (Redfern criterion requires `IC50 / Cmax,u ≥ 30`):** At `2.4–3.7 nM` vs surrogate haloperidol `hERG IC50 = 28.1–32.0 nM`, baseline margin is already **only 7.6–13.3×** (`Cmax,u/IC50 = 0.075–0.13`); at target-engaging `Cmax,u = 42–81 nM`, exposure reaches **1.3–2.9× the hERG `IC50`**, implying severe torsadogenic risk.

---

## 6. Clinical Safety Assessment & Final Recommendation

| Liability Domain | Risk Rating | Evidence & Translational Impact |
| :--- | :--- | :--- |
| **hERG / QT / TdP** | **CRITICAL (FAIL)** | Canonical butyrophenone hERG pharmacophore (`XLogP 4.5` > haloperidol `3.2` / droperidol `3.5`). **Haloperidol** `hERG IC50 = 28–32 nM` + QTc prolongation (`PMID:12746736`); **droperidol** FDA **Black Box Warning** for fatal TdP. |
| **CNS / Geriatric Mortality** | **CRITICAL (FAIL)** | **Haloperidol** FDA **BBW: 1.6–1.7× mortality** (`4.5%` vs `2.6%`) in elderly dementia-related psychosis. Chronic D2 blockade causes EPS, tardive dyskinesia, falls, and **directly opposes PD neuroprotection** (`PMID:42398271`). |
| **Endocrine / Autonomic** | **HIGH** | D2 antagonism → hyperprolactinemia/bone loss; analog `α1A` (`11 nM` haloperidol) → orthostatic hypotension/syncope in frail adults; `5-HT1A/2A/σ1/σ2` polypharmacology; **spiperone** withdrawn for severe depression (`CHEMBL111`). |
| **DDI / Hepatic / CYP** | **MODERATE–HIGH** | Butyrophenones show `CYP2D6`/`CYP3A4` inhibition (`3–16 µM`, `CHEMBL1201862`), CYP2D6 PM exposure jump (`t1/2` `12.9 → 19.1 h`, `PMID:12746736`), and azaperone **OATP1B1/1B3 inhibition (88–108%)** (`CHEMBL3039007`). No human DILI label exists for HR 375 (never marketed). |
| **Target-Class On-Target** | **MODERATE** | Systemic chronic 15-PGDH blockade elevates PGE2, requiring long-term neoplasia/GI/inflammatory surveillance (`PMID:43176735`, `PMID:42528719`). |

**Actionable Recommendation:** **Reject immediately — do not advance to MD or wet-lab triage.** Do not invest in repurposing `HR 375` or other `4'-fluoro-butyrophenone` CNS antipsychotics for 15-PGDH aging indications; prioritize selective, peripherally restricted non-CNS scaffolds (e.g., **quinoxaline amides**, `CHEMBL5214995`, `PMID:36322935`, or clinical-stage **MF-300**, `PMID:42398271`) with clean hERG/D2 margins.