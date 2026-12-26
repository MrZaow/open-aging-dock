# Tier 1 Primary Audit — Rebamipide (`CHEMBL1697771`) × 15-PGDH (`CHEMBL1293255`)

**Verdict:** `UNCERTAIN_NEEDS_DATA` | **Regimen Fit:** `INTERMITTENT_PULSE_ONLY` *(for systemic 15-PGDH inhibition; conventional 100 mg TID oral dosing is tolerated chronically for GI mucosa)*

## 1. Executive Summary

Rebamipide (`CAS 90098-04-7`, `CID 5042`, `DB11656`, `UNII LR583V32ZR`, `ATC A02BX14`) is an off-patent 2-(1H)-quinolinone gastroprotectant launched in Japan ~1990 (`PMID:16184418`; not US FDA- or EMA-approved). It docks across the human 15-PGDH (`HPGD`, UniProt `P15428`) active-site pocket (`-9.781 kcal/mol`, `max_tanimoto = 0.2055`) with benign clinical safety (no CYP inhibition or QTcF prolongation up to `3.46 µg/mL` total via prodrug SA001).

**Why `UNCERTAIN_NEEDS_DATA`:**
1. **Split novelty:** Direct enzymatic inhibition (`IC50`/`Ki`/`Kd`) of 15-PGDH is **untested/novel** (`0` hits in ChEMBL, BindingDB, PubMed, EuropePMC, OpenAlex), yet **mouse gastric `15-PGDH` mRNA downregulation** (`-26%` at `30 mg/kg`, `-89%` at `100 mg/kg` PO) is **prior art** (`PMID:21373268`), with conflicting rat/skin findings (`PMID:8393757`, `41155424`).
2. **Oral exposure gap:** BCS Class IV properties (`%F <10%`, `98.4–98.6%` plasma protein binding, `t1/2 ~1.9–2.0 h`) cap conventional `100 mg` PO `Cmax,u` at **`8.2–9.5 nM`** (and `600 mg` PO at only **`9.5–10.9 nM`**)—**~7.7× below** even the optimistic docking-derived `Kd` (`67.7 nM`) and **>100× below** typical unoptimized hits (`1–10 µM`).
3. **Missing gates:** No `MD` simulation or recombinant `IC50`/`Ki` exists, and the docked SMILES is **racemic** (`InChIKey: ALLWOAVDORUJLA-UHFFFAOYSA-N`). Only high potency (`IC50 ≤100 nM` with prodrug **SA001**), local delivery, or redesign makes this actionable.

## 2. Chemical Identity, Structural Fit & Target Benchmark

| Field | Verified Value |
| :--- | :--- |
| Identifiers | `CHEMBL1697771`; `CAS 90098-04-7` (`PMID:12236047`); `CID 5042`; `DB11656`; `KEGG D01121`; `UNII LR583V32ZR`; `ATC A02BX14` |
| Formula / MW | `C19H15ClN2O4`; MW `370.79 g/mol` (exact mass `370.0720 Da`) |
| SMILES | `O=C(NC(Cc1cc(=O)[nH]c2ccccc12)C(=O)O)c1ccc(Cl)cc1` *(racemic; resolve R/S!)* |
| Physchem | `QED 0.6424`; `pKa 3.38` (`PMID:40094150`); HBD `3`, HBA `4` (6 N/O), TPSA `~95.5–99.3 Å²` (est.), RotBonds `5–6` |
| Target / PDBs | `15-PGDH` (`HPGD`, `CHEMBL1293255`, UniProt `P15428`). PDBs: `2GDZ` (1.65 Å), `8CVN` (2.4 Å), `8CWL` (2.9 Å), `8FD8` (3.3 Å), `9PFL` (1.65 Å), `9PFM` (1.88 Å) |
| Docking | Consensus **`-9.781 kcal/mol`** (`conf1 -9.903`, `conf2 -9.659`); `14` contacts, `2` polar; `max_tanimoto 0.2055`; `MD`: `null` |
| Contacts | `ALA140_A, GLN148_A, GLY184_A, ILE190_A, LEU139_A, MET143_A, NAD302_A, PHE185_A, PRO183_A, SER138_A` |

