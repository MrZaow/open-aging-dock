<!-- task_key=deep_red_team:15pgdh_CHEMBL6845:r3 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Deep Red-Team Dossier: `15pgdh_CHEMBL6845` (`CHEMBL6845` / `CID 10521037`)

**Verdict: `DOWNGRADE_RISK`** | **Target:** 15-PGDH (`HPGD`, `CHEMBL1293255`, UniProt `P15428`) | **Prior:** `PROMISING_NOVEL` (r2)

**Executive Summary:** `CHEMBL6845` faces **no active composition-of-matter (CoM) patent block** (Wyeth disclosed it in 2000/2004, so exact CoM patentability is dead). However, Tier 6 verification exposes **six downgrade drivers**: (1) prior "tPA 24 uM" is actually a **PAI-1 (`SERPINE1`) assay** (`CHEMBL812497`), while `PTP1B` (`9.0 uM`) used **`2.5 uM` enzyme** (tight-binding floor) inside a cluster reaching **`300 nM` PTP1B** and **`2.3 uM` PAI-1**; (2) **`0/127`** ChEMBL `1,2,4-oxadiazolidine-3,5-diones` reached clinical phase, and **`0/127`** have `hERG`/`Nav1.5`/`Cav1.2`/`BSEP`/`Ames` data; (3) PAINS-free status masks **cyclic N-O ring-opening/cleavage, `E`-allylic epoxidation, and 2-pyridyl CYP coordination** risks; (4) docked contacts omit **`TYR151_A`, `SER138_A`, and lid hinges `PHE185`/`TYR217`** (`PMID:36774348`), and 6-membered heteroaromatic tails reduce TZD 15-PGDH potency (`PMID:20122835`); (5) **zero measured 15-PGDH potency** leaves `Cmax,u` unfeasible unless `IC50 < 50-100 nM`; and (6) **chronic EMT/colon-metastasis risk** (`PMID:36288851`) plus **Epirium Bio `MF-300` (Ph2b `NCT07921420`)** raise the bar.

## 1. Identity, Physicochemical Profile & Sourcing

| Parameter | Value | Red-Team Note |
| :--- | :--- | :--- |
| IDs | `CHEMBL6845` / `CID 10521037` | No INN; `max_phase = null`; `0` CAS RN (`404`) |
| IUPAC | `2-[(E)-3-[3-(pyridin-2-ylmethoxy)phenyl]but-2-enyl]-1,2,4-oxadiazolidine-3,5-dione` | `E`-olefin (`InChI .../b13-8+`) |
| Key / Formula | `UKYBKKOFPSUPFF-MDWZMJQESA-N` / `C18H17N3O4` | Exact `339.1219 Da`; MW `339.35 Da` (`339.3` PC) |
| LogP / PSA | `ALogP 2.21` / `XLogP 2.9`; `PSA 90.12` / `TPSA 80.8 A^2` | `QED 0.74`, `Ro5=0`, `HBD 1`, `HBA 5-6`, `RTB 6`, `0` alerts |
| Prior Art | Cmpd `115` (`PMID:10715163`, *JMC* 2000) & Cmpd `24` (`PMID:15177456`, *BMCL* 2004) | Wyeth (`CHEMBL1132971`, `CHEMBL1147467`) |
| PubChem SIDs | `Thomson Pharma 01115148`, `DiscoveryGate`, `ChemSpider 8696435`, `NextBio`, `ChEMBL`, `BindingDB 50085953`, `27441` | **No Sigma/Enamine/ChemBridge/MolPort SID**; custom synth likely |

Physicochemically, `CHEMBL6845` is leaner than `SW033291` (`CHEMBL4061483`, `CID 3337839`, MW `412.61`, `ALogP 6.18`, `QED 0.38`, `Ro5=1`, `Ki=0.1 nM`, `IC50=0.76-2.53 nM`), which is appealing only if potency and stability validate.

## 2. Patent / FTO & Prior-Art Audit

