# Tier 1 Primary Audit: AZD4547 (Fexagratinib) on Soluble Epoxide Hydrolase (EPHX2)

**Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Fit Classification:** `REJECTED_CLINICAL_SAFETY` *(unsuitable for `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY`)*

---

## 1. Compound & Target Identification
- **Candidate:** AZD4547 / Fexagratinib (`BROAD_00536`; ChEMBL: `CHEMBL3348846` [max_phase 2.0] / `CHEMBL3184679`)
- **CAS / PubChem:** CAS `1035270-39-3` | PubChem CID `51039095` | MW `463.6 g/mol` | XLogP `3.9` | QED `0.4724` | Rotatable bonds `8`
- **SMILES:** `COc1cc(CCc2cc(NC(=O)c3ccc(N4C[C@@H](C)N[C@@H](C)C4)cc3)[nH]n2)cc(OC)c1`
- **Target:** Soluble epoxide hydrolase (sEH / `EPHX2`; `CHEMBL2409`; UniProt `P34913`)
- **Commercial / Regulatory Status:** Investigational oncology tyrosine kinase inhibitor (Phase 1/2/3 trials, e.g., `NCT02824133`, `NCT02465060`, `NCT02154490`, `NCT01795768`, `NCT01824901`). **Not FDA/EMA-approved; not OTC; available only as a research reagent or clinical trial investigational drug.**

---

## 2. Computational Docking & Literature Novelty vs. EPHX2
- **Docking Profile:** Consensus affinity `-11.104 kcal/mol` (`conf1 = -10.815`, `conf2 = -11.394 kcal/mol`) with `13` contacts (`5` polar) across canonical sEH catalytic pocket residues (`ASP335_A`, `TRP336_A`, `MET339_A`, `THR360_A`, `PRO361_A`, `ILE363_A`, `LEU408_A`, `SER412_A`, `LEU499_A`, `TRP525_A`).
- **Chemical Novelty (`max_tanimoto = 0.2361`):** Structurally distinct from canonical sEH urea/amide inhibitors (`EPHX2` ligands).
- **PubMed / ChEMBL Novelty:** **0** bioactivity records against `CHEMBL2409` (`EPHX2`) in ChEMBL for either `CHEMBL3348846` or `CHEMBL3184679`, and **0** EuropePMC/PubMed publications (`pubmed_novelty: []`) demonstrating direct biochemical or cellular inhibition of sEH by AZD4547. Any co-occurrence in literature reflects pan-cancer transcriptomic/repurposing screens rather than target engagement.

---

## 3. ChEMBL Pharmacology & Potent Primary / Off-Target Kinases
AZD4547 is an ultrapotent ATP-competitive **pan-FGFR1–3 inhibitor** with additional sub-100 nM multi-kinase liabilities verified in ChEMBL (`CHEMBL3348846` / `CHEMBL3184679`):
- **FGFR1 (`CHEMBL3650`):** `IC50 = 0.2–1.3 nM` (cell/biochemical); `Kd = 2.0 nM`
- **FGFR2 (`CHEMBL4142`):** `IC50 = 1.2–3.6 nM`
- **MAP4K5 (`CHEMBL4852`):** `Kd = 6.0 nM`
- **FGFR3 (`CHEMBL2742`):** `IC50 = 5.6–27.0 nM`
- **RET (`CHEMBL2041`):** `Kd = 29.0 nM`
- **VEGFR2 / KDR (`CHEMBL279`):** `IC50 = 29.5 nM`
- **FGFR4 (`CHEMBL3973`):** `IC50 = 45.7 nM`
- **MAP4K3 (`CHEMBL5432`):** `Kd = 49.0 nM` | **DDR1 (`CHEMBL5319`):** `Kd = 56.0 nM` | **PDGFRB (`CHEMBL1913`):** `Kd = 288.0 nM`

Even if AZD4547 possessed unverified micromolar or high-nanomolar affinity for `EPHX2`, primary `FGFR1–3` and `VEGFR2`/`RET` blockade occurs at **0.2–30 nM**, precluding any safe selectivity window for sEH modulation.

---

## 4. Human PK, Bioavailability (%F) & Exposure vs. Predicted Affinity
- **Clinical Dosing Regimens:** Evaluated at `40–120 mg BID` and `160 mg QD`; recommended Phase II continuous dose is **`80 mg BID`** (`NCT01213160`, `PMID: 28070720`; `NCT02824133`, `PMID: 38813112`).
- **Human Absorption & Elimination:** Rapidly absorbed orally (`Tmax = 1–4 h`), biphasic elimination with terminal `t1/2 ≈ 22–34 h` (~30 h), reaching steady state by Day 8 with `2.4×` (QD) to `3.3–5.4×` (BID) plasma accumulation and high inter-patient PK variability (`CV > 50–80%`).
- **%F & Unbound Cmax Gaps:** Exact absolute human oral bioavailability (`%F`) and unbound plasma fraction (`fu`) are not disclosed in public trial abstracts; however, oral clinical exposure at `80 mg BID` robustly saturates `FGFR1–3` (`0.2–27 nM`) in patients, as evidenced by high-incidence mechanism-based hyperphosphatemia.

---

## 5. Clinical Safety & Geroprotection Risk Assessment
Human oncology trials reveal severe, class-defining toxicities incompatible with preventive or chronic aging intervention:
1. **Hyperphosphatemia / Calcification Risk (`38%` any-grade in Phase I `PMID: 28070720`, `NCT01213160`):** Caused by renal `FGFR1`/FGF23 signaling blockade leading to phosphate retention—directly pro-aging via vascular and soft-tissue calcification.
2. **Ocular / Retinal Toxicity (`PMID: 35688802`, Phase IIa RADICAL `NCT01791985`):** **Retinal Pigment Epithelial Detachment (RPED)** occurred in **11/52 (21.2%)** patients (irreversible in 1 patient); protocols routinely exclude patients with macular degeneration or chorioretinal pathology.
3. **Mucosal, GI, Hematologic & Hepatic Toxicity:**
   - Phase I (`PMID: 28070720`): dysgeusia (`50%`), stomatitis (`41%`), diarrhea (`38%`), dry mouth (`35%`), Grade ≥3 nausea (`12%`), and Grade ≥3 neutropenia (`9%`).
   - Phase I/II TARGET (`PMID: 38813112`, `NCT02824133`, 80 mg BID): Grade 3 lymphopenia, hyperglycemia, stomatitis, nail toxicity (onychotoxicity), and **ALT elevation** (hepatotoxicity/DILI signal).
   - High intolerance: **14/52 (26.9%)** patients discontinued treatment due to adverse events in RADICAL (`PMID: 35688802`).

**Conclusion:** Although AZD4547 scores favorably in silico (`-11.104 kcal/mol`) against `EPHX2` (`P34913`), it has zero experimental evidence of sEH inhibition and acts as a sub-nanomolar pan-FGFR/VEGFR2/RET oncology kinase inhibitor causing hyperphosphatemia, RPED, mucositis, myelosuppression, and transaminitis at clinical doses. Classified as **`REJECTED_CLINICAL_SAFETY`**.