**Structural assessment:** UniProt `P15428` places **Tyr151** as proton acceptor, **Ser138** and **Gln148** as substrate-binding residues, and `186–188` within the NAD+ site. The pose contacts **both** `SER138` and `GLN148` plus the `PRO183–GLY184–PHE185–ILE190` loop and `NAD302`, paralleling **(R)-SW033291** (`Ser138`, `Gln148`, `Tyr151`; `PMID:34641449`). *Caveat:* carboxylates near polar catalytic/NAD+ pockets often receive inflated empirical scores; enantiomer-resolved MD in `2GDZ`/`9PFL` is essential.

**Aging target benchmark:** 15-PGDH inhibition rejuvenates aged muscle/sarcopenia (`PMID:33303683`, *Science* 2021), neuromuscular synapses (`PMID:37820010`, *Sci Transl Med* 2023), bone-marrow/colon/liver regeneration (`PMID:26068857`, *Science* 2015), BBB integrity in AD/TBI (`PMID:40397680`, *PNAS* 2025), and OA cartilage (`PMID:41308124`, *Science* 2026). **SW033291** benchmarks at **`Ki_app = 0.1 nM`**, **`IC50 = 1.5 nM`** (vs 6 nM enzyme; non-competitive vs PGE2 ≤40 µM), cellular **`EC50 ≈ 75 nM`** (A549; `PMID:26068857`).

## 3. Novelty, Prior Literature & Off-Target Profile

| Source | Key Finding | Evidence Type |
| :--- | :--- | :--- |
| ChEMBL / BindingDB | `0` curated ChEMBL mechanisms (`CHEMBL1697771`); `0` rebamipide/quinolinone hits in BindingDB `P15428` (`1,400` ligands). Only compound-search hit: **UBASH3B `IC50 = 3,000 nM`**. | Database / biochemical |
| `PMID:21373268` (`PMC3045688`, 2011) | Oral rebamipide (`30`, `100 mg/kg`) in mice **cut gastric `15-PGDH` mRNA by `26%`/`89%`**, doubled `COX-2` mRNA (COX-1 unchanged), left ex vivo PGE2 synthesis unchanged, and raised tissue PGE2 `1.4×`. Proposed EGFR/MAPK mechanism; **no enzyme assay**. | In vivo mouse mRNA |
| `PMID:8393757` (1993) | Rat stomach (`100–500 mg/kg` IP): PGE2, 6-keto-PGF1α, TXB2, and **15-keto-13,14-dihydro-PGE2** all rose several-fold → **biosynthesis induction, NOT blocked catabolism**. | Ex vivo rat eicosanoids |
| `PMID:41155424` (`PMC12562944`, 2025) | Topical hair model: **no change in skin `Ptges`/`Hpgd` mRNA**; effect attributed to **direct EP4 receptor binding** (PI3K/ERK autophagy/lipolysis). | Mouse skin RNA-seq/binding |
| `PMID:15556137` (2004) | **CCK1 receptor** partial agonist/antagonist (`IC50 = 37.7 µM`, rat pancreatic acini) | Radioligand binding |
| `PMID:16184424` (2005) | Transient `COX-2` (not `COX-1`) transcriptional induction in rat RGM1 cells | In vitro mRNA/WB |
| `PMID:22890185`, `31339809`, `35118894` | Attenuated OA cartilage loss, MMPs, ADAMTS5, IL-1β (PO/IA NPs); phenocopies `PMID:41308124` | Rodent OA |
| `PMID:26849241`, `32865051`, `37148771` | Reduced rat CCl4 fibrosis (elevated liver PGE2/IL-10, `60–100 mg/kg`), MTX liver injury & I/R damage (`100 mg/kg` PO) | Rodent liver |
| `PMID:40573168` (`PMC12196254`, 2025) | In silico AD study; **erroneously labels rebamipide "FDA-Approved"** (contradicted by openFDA) | In silico |

**Synthesis:** *Catalytic* 15-PGDH inhibition is untested in public records, whereas *transcriptional* suppression in mouse stomach is already known (`PMID:21373268`). Convergent OA/liver phenotypes justify direct enzyme testing with EP4/COX-2 epistasis controls.

## 4. Human Oral PK, Free-Concentration Math & Delivery Rescue

