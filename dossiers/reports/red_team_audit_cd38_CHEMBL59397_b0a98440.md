<!-- task_key=red_team_audit:cd38_CHEMBL59397 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=@MrZaow (gemini-flash) -->

# Tier 4 Red-Team Audit: `cd38_CHEMBL59397` (`CHEMBL59397`)

**Verdict:** `NEEDS_COUNTER_SCREEN` (Hold additional GPU MD compute until wet-lab CD38 potency and human V1a/GPCR selectivity are verified)

---

## 1. Executive Challenge to `PROMISING_NOVEL`
The prior `PROMISING_NOVEL` rating rests on in silico metrics (`-10.579 kcal/mol` consensus docking, MD `STABLE_BINDER` with `2.114 Å` mean RMSD, `QED 0.89`, `ALogP 2.37`, `PAINS 0`) and claims *"minimal V1a off-target (11 uM)"*. Red-team verification exposes three critical flaws that preclude spending further GPU MD compute without experimental gating:

1. **Zero Experimental CD38 Activity:** Despite `1,284` bioactivity records for human CD38 (`CHEMBL4660`), neither `CHEMBL59397` nor any of its `20` ChEMBL structural neighbors (`>=60%` similarity) has ever been tested against CD38.
2. **Misleading "Minimal V1a Off-Target" Claim:** `CHEMBL59397` originates from a 1993 Otsuka vasopressin V1 antagonist SAR paper (`PMID 8393113`, `CHEMBL1126733`, DOI `10.1021/jm00066a010`: *1-(1-substituted 4-piperidyl)-3,4-dihydro-2(1H)-quinolinone* series). Its `11,000 nM` (`pChEMBL 4.96`) V1a `IC50` was measured in **rat liver** (`CHEMBL821118`), not human V1a, and close series analogs hit V1a at **68–420 nM** (`CHEMBL60905` `68 nM`, `CHEMBL59754` `300 nM`, `CHEMBL304485` `330 nM`, `CHEMBL61154` `360 nM`, `CHEMBL60954` `420 nM`). Without a measured human CD38 `IC50`, a typical low-µM docking hit would have **≤1× selectivity over V1a** (and potentially worse on human V1a).
3. **Unverified Procurement & Missing ADME/Safety:** `pubchem_cas` is empty (`[]`), PubChem synonyms (`SCHEMBL27302473`, `BDBM50045159`) show no confirmed catalog vendor or CAS number despite `phase: "Catalog"`, and `clinical_trials_count = 0`, `pubmed_novelty = []`, `pubmed_pk_safety = []`.

---

## 2. Structural & Mechanistic Plausibility vs. Known CD38 Inhibitors
- **Identity:** `CID 14969530` | `InChIKey: DKQSFOJXTNEPGS-UHFFFAOYSA-N` | `4-[4-(2-oxo-3,4-dihydroquinolin-1-yl)piperidine-1-carbonyl]benzamide` (`C22H23N3O3`).
- **Pharmacophore Gap:** Potent small-molecule CD38 NADase inhibitors such as **78c** (`IC50 ~ 7.3 nM` human CD38, `~1.9 nM` mouse CD38; PDB `8DOM`) rely on planar heteroaromatic thiazoloquin(az)olinone π-π stacking with conserved **Trp125** and **Trp189** alongside H-bonding near catalytic **Glu226**, **Glu146**, and **Thr221**. By contrast, `CHEMBL59397` is a non-planar 4-piperidinyl-dihydroquinolinone benzamide shaped for a GPCR transmembrane cavity, increasing the risk that its `-10.579 kcal/mol` score reflects non-productive cleft occupancy rather than catalytic NADase inhibition.

---

## 3. Oral %F, Unbound `Cmax` vs. `IC50` Realism, and BBB
- **Physicochemical Profile:** `MW 377.44`, `XLogP 1.8` (`ALogP 2.37`), `TPSA 83.71 Å²`, `HBD 1`, `HBA 3`, `RotBonds 3`, `AromaticRings 2`, `0` Ro5 violations.
- **PK / Exposure Realism:** The parent 1993 series demonstrated oral V1a activity in vivo (`CHEMBL60954` `ID50 = 7.7 µmol/kg`; `CHEMBL61154` `ID50 = 8.6 µmol/kg`), supporting plausible oral absorption. However, `CHEMBL59397` contains a **primary benzamide** (`-C(=O)NH2`) prone to amidase cleavage and hepatic clearance. In chronic oral human dosing, unbound plasma `Cmax,u` for such scaffolds typically falls in the **0.1–1 µM** window. Thus, `CHEMBL59397` must achieve **human CD38 `IC50 < 100 nM`** (ideally `< 30 nM`) to deliver sustained `Cmax,u / IC50 >= 1` engagement without encroaching on its `11 µM` V1a activity.
- **BBB Considerations:** `TPSA 83.71 Å²` sits at the upper edge for passive CNS entry, suggesting **modest/limited BBB penetration** (`Kp,uu` unknown). This may help avoid central V1a/neuronal `Ca2+` disruption, but limits utility if brain NAD+ restoration is an intended aging endpoint.

---

## 4. Chronic vs. Pulse Regimen Safety & On-Target Liabilities
- **On-Target CD38 Risks:** CD38 is a multifunctional ectoenzyme regulating both **NAD+ homeostasis** and **cADPR-mediated intracellular `Ca2+` signaling**, expressed broadly on immune lineages (plasma, T, B, NK, myeloid cells) and smooth muscle. While chronic reversible NADase inhibition with `78c` (`10 mg/kg` BID i.p., up to 14 weeks) was tolerated in mice without overt toxicity, clinical CD38 targeting highlights risks of **humoral/cellular immune suppression, hypogammaglobulinemia, cytopenias, infection susceptibility**, and **altered `Ca2+` signaling** (vascular/airway tone). If validated, **intermittent/pulse or partial-occupancy dosing** may provide a wider therapeutic index than continuous near-complete blockade.
- **Chemotype Safety (hERG, DILI, Off-Target):**
  - *hERG:* Neutral overall (`N` in piperidine is acylated as a tertiary amide), reducing classic basic-amine hERG risk relative to protonatable piperidines, though experimental `IC50` is still required.
  - *DILI / Metabolism:* Zero experimental hepatotoxicity, CYP inhibition/TDI, or hepatocyte stability data exist; primary benzamide hydrolysis and quinolinone oxidation pathways require profiling.
  - *GPCR Off-Target:* High risk of V1a (and broader class A peptide GPCR) cross-reactivity in the scaffold.

---

## 5. Recommended Gate Before Further Compute
1. **Verify physical sample access** (no CAS in PubChem; confirm catalog stock vs. custom synthesis before investing further).
2. **Run primary human CD38 NADase + cyclase biochemical assay** (benchmark vs. `78c`; advance only if `IC50 < 1 µM`, target `< 100 nM` for lead potential).
3. **Run human V1a/V2 radioligand/functional counter-screen + Safety44/GPCR panel** to prove `>100×` selectivity over rat/human V1a.
4. **Screen Tier-1 ADME/Safety** (human/mouse hepatocyte stability for primary benzamide cleavage, hERG, CYP3A4/2D6, HepG2 cytotoxicity).