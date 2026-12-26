<!-- task_key=red_team_audit:nlrp3_CHEMBL21401 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

## Red-Team Audit Summary: `CHEMBL21401` on `NLRP3`

**Verdict: `DOWNGRADE_RISK`** — The `PROMISING_NOVEL` rating (`-9.258 kcal/mol`, `STABLE_BINDER`, `1.246 Å` mean MD RMSD) overstates experimental novelty, safety readiness, and procurement access. Before spending additional GPU MD compute, the following critical gaps and liabilities must be addressed.

---

### 1. Zero Direct NLRP3 Evidence & Pathway Confounding
- **No target validation:** `CHEMBL21401` (PubChem CID `10385788`, InChIKey `ZDOHTEDHUXUXQF-UHFFFAOYSA-N`) has **0** NLRP3 bioassays in ChEMBL/PubChem, `0` hits for `NLRP3 AND (ZD2138 OR "ICI D2138")` in PubMed, and `pubmed_novelty: []`.
- **Single ChEMBL record (5-LOX):** Its sole ChEMBL bioactivity is `CHEMBL215` (5-lipoxygenase, human whole blood `IC50 = 100.0 nM`, `pChEMBL = 7.00`; document `CHEMBL1127840`, `PMID 8289184`, 1994). Sibling analogs `CHEMBL21841` (`1100.0 nM`) and `CHEMBL21908` (`440.0 nM`) from the same paper also only report 5-LOX potency.
- **Mechanistic confounding:** 5-LOX (`ALOX5`) signaling modulates NLRP3-driven inflammation and pyroptosis (e.g., `PMID 41067520`). Any cellular IL-1β/pyroptosis reduction observed with `CHEMBL21401` could reflect `100 nM` 5-LOX inhibition rather than direct NLRP3 NACHT binding unless countered in `ALOX5`-null cells or with a cell-free NLRP3 ATPase/bind assay.

---

### 2. Structural Divergence from `ZD2138` & Unsubstantiated "Non-Toxic" Claim
- **"Non-toxic" is unverified:** `0 Ro5` violations and `PAINS 0` do not prove safety. `CHEMBL21401` has `pubmed_pk_safety: []`, `clinical_trials_count: 0`, `max_phase: None`, and **no** hERG, DILI, Ames, or microsome/hepatocyte data.
- **Key structural liability vs `ZD2138` (`CHEMBL20403`):** `ZD2138` (`COC1(c2cc(F)cc(OCc3ccc4c(ccc(=O)n4C)c3)c2)CCOCC1`) carries a 4-methoxy-THP and a 5-fluoro-phenyl ring. `CHEMBL21401` replaces the 4-methoxy group with a **4-acetyl ketone** (`-C(=O)CH3`) and removes the aryl fluorine. Methyl ketones are prone to carbonyl reductase reduction (generating a new chiral secondary alcohol metabolite), altering PK, plasma protein binding, and off-target profile.
- **Class safety & clinical failure (`ZD2138` / `CJ-12,918` series):**
  - **Clinical discontinuation:** `ZD2138` reached Phase II asthma trials (350 mg oral dose achieved 72–82% ex vivo whole-blood LTB4 inhibition and 52–74% urinary LTE4 reduction over 24 h and blocked aspirin-induced bronchoconstriction, **but failed** to protect against allergen-induced early/late asthmatic responses) and was discontinued.
  - **Ocular / lens toxicity class risk (`PMID 31231834`):** Structurally related non-redox 5-LOX inhibitor `CJ-12,918` caused **cataracts in 1-month rat studies** via lens cholesterol biosynthesis (LCB) inhibition. Although `ZD2138` did not cause cataracts in 1-month rat studies, ex vivo rat lens explant cultures showed **appreciably high lens drug accumulation** for `ZD2138`. An unprofiled analog like `CHEMBL21401` carries unquantified LCB/cataract risk under chronic dosing.
  - **DILI & hERG:** `ZD2138` at `200 mg/kg/day` for 14 days in rats did not elevate liver weight or hepatic CYP enzymes (unlike zileuton at `300 mg/kg/day` and `CJ-11,802`, `PMID 11509739`), which is favorable for the scaffold, but `CHEMBL21401` itself has zero hepatic or hERG safety data (`TPSA 55.8 Å²`, `HBD 0`, basic/lipophilic neutral quinolone-ketone still warrants hERG testing).

---

### 3. PK / Unbound Exposure vs `IC50` Realism & Chronic vs Pulse Regimen
- **Physicochemical profile:** PubChem CID `10385788` reports `MW 391.5`, `XLogP 2.8` (note `prior_reason` cites `ALogP 3.75`), `TPSA 55.8 Å²`, `HBD 0`, `HBA 4`, `RotB 5`. Passive oral absorption and BBB penetration are plausible (`TPSA < 60 Å²`, `HBD 0`), but P-gp efflux and human clearance are unknown.
- **Primary-target potency mismatch:** In `ZD2138` clinical studies, a high **350 mg** oral dose was needed for 24 h 5-LOX PD, and animal studies showed higher doses were required for rat lung lavage PD than ex vivo whole blood (`PMID 8531100`). Because `CHEMBL21401` inhibits human whole-blood 5-LOX at `100 nM`, reaching micromolar unbound `Cmax` to engage an unproven NLRP3 site chronically would drive **near-complete systemic leukotriene depletion** (risking impaired neutrophil/host defense and altered eicosanoid homeostasis; cf. `PMID 12890715` on 5-LOX/aspirin-triggered lipoxins).
- **Regimen implication:** Chronic daily dosing for aging/inflammaging carries unmitigated lens LCB and chronic 5-LOX suppression risks; even pulse dosing cannot be justified without measured unbound `Cmax`, half-life, and NLRP3 `IC50`.

---

### 4. CAS & Procurement Reality
- **Not catalog-ready:** Despite `"phase": "Catalog"`, `pubchem_cas: []` and PubChem CID `10385788` lists **no Chemical Vendors** (only patent cross-references and database IDs `BDBM50043665`, `SCHEMBL9135429`). Acquisition likely requires custom synthesis from `PMID 8289184`.

---

### Recommended Gating Steps (Before Further GPU MD)
1. **Cell-free NLRP3 target engagement** (SPR/MST or NLRP3 ATPase/MCC950-displacement assay) to confirm direct binding independent of 5-LOX.
2. **Cellular NLRP3 specificity counter-screen** (ASC speck / IL-1β in WT vs `ALOX5`-KO macrophages).
3. **ADME/Safety triage:** Hepatocyte stability (ketone reduction), hERG `IC50`, and 2-day rat lens cholesterol biosynthesis (LCB) screen if advanced.