| Axis | Verified Evidence | Key IDs | Risk |
| :--- | :--- | :--- | :--- |
| Exact CoM | `0` PubChem PatentIDs (`404`); controls pass: aspirin `CID 2244` (`111,537`), `SW033291` `CID 3337839` (`183`), `YM440` `CID 9890786` (`411`). Wyeth analogs `CID 44343903`/`10674201`/`10746742` also `404` | Legacy indexing caveat (`SID 15546891` = Thomson Pharma) | **Low block / Dead CoM novelty** |
| SureChEMBL | Returned `404` on aspirin control (`BSYNRYMUTXBXSQ-UHFFFAOYSA-N`) | REST endpoint unavailable | **Inconclusive** (manual Espacenet/WIPO needed) |
| Legacy Wyeth | Malamas `WO9530664` / `EP0759912` (1995/1997) | >20 yr post-filing (1995-2004 families expired) | **Expired** |
| 15-PGDH Whitespace | `0` EuropePMC `SRC:PAT` hits (`oxadiazolidinedione` + `15-PGDH`/`HPGD`); `0/127` ChEMBL analogs tested on `CHEMBL1293255` | `max_tanimoto = 0.2564` | **Clear scaffold** |
| Active 15-PGDH IP | Thienopyridines/amides/bicyclics, TZDs, hair/skin heterocycles | `US-9790233-B2` (2017), `US-10869871-B2` (2020), `US-11345702-B1` (2022), `WO2010077101`/`US2011269954`/`EP2383263`, `WO2010129712`, `EP1358868`/`US7705041`/`FR2846230`/`FR2891543` | **Moderate MoU** (claim-chart needed) |
| Clinical Lead | Epirium Bio `MF-300` (`0` `SRC:PAT` hits under `"Epirium"`; filings likely under licensor) | `NCT07613684` (Ph1 done), `NCT07921420` (Ph2b) | **High diligence priority** |

Conclusion: **Not a `PATENT_BLOCK`**, but exact-molecule CoM exclusivity is gone; derivative bioisostere hopping is required for strong IP plus MoU freedom-to-operate clearance.

## 3. Structure, Mechanism & Benchmark Gap

Human 15-PGDH (`P15428`, 266 aa) relies on catalytic **`Tyr151`**, substrate **`Ser138`/`Gln148`**, and an **induced-fit lid gated by `Phe185`/`Tyr217`** (`PMID:36774348`, *Nat Commun* 2023; PDB `8CVN` 2.4 A [`SW209415`/`SWL`], `8CWL` 2.9 A [`SW222746`], `8FD8` 3.3 A [`NADH`], `9PFL` 1.65 A [`A1CH2`/`NAD`], `9PFM` 1.88 A; cf. `2GDZ` 1.65 A [`NAD`, `PMID:21072165`]).
- **Pose gap:** Docked contacts (`GLN147_A, GLN148_A, GLY184_A, ILE190_A, ILE210_A, LEU139_A, LEU191_A, MET143_A, MET213_A, NAD301_A`; `-9.914 kcal/mol`, `STABLE_BINDER`, RMSD `1.69 A`, MD `-28.36 kcal/mol`) hit `GLN148_A`/`NAD301_A` but **miss `TYR151_A`, `SER138_A`, `PHE185`, and `TYR217`**.
- **SAR mismatch warning:** Adjacent 5-benzylidene-TZDs (`CHEMBL1156934`, `PMID:12220539`, `PMID:20122835`, `PMID:21650226`; `IC50 8-60 nM`, e.g. `CHEMBL590265` `31 nM`, `CHEMBL84603` `45 nM`, `CHEMBL599406` `51 nM`) are **noncompetitive vs `NAD+`/uncompetitive vs `PGE2`**, require unsubstituted imide `NH`, and **lose potency with 6-membered heteroaromatic tails**—mirroring `CHEMBL6845`'s `2-pyridyl` ether!
- **Benchmark gap:** `CHEMBL6170291` reaches `IC50=0.05 nM` (`CHEMBL6115043`, `PMID:40104792`); `SW033291` has `Ki=0.1 nM`, `IC50=0.76-2.53 nM` (`CHEMBL4049436`/`CHEMBL5726509`). `CHEMBL6845` has **zero experimental 15-PGDH data**.

## 4. Close-Analog Selectivity & Class Scan

**Misannotation & tight-binding catches:** Assay `CHEMBL812497` (`CHEMBL1873`, `24 uM`, `PMID:15177456`) measures *"inhibition of tPA **by PAI-1**"*—i.e., **`PAI-1` inhibition** (bleeding/fibrinolysis risk), **not** direct tPA inhibition. Assay `CHEMBL768925` (`PTP1B`, `9.0 uM`) used **`2.5 uM` enzyme**, creating a tight-binding floor at **`[E]/2 = 1.25 uM`** (Morrison bound `Ki,app <= 7.75 uM`, potentially tighter).

