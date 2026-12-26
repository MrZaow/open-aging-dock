<!-- task_key=deep_red_team:rock2_BROAD_01132:r3 | type=deep_red_team | verdict=PATENT_BLOCK | by=@MrZaow (gemini-flash) -->

# Tier 6 Deep Red-Team Audit: Cipargamin (`BROAD_01132`) for ROCK2 (`CHEMBL2973`)

## 1. Executive Summary & Verdict
- **Verdict:** **`PATENT_BLOCK`** (with concurrent translational **`DOWNGRADE_RISK`** flags)
- **Candidate:** Cipargamin (`KAE609`, `NITD609`, `CHEMBL1082723`, PubChem CID `44469321`, CAS `1193314-23-6` / `1252008-89-1`)
- **In-Silico Status:** Docking consensus `-10.971 kcal/mol`, MD `STABLE_BINDER` against `ROCK2` (`CHEMBL2973`)
- **Bottom Line:** Cipargamin is an active **Phase 2 investigational antimalarial** (`PfATP4` inhibitor) controlled by Novartis AG / MMV under active composition-of-matter patents expiring ~2028 (pipeline exclusivity tracking `>= 2029`). It has **zero experimental validation** against ROCK2 or any human kinase, extreme plasma protein binding (`> 99.7%`), and no chronic dosing (> 5 days) safety data.

---

## 2. Patent / Freedom-to-Operate (FTO) & Prior Art
- **Active Composition-of-Matter Patents:** Covered by Novartis AG's spiroindolone patent family **`WO2009/132921`** (*Spiro-indole derivatives for the treatment of parasitic diseases*; 2007 priority / 2008 PCT filing), with granted counterparts including **`US8110582`**, **`US8492407`**, and **`EP2285784`**.
- **Expiry & Commercial Block:** Base 20-year patent terms extend to approximately **April 2028** (before any PTA/SPC extensions), and Novartis pipeline disclosures track exclusivity horizons **`>= 2029`** for Phase 2 malaria indications (`NCT01524341`, `NCT01860989`, `NCT04675931`, `NCT05750628` [recruiting], `NCT07811882`). No generic or OTC pathway exists.
- **PubMed Novelty (`ROCK2`):** **Novel computational hypothesis, zero wet-lab proof.** `pubmed_novelty` returned 0 hits; literature searches confirm cipargamin is exclusively characterized as a *Plasmodium* `PfATP4` inhibitor (`IC50 = 0.5–0.9 nM` in `CHEMBL364`).

---

## 3. ChEMBL Selectivity & Close-Analog Audit (`>= 0.70` Tanimoto)
- **Target Gap:** Across **15** ChEMBL compounds with Tanimoto similarity `>= 0.70` to cipargamin (including `CHEMBL1082723`, `CHEMBL1082724`, `CHEMBL1082725` [88.9%], `CHEMBL1086478` [88.9%], `CHEMBL5423728` [82.8%], `CHEMBL4071177` [80.7%], `CHEMBL1084948` / `CHEMBL1086475` [78.2%], `CHEMBL1083219` / `CHEMBL1084349` [77.6%], and `CHEMBL1085369`–`CHEMBL1083769` [72.4%]), **none have reported `ROCK2` (`CHEMBL2973`) or human kinase bioactivity**.
- **Off-Target Profile (`CHEMBL1082723`):** Broad GPCR/enzyme screening showed `IC50 > 10,000–30,000 nM` across adrenergic, dopamine, serotonin, opioid, muscarinic, histamine, COX-1/2, and PDE3/4D panels. Minor off-target hits include human **Adenosine A3 receptor** (`CHEMBL256`, `IC50 = 8,300 nM`) and **CYP2C9** (`CHEMBL3397`, `IC50 = 5,420 nM`; closer analogs `CHEMBL1084349` and `CHEMBL1083769` inhibit CYP2C9 at `1,720 nM` and `1,510 nM`, respectively).
- **Mandatory Counter-Screens:** Because `ROCK1`/`ROCK2` share high ATP-pocket conservation and PfATP4 is the high-affinity primary target (`0.5–0.9 nM`), any preclinical follow-up requires enzymatic `ROCK2` vs `ROCK1` selectivity panels and kinome-wide profiling plus `PfATP4`/host ATPase counter-screening.

