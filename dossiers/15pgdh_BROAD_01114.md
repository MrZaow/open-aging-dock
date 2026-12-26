# Tier 1 Primary Audit: Cinacalcet (`BROAD_01114`) vs 15-PGDH (`CHEMBL1293255`)

**Verdict / Regimen Classification:** `REJECTED_CLINICAL_SAFETY` (neither `CHRONIC_DAILY_CANDIDATE` nor `INTERMITTENT_PULSE_ONLY` is safe for normocalcemic aging repurposing)

---

## 1. Structural & Target Summary
- **Candidate:** Cinacalcet (`BROAD_01114`, PubChem `CID 156419`, `CHEMBL1201284`, CAS `226256-56-0` / `1025064-29-2`), MW `357.4` g/mol, `XLogP = 6.1`, `QED = 0.5224`, `RotatableBondCount = 6`.
- **Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH` / `HPGD`, `CHEMBL1293255`).
- **In Silico Docking:** Consensus `-9.992 kcal/mol` (Conf1 `-10.306 kcal/mol`, Conf2 `-9.678 kcal/mol`), `16` contacts (`1` polar) engaging `NAD302_A` and active-site residues (`LEU139_A`, `ALA140_A`, `MET143_A`, `GLN148_A`, `GLY184_A`, `ILE190_A`, `LEU191_A`, `ILE194_A`, `ILE210_A`). `md_verdict` is `null` (no MD validation yet).

---

## 2. Literature Novelty & ChEMBL Pharmacology
- **PubMed / EuropePMC Novelty:** Search across EuropePMC (`cinacalcet AND ("15-PGDH" OR HPGD OR "hydroxyprostaglandin dehydrogenase")`) returned only 4 records (`PMID:37153788`, `PMID:39770982`, `PMID:36267284`, `PMID:27142790`), with **no published direct biochemical `IC50`/`Ki` inhibition of 15-PGDH** (`max_tanimoto = 0.1974` vs known 15-PGDH inhibitors).
- **Biological Confound (`PMID:37153788`):** Cinacalcet acts as a potent positive allosteric modulator (calcimimetic) of the Calcium-Sensing Receptor (CaSR). In intestinal inflammation models (`PMID:37153788`), CaSR activation by cinacalcet promoted pro-inflammatory PGE2 signaling, whereas CaSR antagonism (NPS 2143) increased protective `15-PGDH` (`HPGD`) expression—meaning systemic CaSR agonism may functionally oppose desired 15-PGDH/PGE2 tissue homeostasis in the gut.
- **ChEMBL Off-Targets (`CHEMBL1201284`):** Bioactivity screening shows only weak micromolar off-target potencies: `CHEMBL6032` (EHMT2, `Potency = 1258.9 nM`), `CHEMBL395` (HepG2 cytotoxicity screen, `Potency = 12589.3 nM`), `CHEMBL5514` (Huntingtin, `15848.9 nM`), `CHEMBL1293231` (ROR-gamma, `15848.9–35481.3 nM`), `CHEMBL1293258` (SMAD3, `35481.3 nM`), and `CHEMBL1795087` (USP1, `35481.3 nM`).

---

## 3. Human Oral Bioavailability, PK & Dose Realism
- **Oral Bioavailability (`%F`) & Food Effect:** Absolute fasting oral bioavailability is **~20%–25%** (`XLogP = 6.1`), limited by low aqueous solubility and extensive hepatic first-pass metabolism (`CYP3A4`, `CYP2D6`, `CYP1A2`; `PMID:42787054`, `PMID:42872688`). Administration with food increases `Cmax` by **65%–82%** and `AUC` by **50%–68%** (`Tmax = 2–6 h`, `t1/2 = 30–40 h`, `Vd ≈ 1,000 L`); phytosome/sublingual delivery is not required clinically when dosed with meals, though nanocrystal formulations have been explored experimentally (`PMID:42787054`).
- **Unbound Plasma `Cmax` vs Predicted Affinity:** Over therapeutic once-daily doses (`30–180 mg`), total `Cmax` scales proportionally from **~5–6 ng/mL** (~`14–17 nM` total, low fasted single dose) to **~10–25+ ng/mL** (~`28–70+ nM` total, fed/higher doses). Because plasma protein binding is **93%–97%** (`fu ≈ 0.03–0.07`), **free (unbound) plasma `Cmax` is only ~0.4–5 nM**. Even assuming optimistic docking-to-affinity translation (~`47 nM` theoretical `Kd` from `-9.992 kcal/mol`), systemic unbound exposure falls roughly an order of magnitude below mid-nanomolar/micromolar target engagement while already fully engaging CaSR.

---

## 4. Clinical Safety & Regimen Assessment (`REJECTED_CLINICAL_SAFETY`)
- **Primary On-Target Toxicity (Hypocalcemia & Arrhythmias):** Cinacalcet (`Phase 4`, `Launched`; trials e.g. `NCT00975000`, `NCT01277510`, `NCT00656032`) suppresses PTH and serum calcium. FDA labeling warns of **severe, life-threatening, and fatal hypocalcemia**, paresthesias, tetany, and generalized seizures, and contraindicates initiation if serum calcium is below normal.
- **Cardiac / Hepatic / Cytotoxicity Profile:** Cinacalcet does **not** directly block hERG channels at therapeutic concentrations and lacks a ChEMBL black-box flag (`black_box_warning = 0`) or classic intrinsic DILI (`CHEMBL1697861` `HepSE_bilirubinemia = 0.0`; HepG2 `12.6 uM`), **but** induces **QT interval prolongation and ventricular arrhythmias (*torsades de pointes*) secondary to hypocalcemia**.
- **Regimen Conclusion:** Classified as **`REJECTED_CLINICAL_SAFETY`**. Its long `30–40 h` terminal half-life precludes safe intermittent pulse dosing without sustained CaSR suppression, and chronic daily use in normocalcemic aging populations poses an unacceptable risk of symptomatic/fatal hypocalcemia, seizures, and arrhythmia at exposures that still yield low (`~0.4–5 nM`) free plasma concentrations.

---

## 5. Commercial & Lab Access
- **Identifiers:** CAS `226256-56-0` (free base; `1025064-29-2` also indexed in PubChem).
- **Access:** **Not OTC**; prescription-only (Rx) generic drug (`30 mg`, `60 mg`, `90 mg` oral tablets) requiring serum calcium monitoring, though widely available as an inexpensive generic and laboratory reagent if pursued strictly as an in vitro tool compound/scaffold starting point.