| Compound | Sim | Change | `PTP1B` (`CHEMBL1132971`/`5244260`) | `PAI-1` (`CHEMBL1147467`) | Notes |
| :--- | :---: | :--- | :--- | :--- | :--- |
| **`CHEMBL6845`** | `1.000` | `2-pyridyl` (`115`/`24`) | `9,000 nM` (`2.5 uM` [E]); rat `5%@50 uM` | `24,000 nM` (`pChEMBL 4.62`) | `0` alerts |
| `CHEMBL117243` | **`0.759`** | `phenyl` (`>=0.70` hit) | ND | `24%@25 uM` | `0` alerts; `CID 44343903` |
| `CHEMBL117511` | `0.688` | `2-Ph-benzyl` | ND | **`2,300 nM`** (10x) | `pChEMBL 5.64` |
| `CHEMBL7083` | `0.662` | `5-Ph-oxadiazole` | **`3,000 nM`** (rat `17%`) | ND | — |
| `CHEMBL7251` | `0.662` | `3,5-diCF3-benzyl` | **`4,100 nM`** | **`9,400 nM`** | Dual hit |
| `CHEMBL269254` | `0.603` | `Bu-benzofuran` | **`2,700 nM`** (rat `33 uM`) | ND | — |
| `CHEMBL7084`/`117803` | `0.588` | Inv. `3,5-diCF3` (`E/Z`) | `12,000 nM` (rat `64%`) | **`5,290`/`7,200 nM`** | — |
| `CHEMBL7048` | `0.584` | Diaryl-oxazole | **`300 nM`** (30x; `PMID:32871344`) | ND | *ob/ob* glu `-25%`, ins `-30%` |
| `CHEMBL7029` | `0.579` | `4-CF3-Ph` oxazole | Rat `49%@50 uM` | ND | *db/db* glu `-62%`, ins `-86%` |
| `CHEMBL414014` | `0.569` | Propargyl | `25,000 nM` (rat `62%`) | ND | Dundee alert `C#C` |

Full series: `PTP1B` `120-71,000 nM` (`n=35`; best `CHEMBL265665=120 nM`, `CHEMBL6518=160 nM`); `PAI-1` `390-24,000 nM` (`n=17`; best `CHEMBL116137=390 nM`, `CHEMBL115982=680 nM`). Only one `>=0.70` neighbor exists (`CHEMBL117243`, no PTP1B data), confirming this *N*-allyl core is a **dual PTP1B/PAI-1 scaffold**.

**Whole-class ChEMBL scan (`n=127` `1,2,4-oxadiazolidine-3,5-diones`):**
- **`0/127`** clinical (`max_phase=[]`). Even bis-oxadiazolidinedione `YM440` (`CID 9890786`, `PMID:10726922`, non-PPARgamma hypoglycemic) has `0` ClinicalTrials.gov entries.
- **`0/127`** `hERG` (`CHEMBL240`), `Nav1.5`, `Cav1.2`, `BSEP`, or `Ames` assays (data vacuum, **not** proven clean).
- Target profile: `PTP1B` (180), rodent glucose/insulin (114), `PAI-1` (19), ~78 glutamate receptor records (quisqualate `CHEMBL279956`/`168279`—not directly applicable without the alpha-amino acid), `CYP3A4` (`1.0 uM`, `CHEMBL279956`), `TXNRD1` (`0.71-4.7 uM`), `HepG2` cytotox (`11.2 uM`, `CHEMBL1405668`), `FXR` (`1.22 uM`, bile-acid conjugate `CHEMBL3138034`), and **`cPLA2` (`6.7-50 uM`, `CHEMBL208972`/`1148667`)**—a critical **pathway-opposing** counter-screen (suppresses PGE2 upstream).

## 5. Free-Concentration (`Cmax,u`), Safety & FTO Liability Table

Modeling **90% target engagement (`Cmax,u = 9 x IC50`, Hill=1)** for typical acidic-dione PPB (`fu=0.05`/`0.01`, cf. 18x+ rat membrane shift):