---

## 4. Clinical PK, Oral Bioavailability & Dose Realism
- **Physicochemical & Oral Absorption:** MW `390.2` g/mol, `XLogP = 3.9` (PubChem) / `LogP = 4.7` (ChEMBL), `0` rotatable bonds, aqueous solubility `39.0 µg/mL` (ChEMBL). Oral absorption is rapid with roughly dose-proportional exposure across `10–150 mg` single and `10–50 mg` QD × 3-day regimens (`PMID:34410358`, `PMID:34930267`). Unchanged parent accounts for ~75–76% of circulating plasma radioactivity, with minor oxidative metabolism (e.g., M23).
- **Human PK (`NCT04321252`, `PMID:39058022`):** IV SAD (`10.5–210 mg`) and MAD (`60` and `120 mg` QD × 5 days) showed low clearance (`2.43–4.33 L/h`), moderate volume of distribution (`92.9–154 L`), long terminal `t1/2` (`21.9–38.9 h`), and `1.51–2.43×` accumulation over 5 days.
- **Unbound `Cmax` Bottleneck:** Human plasma protein binding is **> 99.7%** (`fu < 0.003`). Even at total `Cmax` of `1,000–3,000 ng/mL` (`2.56–7.69 µM`, observed at high therapeutic/IV doses; vs `~14 ng/mL` at `1 mg` oral), unbound `Cmax` is only **`< 7.7–23 nM`** (and `< 0.11 nM` at `1 mg`). Thus, only sub-10 nM cellular ROCK2 potency—not yet demonstrated—would achieve target engagement at tolerable human doses. Phytosome/liposomal delivery is unnecessary for oral absorption, as unchanged parent already absorbs well, though high PPB limits free exposure.

---

## 5. Safety, Toxicity & Regimen Classification
- **hERG / QT (`CHEMBL240` & `PMID:39058022`):** ChEMBL hERG `IC50 = 30,440 nM` (`> 30,000 nM` repeat; 44.9–52.0% inhibition at top concentration), and tested analogs (`>= 0.70` Tanimoto) all show `IC50 > 30,000 nM`. Clinically (`PMID:39058022`), model-predicted ΔΔQTcF `>= 10 ms` was excluded up to `6,470 ng/mL` (`~16.6 µM` total), though authors cautioned inadequate Fridericia QT correction.
- **DILI / Hepatic Safety (`PMID:32561392`, `PMID:34930267`):** Earlier Asian malaria and CHMI studies flagged transient Grade 2–4 ALT/AST elevations. In the dedicated Phase 2 African hepatic safety trial (`NCT03334747`, `PMID:34930267`), `>= 2` CTCAE grade ALT/AST increases occurred in `2/135` cipargamin patients vs `2/51` artemether-lumefantrine controls (no Hy's Law; acute malaria likely confounded earlier cohorts). However, **no multi-week or chronic safety data exist**.
- **Cytotoxicity / AMES:** HepG2 `CC50 > 25,000 nM`, C6 `CC50 > 50,000 nM`, THP-1 `CC50 = 14,000 nM` (ChEMBL). Public AMES genotoxicity data were not found in ChEMBL/EuropePMC abstracts and remain an open prerequisite.
- **Regimen Classification:** **`INTERMITTENT_PULSE_ONLY`** (unsuitable for chronic daily geroprotective dosing given `t1/2` up to `38.9 h` accumulation, absence of >5-day toxicology, CYP2C9 inhibition, and historical LFT monitoring needs).
- **Lab & OTC Access:** Confirmed CAS `1193314-23-6` / `1252008-89-1`. Available strictly as a **Research-Use-Only** chemical from MedChemExpress, Cayman Chemical, and Selleckchem; **not available OTC or as a cheap generic**.