**ADME:** BCS Class IV (`pKa 3.38`; `PMID:39370903`, `40094150`). Oral **`%F < 10%`** (rat absolute `%F = 4.8%`, `PMID:15521332`; human `<10%` cited in `PMID:34904202`, `36678630`). Double-peak profile via pH-dependent lower-GI absorption and **P-gp (MDR1)/MRP** efflux (not BCRP; `PMID:27557477`); `2.6–3.3×` PK variability with conflicting `MDR1 3435C>T` findings (`PMID:28316019` vs `20110013`). **Minimal first-pass metabolism:** minor CYP3A4 **6-/8-hydroxylation** (`8-OH Km = 1.35 ± 0.20 mM`, `Vmax = 0.32 ± 0.34 nmol/min/mg`; `PMID:12162853`), slight clearance share; `~10%` excreted unchanged in urine, rest in feces (`PMID:40094150`, secondary review—verify primary monograph). **Plasma protein binding: `98.4–98.6%`** (`fu = 0.014–0.016`, midpoint `0.015`; `PMID:40094150`). **BBB/CNS:** Predicted very poor (anionic COOH, `TPSA ~95.5–99.3 Å²`, `fu 0.015`, P-gp/MRP substrate)—unsuitable for AD/BBB 15-PGDH (`PMID:40397680`).

| Regimen / Formulation (Ref) | Total `Cmax` (ng/mL) | Total (nM) | `Cmax,u` (nM) | vs `Kd_theo` (`67.7 nM`)* | vs `1 µM` |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Tablet **100 mg PO**, n=27 (`PMID:17536891`) | 216.19 | 583.1 | **8.2–9.3** *(8.8)* | **0.13×** (7.7× low) | 0.009× |
| Granule **100 mg PO**, n=27 (`PMID:17536891`) | 241.82 | 652.2 | **9.1–10.4** *(9.8)* | **0.14×** (6.9× low) | 0.010× |
| Tablet **100 mg PO**, n=30 (`PMID:20110013`) | 220.57 ± 107.48 | 594.9 | **8.3–9.5** *(8.9)* | **0.13×** (7.6× low) | 0.009× |
| Tablet **200 mg PO**, n=6 (`PMID:36678630`) | 158.73 ± 87.37 | 428.1 | **6.0–6.9** *(6.4)* | **0.09×** | 0.006× |
| Tablet **600 mg PO**, n=5 (`PMID:36678630`) | 252.82 ± 46.06 | 681.8 | **9.5–10.9** *(10.2)* | **0.15×** *(ceiling)* | 0.010× |
| **SA001 240 mg** SD, n=6 (`PMID:36678630`) | 785.68 ± 393.39 | 2,118.9 | **29.7–33.9** *(31.8)* | **0.47×** (`5.45×` GMR) | 0.032× |
| **SA001 720 mg** SD, n=5 (`PMID:36678630`) | 2,772.00 ± 452.31 | 7,475.9 | **104.7–119.6** *(112.1)* | **1.66×** (`11.94×` GMR) | 0.11× |
| **SA001 1080 mg** SD, n=6 (`PMID:36678630`) | 3,458.74 ± 715.20 | 9,328.0 | **130.6–149.3** *(139.9)* | **2.07×** | 0.14× |
| **SA001 540 mg BID** SS, n=6 (`PMID:36678630`) | 2,001.88 ± 616.93 | 5,399.0 | **75.6–86.4** *(81.0)* | **1.20×** | 0.081× |

*\*`MW = 370.79`; `fu = 0.014–0.016`. `Kd_theo = exp(-9.781/RT) = 67.7 nM` at 298.15 K (`conf1 55.1`, `conf2 83.2 nM`)—docking routinely overestimates potency 10–1,000×. Tablet `t1/2 = 1.93–1.97 h`, `Tmax = 2.1–2.5 h`, `AUC0–inf ≈ 924 ng·h/mL` (`PMID:20110013`, `17536891`). Raising tablet dose `200→600 mg` lifts `Cmax` only `1.59×` and `AUC` `1.66×` (dissolution ceiling).*