| Hypoth. `15-PGDH IC50` | `Cmax,u` (90%) | `Cmax,tot` (`fu=0.05` / `0.01`) | Est. Dose* (`fu=0.05`) | `PTP1B` Margin (`9 uM`) / occ. | `PAI-1` Margin (`24 uM`) / occ. | Status |
| :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `10 nM` | `0.090 uM` | `1.80` / `9.00 uM` | `~86 mg` | `900x` / `1.0%` | `2,400x` / `0.4%` | Viable if ADME/Tox clean |
| `100 nM` | `0.900 uM` | `18.0` / `90.0 uM` | `~855 mg` | `90x` / `9.1%` | `240x` / `3.6%` | Marginal (`<100x` PTP1B) |
| `1,000 nM` | `9.00 uM` | `180` / `900 uM` | `~8.5 g` | `9.0x` / `50.0%` | `24x` / `27.3%` | **FAIL** |
| `5,000 nM` | `45.0 uM` | `900` / `4,500 uM` | `~43 g` | `1.8x` / `83.3%` | `4.8x` / `65.2%` | **FAIL** |

*\*MW `339.35`, `Vdss=1 L/kg`, `F=0.5`, `70 kg` human; `fu<0.01` multiplies dose burden 5x.*

| Risk Axis | Rating | Key Liability | Required Counter-Screen / Gate |
| :--- | :---: | :--- | :--- |
| **FTO / IP** | LOW-MOD | `0` PC patents; expired `WO9530664`; dead CoM novelty; active MoU patents | Claim-chart `US-9790233-B2`/`10869871-B2`/`11345702-B1` |
| **Selectivity** | HIGH | Unproven `15-PGDH`; `PTP1B` `9 uM` (`2.5 uM` [E]), `PAI-1` `24 uM`, 6-ring tail SAR risk | `15-PGDH` (`<=50 nM`), `PTP1B` (`[E]<=50 nM`), `PAI-1`, `cPLA2`, `TXNRD1`, `PPARgamma` |
| **Chem/ADME** | HIGH | **N-O** cyclic imide hydrolysis/reductive cleavage; **`E`-allylic** epoxidation; **`2-pyridyl`** O-dealkylation/CYP coordination | pH 1.2/7.4 + plasma stability, HLM/MLM, GSH trap, CYP panel (`>10 uM`) |
| **Tox / QT** | HIGH (GAP) | `0/127` `AMES`/`hERG`/`Nav1.5`/`Cav1.2`/`BSEP`; acidic-dione DILI precedent (`PMID:36386134`) | Mini-Ames (`±S9`), MNT, manual `hERG` (`>30x Cmax,u`), BSEP, PHH ATP |
| **On-Target** | MOD-HIGH | Tumor suppressor (`PMID:34655851`/`37500770`); `SW033291` **increased CRC liver metastasis/EMT** (`N-cadherin`, `Snail`, `Twist2`, `PMID:36288851`); LOF = pachydermoperiostosis (`PMID:20406614`/`31063976`/`39878145`) | Pulse/intermittent dosing; CRC risk exclusion |
| **Competition** | HIGH | `MF-300`: Ph1 done (`NCT07613684`, n=100, SAD 75-800 mg, MAD 75-200 mg QD x5d); Ph2b sarcopenia (`NCT07921420`, n=225, 75/200 mg QD x24 wk); aged mice (`PMC11693172`) | Tissue/BBB edge (`PMID:40397680`/`42398271`) |

## 6. Chronic vs Pulse Feasibility & Go/No-Go

Regenerative 15-PGDH biology spans sarcopenia (`PMID:33303683`, `PMID:43176735`), OA (`PMID:41308124`), AKI/CIAKI (`PMID:33135478`, `PMID:33459127`), MASH (`PMID:40643509`), stroke (`PMID:38188604`), and AD/PD (`PMID:40397680`, `PMID:42398271`), but **chronic systemic dosing of an unproven `1,2,4-oxadiazolidine-3,5-dione` is unwarranted**. Intermittent dosing (cf. `MF-300` EOD, `PMC11693172`) mitigates oncologic/metabolite accumulation only if potency hits `<50 nM`.

**Go/No-Go:** (1) Source `CHEMBL6845` + a 5-ring tail analog (`PMID:20122835` test); run human `15-PGDH` `IC50` (`±NAD+`), DSF, `0.01%` Triton aggregation, and NADH fluorescence-quench controls (**kill if `>500 nM`**). (2) Run `PTP1B`/`PAI-1`/`cPLA2`/`TXNRD1` + plasma/pH 7.4 stability + HLM/GSH-trap LC-MS. (3) If validated, **bioisostere-swap the N-O ring** (tetrazole/acylsulfonamide) and saturate the allylic alkene for CoM IP and metabolic safety, targeting `TYR151`/`PHE185`/`TYR217`.