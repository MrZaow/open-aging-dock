<!-- task_key=red_team_audit:nlrp3_OTCC_14236711 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

## Red-Team Verdict: `DOWNGRADE_RISK` (Challenge to `UNCERTAIN_NEEDS_DATA`)

**Candidate:** Withanolide B (`OTCC_14236711`, PubChem CID `14236711`, ChEMBL `CHEMBL4524627`, CAS `56973-41-2`)  
**Target:** NLRP3 (`nlrp3`) | **In silico:** `-10.72 kcal/mol` consensus, MD `STABLE_BINDER` (RMSD `1.691 Å`)

While Withanolide B has no published direct NLRP3 validation, further GPU MD compute should be **halted/downgraded** (`DOWNGRADE_RISK`). Its translational viability as an oral NLRP3 longevity/anti-inflammatory candidate fails on human exposure, electrophilic/cytotoxic safety flags, and lack of cheap OTC single-agent access.

---

### 1. PubMed Novelty & Mechanistic Confounding
- **Direct novelty confirmed, but scaffold is not mechanistically clean:** PubMed search for `"Withanolide B" AND (NLRP3 OR inflammasome)` returned `0` hits, confirming no published NLRP3 data for isolated Withanolide B.
- **Sister-compound confounding:** *Withania somnifera* extracts and sister congener **Withaferin A** are well-published suppressors of NLRP3-mediated pyroptosis (PMID `43196431`, `43097093`, `42589403`, `43036396`). Crucially, PMID `43196431` shows Withaferin A acts upstream via **NF-κB p65 inhibition** and NLRP3-independent transcriptional suppression rather than clean, selective NACHT-domain inhibition.
- **Electrophilic warhead alert:** Withanolide B contains an A-ring **α,β-unsaturated ketone (enone)**, a **6α,7α-epoxide**, and an **α,β-unsaturated δ-lactone**. Non-covalent docking (`-10.72 kcal/mol`) ignores covalent thiol/cysteine reactivity (GSH depletion, NF-κB/IKK alkylation) and non-specific cellular stress that commonly produce false-positive inflammasome readouts.

### 2. Oral Bioavailability, Human PK & Affinity Realism
- **Zero human PK for Withanolide B:** A 2024 *Nutrients* PK review (PMID `39599622`) spanning 20 studies (16 animal, 4 human) found **no human PK parameters for Withanolide B** (human data exist only for withaferin A, withanolide A, 12-deoxywithastramonolide, and withanoside IV, with total `Cmax` `0.1–49.5 ng/mL`). Moreover, the sole registered older-adult PK trial (`NCT07008300`, Early Phase 1) is **`WITHDRAWN`**.
- **Sub-LLOQ / nanomolar exposure in rodents:** After `500 mg/kg` oral *W. somnifera* root extract in Sprague-Dawley rats (PMID `35268576`), Withanolide B plasma levels fell **below LLOQ**. With a high-sensitivity (`1 ng/mL`) LC-ESI-MS/MS assay after `50 mg/kg` NMITLI-118R AF1 extract (PMID `37481788`), rat total plasma `Cmax` reached only **`6.45 ± 2.87 ng/mL` (`~14.2 nM`, MW `454.61`)** at `Tmax 0.95 h`.
- **High lipophilicity & HSA binding:** With `XLogP 4.7` (ChEMBL `aLogP 4.38`) and demonstrated strong **human serum albumin (HSA) binding** (PMID `30403672`), the unbound human plasma `Cmax` at standard OTC extract doses (`300–600 mg/day`) will likely sit in the **sub-nanomolar (`<0.1–1 nM`)** range—orders of magnitude below typical μM cellular concentrations (`5–15 μM`) where withanolides exert bioactivity. Oral repurposing would require isolated Withanolide B in a specialized nanocarrier/phytosome/liposomal delivery system (cf. PMID `43036396`), not standard OTC extract.

### 3. Regimen & Safety Fit (`REJECTED_FOR_CHRONIC_DAILY` / High-Risk Preclinical Only)
- **Not suitable as `CHRONIC_DAILY_CANDIDATE`:**
  - **Cytotoxicity & mitochondrial/ROS toxicity:** Purified Withanolide B kills A549 cells at **`IC50 = 5 μM`** via **ROS accumulation, mitochondrial depolarization (ΔΨm), chromatin condensation, and apoptosis** (PMID `41812938`, though less toxic in L132 normal lung cells), and shows 48 h cytotoxicity in human SK-N-SH cells at **`IC50 = 14.84 ± 1.45 μM`** (PMID `33465364`).
  - **Idiosyncratic DILI class risk:** *Withania somnifera* supplements carry established global pharmacovigilance signals (e.g., LiverTox/Lareb/EU/Canada) for **idiosyncratic cholestatic/mixed DILI**, linked mechanistically to withanolide electrophilic toxicophores forming covalent adducts and depleting GSH.
  - **Off-target polypharmacology & missing hERG:** ChEMBL `CHEMBL4524627` records **`GABA-A` receptor modulation** (`+29.4%` IPSC amplitude at `10 μM` in rat hippocampal neurons, `CHEMBL4374891`). Standardized extracts also reduce cortisol (`-3.27 μg/dL`, PMID `42858054`) and modestly modulate testosterone (PMID `42575271`). **No experimental hERG IC50** was found—a gap given `XLogP 4.7`.
- **Classification:** Fails `CHRONIC_DAILY_CANDIDATE` due to narrow/unproven safety margin, electrophilic DILI liability, and ROS/mitochondrial effects; at best an early preclinical tool compound requiring `INTERMITTENT_PULSE_ONLY` evaluation *only* if clean non-cytotoxic NLRP3 specificity is ever proved.

### 4. Lab & OTC Access
- **CAS:** `56973-41-2` (PubChem CID `14236711`, `CHEMBL4524627`).
- **Not an OTC/cheap generic:** Pure Withanolide B is **not** sold OTC; commercial ashwagandha extracts contain variable low-abundance mixtures dominated by other withanolides/withanosides. Purified Withanolide B is an expensive analytical/research standard: **Cayman Chemical `#11798`** (`~$328 / 5 mg`, `~$479 / 10 mg`), **MilliporeSigma `PHL80557`** (`~$880–1,044 / 10 mg`), **TargetMol** (`~$163 / 1 mg`), and **MedChemExpress `HY-129566`**.

---

### Recommended Action Before Any Further GPU Compute
Do **not** invest additional MD/FEP compute. If retained in screening at all, require low-cost wet-lab counter-screens first: (1) cell-free/cellular NLRP3-specific IL-1β inhibition at `≤100 nM` (below `5 μM` ROS/cytotoxicity and separate from NF-κB priming), (2) GSH adduct/electrophile reactivity, and (3) hERG patch-clamp.