**Delivery options:** (1) **SA001 mofetil-ester prodrug** (`NCT05303961`, `PMID:36678630`; Ph2a pSS well-tolerated `360–1080 mg/d × 8 wk`, negative efficacy, `PMID:41599786`) raises `Cmax,u` `~8–14×` (`81–140 nM`; `t1/2` `2.3–21.7 h`). (2) **Formulations:** nanocrystals (`3×` solubility, `PMID:39370903`), cocrystals (`1.6–2.5×` rel. `%F`, `PMID:34904202`), lipid nanoemulsions (`4.32×` rat `%F`, `PMID:30604333`), solid dispersions (`PMID:24895145`). (3) **Local:** gastric lumen (`100 mg/250 mL ≈ 1.08 mM` nominal), **intra-articular PLGA/mPEG-PDLLA NPs** (`PMID:35118894`), ophthalmic `2%` (`NCT00885079`).

## 5. Safety, DDI, Regulatory Status & Commercial Access

| Domain | Verified Evidence | Risk |
| :--- | :--- | :--- |
| Common AEs | KIDS-KAERS (`101,735` PUD/GERD reports, `PMID:35552457`): somnolence (`n=1,285`, ROR `3.04`), dry mouth (`551`), generalized edema (`198`), malaise (`144`), vertigo (`47`), fluid overload (`10`); elderly AEs non-serious (`2–9 d`) | Low |
| hERG / QT | No patch-clamp hERG `IC50` retrieved; **clinical `ΔΔQTcF` vs conc. regression negative** up to rebamipide `3.46 µg/mL` (`9.3 µM` total) with SA001 (`PMID:36678630`) | Low |
| DILI / FAERS | Hepatoprotective in rat MTX/CCl4/I-R (`PMID:32865051`, `26849241`, `37148771`); `8,866` openFDA FAERS reports (JP origin) need formal review; rare hepatic/cytopenic events require JP label check | Low–Mod |
| Oncology | **15-PGDH is a tumor suppressor** in gastric/CRC/breast/prostate/lung/thyroid cancers (`PMID:21373268`). Conversely, rebamipide *suppressed* rodent gastric cancer (`PMID:25617151`, `12542979`, `27265143`). | Mod (class) |
| CYP / DDI | No CYP1A2/2C9/2C19/2D6/2E1/3A4 inhibition ≤`0.5 mM`; minimal CYP3A4 clearance (`PMID:12162853`, `40094150`). P-gp/MRP substrate (`PMID:27557477`). | Very Low |
| Repro / Genotox | Semen > plasma (ROS drop, `900 mg/d`); **milk excretion → contraindicated in lactation** (`PMID:40094150`). Full ICH Ames/carc/EFD package absent from English public APIs (pull PMDA interview form). | Incomplete |
| Status & Access | **NOT FDA-approved** (`openfda_label` 404; `openfda_ndc`: `2` bulk API drums only, `52048-1982`/`71666-021`, `finished: false`). **NOT EMA-approved.** Rx in JP (Mucosta, `100 mg TID`, 2% eye drops), KR (Mucotra SR, `NCT06668506`), CN, IN, RU, ID; **not US/EU OTC**. | Generic Rx (Asia) / API |

**Regimen fit — `INTERMITTENT_PULSE_ONLY`:** Chronic systemic 15-PGDH blockade (especially via SA001) carries theoretical tumor-suppressor liability and incomplete ICH repro/genotox English documentation; restrict systemic aging exploration to **pulsed cycles** until resolved.

## 6. Go/No-Go Experimental Plan

1. **Chiral 15-PGDH assay:** Resolve `(R)`/`(S)`-rebamipide; measure recombinant human `P15428` `IC50`/`Ki` vs **SW033291** (`IC50 1.5 nM`). *Go:* `IC50 ≤100 nM` (SA001 systemic) or `≤1–5 µM` (local OA/GI only).
2. **Deconvolution:** Quantify cellular PGE2/15-keto-PGE2 ratio, `HPGD` mRNA/protein, and `PTGS2`/`EP4` dependence (`PMID:21373268` vs `41155424`).
3. **MD & tox closure:** ≥100 ns enantiomer-resolved MD in `2GDZ`/`9PFL`; pull Japanese PMDA Mucosta interview form for hERG, genotox, carcinogenicity, and EFD data.