# Tier 1 Primary Audit: SSR-150106 (`CHEMBL4297498`) vs. 15-PGDH (`CHEMBL1293255` / UniProt `P15428`)

## 1. Executive Verdict & Regimen Classification
- **Audit Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit Classification:** **`INTERMITTENT_PULSE_ONLY`** (provisional; **not** a `CHRONIC_DAILY_CANDIDATE`, and currently gated pending experimental `IC50`/`Ki`, human PK, and off-target/mitochondrial counter-screening).
- **Rationale:** Although `SSR-150106` (`CHEMBL4297498`) exhibits strong *in silico* binding (`-10.567 kcal/mol` consensus; MD `STABLE_BINDER` at `1.699 Å` RMSD and `-50.17 kcal/mol` interaction energy) and high structural novelty (`max_tanimoto = 0.2469`), there are **0 nM/uM bioactivity records** in ChEMBL and **0 published experimental `IC50`/`Ki` values** confirming 15-PGDH inhibition. Furthermore, clinical testing in `NCT00545454` used an ultra-low **`90 µg` (`0.09 mg`)** oral dose with **unpublished human `%F`, `Cmax`, and trial results**, while high lipophilicity (`XLogP = 5.2`) and ToxCast screening history (`DTXSID1047362`) raise uncharacterized PK and off-target/mitochondrial liability concerns.

---

## 2. Compound Identity, CAS Verification & Commercial Status
| Attribute | Verified Value |
| :--- | :--- |
| **Primary Name / Synonyms** | `SSR-150106`, `SSR150106`, `SSR150106XB` |
| **ChEMBL / PubChem IDs** | `CHEMBL4297498` (`max_phase: 2.0`), PubChem `CID 9842945` |
| **CAS Number / UNII / CompTox** | **`335267-09-9`** (verified), UNII `5WX0OAF07I`, `DTXSID1047362` |
| **IUPAC Name** | `7-(2-(3,6-Dihydro-4-(3-(trifluoromethyl)phenyl)-1(2H)-pyridinyl)ethyl)isoquinoline` |
| **Physicochemical Profile** | MW `382.4 g/mol`, `XLogP = 5.2`, `4` rotatable bonds, `QED = 0.5851` |
| **Commercial / OTC Availability** | **Not marketed / No OTC availability.** Discontinued or stalled Sanofi Phase 2 investigational small molecule (`withdrawn: False`, `black_box: 0`); available only in chemical/ToxCast screening catalogs. |

---

## 3. Target Novelty & ChEMBL Pharmacology
- **15-PGDH (`CHEMBL1293255`, UniProt `P15428`) Novelty:** PubMed (`pubmed_novelty: []`) and EuropePMC searches identify **zero prior literature** linking `SSR-150106` (`CAS 335267-09-9`) to 15-PGDH inhibition or geroprotective prostaglandin modulation. Docking shows `18` contacts (`2` polar) near `NAD302_A` and catalytic/pocket residues (`LEU139_A`, `ALA140_A`, `MET143_A`, `GLN148_A`, `GLY184_A`, `ILE190_A`, `LEU191_A`, `ILE194_A`, `ILE210_A`), with `max_tanimoto = 0.2469` confirming scaffold novelty vs. known 15-PGDH inhibitors.
- **Known Pharmacology & Off-Target Gap:** ChEMBL records **0 nM/uM bioactivities** (`chembl_total_nM_records: 0`) and **0 annotated mechanisms** for `CHEMBL4297498`. Literature annotations associate `SSR-150106` with anti-inflammatory cytokine/chemokine modulation (TNF-alpha / MCP-1 / CCR pathways; `PMID:36110847`, `PMID:27282753`), without disclosed `IC50` or `Ki` constants.
- **Structural Neighbor Alert:** ChEMBL 2D similarity search identifies `CHEMBL1512580` (`XALIPRODEN`, Phase 3, `78.57%` Tanimoto similarity), sharing the lipophilic `3-(trifluoromethyl)phenyl-1,2,3,6-tetrahydropyridine` pharmacophore, underscoring potential CNS/monoamine receptor off-target overlap that must be profiled experimentally.

---

## 4. Human Oral Bioavailability (%F), Clinical Dosing & Plasma Cmax vs. Affinity
- **Clinical Trial Exposure (`NCT00545454`):** Completed Phase 2 randomized study (*Activity and Safety of Oral Administration of SSR150106XB for the Reduction of Inflammation in Patients With Active Rheumatoid Arthritis*, completed June 2008; **no posted results**). Patients received **`90 µg` (`90 micrograms`, `~0.235 µmol`)** oral solution **once daily (QD)** or **once every other day (OEQD)** for 4 weeks (an earlier acute pain exploratory study evaluated a single `120 µg` oral dose).
- **PK & Bioavailability (`%F` / `Cmax`):** Absolute human oral `%F`, mean `Cmax`, first-pass gut/liver extraction, and unbound fraction (`fu`) are **proprietary and unpublished**, although `NCT00545454` monitored weekly plasma trough levels of parent `SSR150106` and its **first active metabolite**.
- **Exposure-to-Affinity Assessment:** Because `XLogP = 5.2` predicts high plasma protein binding (low `fu`) and high volume of distribution, an oral dose of only `90 µg` cannot plausibly yield high unbound systemic `Cmax` (likely sub-nM to low-nM upper bound even if `%F` were high). Without a measured enzymatic `IC50`/`Ki` in the sub-nM range against 15-PGDH (`P15428`), achieving sufficient free target coverage at clinically tested human doses remains unproven.

---

## 5. Safety, Toxicity Alerts & Regimen Justification
- **Regulatory Status:** No FDA black-box warning (`black_box: 0`) or market withdrawal (`withdrawn: False`), as the compound never progressed past Phase 2.
- **Toxicology & Liability Signals:**
  1. **Unpublished Phase 2 Data:** `NCT00545454` ended in 2008 without posted safety/efficacy outcomes (`Results: False`), and Sanofi did not advance the program to Phase 3.
  2. **ToxCast Profiling (`DTXSID1047362`):** Screened in EPA ToxCast Phase I/II libraries across 331 enzymatic/receptor assays (`PMID:23611293`), clearance/exposure prioritization (`PMID:27124219`), and mitochondrial toxicity respirometric screening (`PMID:32374859`).
  3. **Medicinal Chemistry Alerts:** High lipophilicity (`XLogP = 5.2`) plus a basic tertiary amine (`tetrahydropyridine`) attached to an isoquinoline ring raises standard **hERG**, **CNS**, and **CYP-mediated tetrahydropyridine bioactivation / DILI** risks.
- **Why `INTERMITTENT_PULSE_ONLY` (Pending Data):** Chronic daily dosing (`CHRONIC_DAILY_CANDIDATE`) is unsupported given unverified 15-PGDH potency, high `XLogP` (`5.2`) with active-metabolite accumulation potential, unpublished `NCT00545454` safety data, and biological caution around sustained systemic 15-PGDH blockade. Any follow-up evaluation should restrict dosing to intermittent/pulsed regimens (`OEQD` or shorter pulses, consistent with the `NCT00545454` OEQD arm) **only after** determining recombinant human 15-PGDH `IC50` (nM), hERG `IC50`, HepG2/mitochondrial toxicity, and human unbound `Cmax`.