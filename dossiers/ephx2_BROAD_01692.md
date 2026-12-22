# Primary Audit: ETC-159 (`ephx2_BROAD_01692`) vs. Soluble Epoxide Hydrolase (`EPHX2` / `sEH`)

**Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Fit:** `REJECTED_CLINICAL_SAFETY` *(evaluated against `CHRONIC_DAILY_CANDIDATE` / `INTERMITTENT_PULSE_ONLY` / `REJECTED_CLINICAL_SAFETY`)*

---

## 1. Compound & Target Identity
- **Candidate:** ETC-159 (syn. ETC-1922159; `BROAD_01692`)
- **Verified Identifiers:** CAS `1638250-96-0` | PubChem `CID:86280523` | ChEMBL `CHEMBL3633802`
- **Physicochemical Profile:** MW `391.4 Da`, XLogP `0.5`, rotatable bonds `4`, QED `0.5424`
- **Commercial / Regulatory Status:** Investigational **Phase 1** oncology agent (`NCT02521844`, `NCT06513624`) co-developed by Duke-NUS and A*STAR. **Not approved** for any indication and **not available OTC**; CAS `1638250-96-0` is supplied solely as a research-use chemical reagent (e.g., Cayman Chemical, Selleckchem, MedChemExpress).
- **Target:** Human Bifunctional/Soluble Epoxide Hydrolase (`EPHX2` / `sEH`), ChEMBL `CHEMBL2409`, `UniProt:P34913` (`HYES_HUMAN`).

---

## 2. Computational Hit & Literature Novelty
- **Docking & Pocket Engagement:** Strong consensus binding score of `-11.653 kcal/mol` (`conf1: -11.771 kcal/mol`, `conf2: -11.535 kcal/mol`) with `11` total contacts (`4` polar) across `EPHX2` active-site residues (`ASP335_A, ASP496_A, GLN384_A, LEU408_A, LEU499_A, MET339_A, PHE267_A, TRP336_A, TRP525_A, TYR383_A`), including the `UniProt:P34913` catalytic nucleophile `ASP335` and substrate-binding residue `TYR383`.
- **Scaffold & PubMed Novelty:** Low structural similarity (`max_tanimoto = 0.1571`) to known `EPHX2` (`CHEMBL2409`) inhibitors. PubMed queries confirm **0 co-occurrences** between `"ETC-159"`/`"ETC-1922159"` and `"EPHX2"`, `"sEH"`, or `"epoxide hydrolase"` (vs. `31` total ETC-159 publications), making the putative `EPHX2` interaction computationally novel but **experimentally unvalidated** (no biochemical `IC50`/`Ki` data on `CHEMBL2409`).

---

## 3. Primary Pharmacology, PK & Exposure vs. On-Target Liability
- **Primary Mechanism (PORCN / Wnt Blockade):** `ETC-159` (`CHEMBL3633802`) is an ultra-potent, selective, orally active inhibitor of **Porcupine (`PORCN`)** that prevents Wnt ligand palmitoylation and secretion (`PMID:26257057`, `PMID:34817055`).
  - Wnt/β-catenin STF reporter `IC50 = 2.9 nM` (`PMID:26257057`)
  - Mouse PORCN `IC50 = 18.1 nM` (`PMID:26257057`)
  - Sensitive tumor colony-formation `IC50 = 35 nM`
- **Human Clinical PK & Dosing (`NCT02521844`, `NCT06513624`):**
  - Evaluated orally (`1–30 mg` every other day [QOD] in 28-day cycles in `NCT02521844`; `8 mg QOD` selected as the combination dose with pembrolizumab in `NCT06513624`).
  - Human terminal `t1/2 ≈ 14 h` with roughly dose-proportional `Cmax`; target engagement (suppression of whole-blood and hair-follicle *AXIN2* mRNA) is reliably achieved at `≥ 4 mg` QOD.
  - *PK Data Gap:* Absolute human oral bioavailability (`%F`) and numeric unbound plasma `Cmax` (`nM`/`µM`) are not disclosed in open-access summaries (`NCT02521844` has `hasResults = False`), though preclinical oral dosing (`5 mg/kg` in mice, `Tmax ≈ 0.5 h`) maintains plasma exposure above cellular `IC50` (`2.9–35 nM`) for `> 16 h`.
  - *Exposure Consequence:* Because `ETC-159` inhibits `PORCN`/Wnt signaling at **low-nanomolar concentrations (`2.9–18.1 nM`)**, any systemic exposure sufficient to test or engage an unvalidated off-target (`EPHX2`) will inevitably drive profound systemic Wnt pathway ablation.

---

## 4. Clinical Safety & Geroprotective Regimen Assessment
`ETC-159` fails Tier 1 clinical safety criteria for aging/longevity repurposing (`REJECTED_CLINICAL_SAFETY`):
1. **On-Target Bone Resorption & BMD Loss:** Systemic Wnt blockade impairs osteoblastogenesis and accelerates bone turnover. In `NCT02521844`, `ETC-159` induced early, dose-dependent elevations in serum **β-CTX** and **≥ 5% bone mineral density (BMD) reductions**; preclinical studies likewise document significant Wnt-inhibitor bone loss requiring bisphosphonate rescue (`PMID:29844946`). Subsequent clinical protocols (`NCT06513624`) mandate bone-turnover monitoring and prophylactic antiresorptive therapy (denosumab, IV bisphosphonates, calcium/vitamin D).
2. **Dose-Limiting Hepatobiliary & GI/Systemic Toxicities:** **Hyperbilirubinemia** occurred as a dose-limiting toxicity (DLT) at `16 mg` QOD in `NCT02521844`, alongside GI adverse events (nausea, vomiting, constipation, anorexia), dysgeusia, and fatigue.
3. **Incompatibility with Aging Indications:** While `EPHX2` (`sEH`) inhibition requires chronic dosing for anti-inflammatory/vascular protection, chronic or even intermittent systemic Wnt/PORCN suppression compromises adult stem-cell niches, tissue repair, and skeletal integrity.
4. **Regimen Fit:** **`REJECTED_CLINICAL_SAFETY`** — unsuitable for `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` aging trials due to mandatory oncology-grade antiresorptive co-therapy, bone loss liability, and `16 mg` hyperbilirubinemia DLT.