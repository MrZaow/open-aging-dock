# Tier 1 Primary Audit: Zaldaride (`BROAD_04748`) vs. Human NLRP3 (`CHEMBL1741208`)

**Verdict:** `REJECTED_CLINICAL_SAFETY` (Disqualified as a clinical/OTC NLRP3 gerotherapeutic repurposing candidate)  
**Regimen Classification:** **`REJECTED_CLINICAL_SAFETY`** *(neither `CHRONIC_DAILY_CANDIDATE` nor `INTERMITTENT_PULSE_ONLY`; may only retain academic utility as an unvalidated cell-free scaffold curiosity after full ion-channel/hERG counter-screening)*

---

## 1. Executive Summary & Target-Docking Verification

Zaldaride (`CGS 9343B`, `KW-5617`, `Zy 17617B` as the 1:1 maleate salt) is a discontinued, gut-focused calmodulin (CaM) antagonist evaluated in short-course (48 h) traveler's diarrhea trials (1993–1995) but never approved by the FDA or EMA. Although no prior publication links zaldaride directly to NLRP3, **its `1-(piperidin-4-yl)-1,3-dihydro-2H-benzo[d]imidazol-2-one` pharmacophore is NOT novel for NLRP3** (it defines known direct ATPase inhibitors `HS203873` and `INF120/156/172`, `PMID:30641048`, `PMID:34209843`). Critically, clinical repurposing fails on **five converging translational gates**: (1) **safety** — CaM-independent voltage-gated K⁺ (`Kv`) channel block (`IC50 = 0.81 µM`, 4× *more potent* than CaM inhibition), broad `Ca²⁺`/`Na⁺`/`nAChR` blockade, cardiodepression, and a high-risk proarrhythmic `1-(piperidin-4-yl)benzimidazol-2-one` structural alert (untested hERG); (2) **anti-aging mechanism conflict** — chloroquine-like **basal autophagy inhibition via lysosomal alkalinization** (`PMID:35285161`); (3) **PK/exposure shortfall** — unverified human PK with analytical calibration in the `pmol/mL` (`nM`) range, strong first-pass extraction, and estimated `Cmax,u ≈ 0.1–3 nM` (14–418× below optimistic docking `Kd ≈ 42 nM`, 330–100,000× below scaffold potency `1–10 µM`); (4) **zero chronic human safety data** (48 h max clinical exposure); and (5) **no approved, generic, or OTC supply**.

### Identity, Stereochemistry & Structure Quality Audit
| Field | Verified Value & Source |
| :--- | :--- |
| **Primary Names / Dev Codes** | Zaldaride (`INN 6904`, Merck Index `m11578`); Maleate: `CGS 9343B`, `KW-5617`, `Zy 17617B` (NCATS lists alt. `CGS-9434B`) |
| **Originators** | Ciba-Geigy / Zyma S.A. (`PMID:3033469`, `PMID:1639914`); Japanese dev: Kyowa Hakko Kogyo (`PMID:9541283`, `PMID:10784416`) |
| **CAS / UNII / PubChem (Racemate FB)** | CAS `109826-26-8` · UNII `GH66PET6S3` · CID `65909` · `CHEMBL1474352` · ChEBI `91604` · `DTXSID7046091` |
| **CAS / UNII / PubChem (Maleate 1:1)** | CAS `109826-27-9` · UNII `K7SG01P7NJ` · CID `6450522` · MW `544.60 Da` (free-base fraction `78.69%`) |
| **Docked Enantiomer `(S)-(+)`** | **Exact match to task SMILES** — CAS `274264-08-3` · UNII `X1ED06YWYN` · CID `92460626` |
| **Opposite Enantiomer `(R)-(-)`** | CAS `274264-05-0` · UNII `9G3080824E` · CID `92169937` |
| **InChIKey / Formula / MW (FB)** | `HTGCJAAPDHZCHL-UHFFFAOYSA-N` · `C26H28N4O2` · `428.54 Da` (`428.5261` exact) |
| **Physchem (`CHEMBL1474352`)** | `aLogP = 4.20`, `TPSA = 55.19 Å²`, `HBA = 5`, `HBD = 1`, `RotB = 3`, `4` Ar-rings, `QED = 0.53`, `Ro5 = 0` viol. |
| **Clinical / Regulatory Status** | Task: `Phase 3`; ChEMBL: `max_phase = 2.0`, `oral = false`, `withdrawn = false`, `first_approval = null`; OpenFDA: `404` (`drugsfda`/`label`/`event`); CT.gov: `0` NCTs |
| **Database QA Flags** | **(a)** Clinical drug is **racemic** `(±)` (`PMID:10784416`), whereas docked SMILES is pure **`(S)-(+)`**; **(b)** `CHEMBL5483013` erroneously encodes *trans*-fumaric acid (`O=C(O)/C=C/C(=O)O`) instead of *cis*-maleic acid (`OC(=O)\C=C/C(O)=O`) |

**NLRP3 Structural Alignment (`CHEMBL1741208`, UniProt `Q96P20`, 1036 aa):** Every docked contact (`ALA227_A`, `ALA228_A`, `MET408_A`, `ILE411_A`, `VAL414_A`, `THR439_A`, `TYR443_A`, `ARG578_A`, `TYR632_A`, `ASP662_A`) matches human `Q96P20` within the canonical **MCC950/CRID3** allosteric pocket spanning Walker A (`226–234`), NACHT (`220–536`), and HD2 (cryo-EM PDB `7PZC`, `3.9 Å`, `PMID:35114687`; crystal PDB `7ALV`, `2.84 Å`, `PMID:34687713`; review `PMID:36669831`). Docking consensus `ΔG = -10.066 kcal/mol` (`-10.026` / `-10.106`) corresponds mathematically to **`Kd = 41.8 nM`** at `298.15 K` (`39.1–44.8 nM`; `80.7 nM` at `310.15 K`), with MD `RMSD = 0.63 Å` and `E_int = -33.65 kcal/mol`. However, whole-molecule docking scores routinely overestimate biochemical potency by 10–1,000×, and low-`Tanimoto` (`0.1591`) reflects the bulky `pyrrolo[1,2-a][4,1]benzoxazepine` substituent rather than true pharmacophore novelty.

---

## 2. Novelty, Analog SAR & Pathway Confounding

- **Direct target novelty (HIGH for exact compound):** Zero hits in PubMed/EuropePMC (`152` total mentions, `85` title/abstract papers), OpenAlex, or BindingDB (`0` affinities) report zaldaride, `CGS 9343B`, `KW-5617`, `Zy 17617B`, or `HTGCJAAPDHZCHL` binding to NLRP3, inhibiting NLRP3 ATPase, or blocking NLRP3-dependent pyroptosis. The single skin-cytokine study (`PMID:11031321`, 2000) showed `25 µM CGS 9343B` failed to rescue CEES-induced IL-1α/IL-1Ra/PGE₂ toxicity in EpiDerm keratinocytes.
- **CRITICAL scaffold precedent (MEDIUM-LOW chemotype novelty):** Zaldaride contains the exact **`1-(piperidin-4-yl)-1,3-dihydro-2H-benzo[d]imidazol-2-one`** motif previously validated as a direct NLRP3 binder/ATPase inhibitor scaffold:
  1. **`HS203873`** (`PMID:30641048`, `DOI:10.1016/j.abb.2018.12.031`): FLECS ATP-sepharose screen identified a `benzo[d]imidazol-2-one` inhibitor targeting NLRP3 ATP-binding/hydrolysis.
  2. **Gastaldi et al. (2021)** (`PMID:34209843`, `PMCID:PMC8271538`, `DOI:10.3390/molecules26133975`): Hybridized `1-(piperidin-4-yl)-1,3-dihydro-2H-benzo[d]imidazole-2-one` with INF39 to yield `INF120` (9), `INF156` (13), and `INF172` (18), inhibiting LPS/ATP-induced THP-1 pyroptosis by `36.4–45.0%` and IL-1β by `20.3–25.2%` at `10 µM` (vs. MCC950 `42.5%` / `37.6%` at `10 µM`; `TC50 = 85.7 to >100 µM`). Notably, induced-fit modeling placed the **benzimidazol-2-one moiety adjacent to `ARG578`**, His663, Lys437, and Leu681 — directly echoing our docked `ARG578_A` contact. By contrast, zaldaride's `4-methyl-4H,6H-pyrrolo[1,2-a][4,1]benzoxazepine` tail is uncharacterized against NLRP3.
- **Upstream pathway confound:** Ca²⁺/calmodulin–CaMKIIδ activates NLRP3 inflammasome assembly (`PMID:30571348`, `DOI:10.1161/circulationaha.118.034621`). Any cellular NLRP3 readout with zaldaride would be severely confounded by Ca²⁺/CaM blockade and lysosomal alkalinization (`PMID:35285161`).

---

## 3. Pharmacology, Off-Target Profile & Potency Matrix

| Target / Assay | Model / Species | Potency / Effect | Mechanistic / Safety Relevance | Ref |
| :--- | :--- | :--- | :--- | :--- |
| **CaM-stim. cAMP PDE** (primary) | Biochemical | `IC50 = 3.3 µM` (3.8× TFP `12.7 µM`) | Primary mechanism; PKC spared (`>100 µM`) | `PMID:3033469` |
| **Colonic ACh ion secretion** | Rat mucosa (Ussing) | `IC50 ≈ 3–4 µM` (`R ≈ S`) | Antisecretory gut target (`dmPGE2`/STa `≥10 µM`) | `PMID:10784416`, `10771288` |
| **Gastric parietal aminopyrine** | Rat mucosal cells | `IC50 = 306–369 nM` | Histamine/carbachol acid block; IV inactive in vivo | `PMID:2464057` |
| **Voltage-gated K⁺ (`Kv`) channels** | Rabbit coronary SMC | **`IC50 = 0.81 µM`** | **CaM-independent**, use-/state-dependent (`k_on=2.77 µM⁻¹s⁻¹`) | `PMID:25796172` |
| **Dopamine D2 (`[³H]spiperone`)** | Receptor binding | `IC50 = 4.8 µM` (TFP `0.018 µM`) | 267× weaker than TFP; CNS risk if BBB-exposed | `PMID:3033469` |
| **Ca²⁺ / Na⁺ / K⁺ / nAChR currents** | Rat PC12 / HIT / RINm5F | `0.3–10 µM` | Direct L-type Ca²⁺ block; **suppresses insulin secretion** | `PMID:1379190`, `1328847`, `2657441` |
| **Sarcolemmal Na⁺ / force** | Frog muscle fiber | Reversible AP/force loss | Excitable-membrane ion channel promiscuity | `PMID:8732249` |
| **PMCA (`Ca²⁺`-ATPase)** | Rat synaptosomes | `~30%` inhibition | Non-specific Ca²⁺ clearance disruption | `PMID:9826030` |
| **Basal autophagy / lysosomes** | Mammalian cells | Chloroquine-like block | **Lysosomal alkalinization + LC3-II buildup (anti-aging hazard!)** | `PMID:35285161` |
| **Cell viability / clastogenicity** | JAr trophoblast / B16 / L1210 | `10–20 µM` antiprolif., **`100 µM` lethal** | Potentiates doxorubicin chromosomal damage; drops ATP | `PMID:9194406`, `8911923`, `2222519` |
| **Skeletal muscle glucose uptake** | Mouse soleus / rat | `-30–40%` basal; blocks insulin/hypoxia | Metabolic/glycemic disruption risk | `PMID:7592735` |
| **Cardiac ischemia model** | Isolated rat heart | ↓ preischemic function & HR | Cardiodepression despite reperfusion protection | `PMID:1381016` |
| **Benzimidazolone NLRP3 analogs** | THP-1 (LPS/ATP) | `36–45%` pyroptosis @ `10 µM` | Low-µM precedent (`INF120/156/172`); MCC950 is nM (`PMID:25686105`) | `PMID:34209843` |

---

## 4. Human Oral PK, Delivery Limits & Free-Concentration Math

**Critical Data Gap:** No peer-reviewed abstract in EuropePMC, OpenAlex, Crossref, or OpenFDA discloses human oral `%F`, `Cmax`, `AUC`, `t1/2`, `fu`, `UGT/SULT` conjugates, or `CYP` phenotyping (paywalled monograph: *Drugs of the Future* 1996, `DOI:10.1358/dof.1996.021.07.362863`). Only analytical method **`PMID:1639914`** (1992, Zyma S.A.) confirms human plasma `Zy 17617B` quantification at the **`pmol/mL` (`nM`) level**.

| PK / Exposure Parameter | Observed / Derived Value | Evidence Tier / Source |
| :--- | :--- | :--- |
| **Human clinical dose** | `5–20 mg QID` (`80 mg/d` maleate = `63 mg/d` FB) × 48 h; loading `40 mg` (`PMID:8574720`) | Verified RCTs (`PMID:8440431`, `8562742`, `8574720`) |
| **Oral bioavailability (`%F`)** | **Unpublished in humans**; rat oral `AUC` < IV/SC `AUC`; IV/SC *ineffective* in diarrhea | Local gut action (`PMID:10669047`) |
| **First-pass metabolism** | **Extensive, sex-dependent**: rat female `Cmax` ~3× male; IV `CL` equal | First-pass CYP signature (`PMID:10706407`) |
| **Rat oral PK (`30 mg/kg` p.o., N=4)** | Rac: `Cmax = 378 ng/mL` (`882 nM` FB), `AUC0-12 = 1650 ng·h/mL` · **`S(+)`**: `565 ng/mL` (`1,318 nM`), `2230 ng·h/mL` · `R(-)`: `271 ng/mL` (`632 nM`), `613 ng·h/mL` | Verified preclinical (`PMID:10784416`) |
| **Human `Cmax,total` (at `20 mg`)** | Linear rat-to-human scale (`0.225 mg/kg` FB, 133× lower): `6.6–9.9 nM` (`19.8 nM` at `40 mg` load); generous 5–10× allowance: **`~10–60 nM`** (ceiling `100 nM`) | Estimate; consistent w/ `pmol/mL` (`PMID:1639914`) |
| **Human `fu` (PPB)** | **Not published**; estimated **`0.01–0.05`** (PPB `95–99%`) for lipophilic amine (`aLogP = 4.20`, `4` Ar-rings) | Physicochemical estimate (unverified) |
| **Estimated human `Cmax,u`** | **`0.1–3.0 nM`** (`0.07–0.33 nM` linear; upper bound `5 nM` at `Ctot=100 nM, fu=0.05`) | Derived sensitivity range |
| **`Cmax,u` vs. Docking `Kd` (`42 nM`)** | `Cmax,u / Kd = 0.002–0.072` (**14–418× shortfall**; 84–634× on strict linear scale) | Calculated (`ΔG=-10.066 kcal/mol`, 298 K) |
| **`Cmax,u` vs. Analog `IC50` (`10 µM`)** | `Cmax,u / IC50 = 0.00001–0.0003` (**3,333–100,000× shortfall**) | Calibrated vs `PMID:34209843` |
| **`Cmax,u` vs. `Kv` `IC50` (`810 nM`)** | `0.0001–0.004` at `20 mg`; **collides directly if escalated to chase NLRP3 `µM` range** | `PMID:25796172` |
| **BBB / CNS penetration** | Favorable physchem (`MW 428.5`, `TPSA 55.2 Å²`, `aLogP 4.20`, `HBD 1`) — CNS risk if systemically boosted | Calculated from `CHEMBL1474352` |

**Delivery check:** Poor oral systemic exposure reflects **extensive first-pass extraction** (not solely poor dissolution), and the drug was purposefully kept gut-local. Sublingual, liposomal, or CYP-inhibited regimens to bypass first-pass would be **unsafe**, directly unmasking `Kv`/`hERG`/`Ca²⁺`/CNS/lysosomal toxicity — mirroring ketoconazole-driven **domperidone QT prolongation** (`PMID:21883386`).

---

## 5. Clinical Safety & Regulatory Verdict

| Safety Domain | Finding / Status | Risk |
| :--- | :--- | :--- |
| **Clinical exposure / tolerability** | Max **48 h** RCTs (`n=176`, `179`, `436`); described as "well tolerated" acutely, no chronic data; `20 mg` without loading dose underperformed loperamide (`PMID:8562742`, `8574720`) | **HIGH** (no chronic data) |
| **hERG / QT / TdP liability** | **No published zaldaride hERG assay**; shares `1-(piperidin-4-yl)-benzimidazol-2-one` + lipophilic amine alert with **pimozide** (`hERG IC50 = 18 nM`, `PMID:10762666`; `1.74 µM` oocytes, `PMID:11296551`), **droperidol** (`IKr`/TdP, `PMID:10636190`), and **domperidone** (LQTS/TdP warnings, `PMID:20394569`, `21883386`) + proven `Kv IC50 = 0.81 µM` (`PMID:25796172`) | **CRITICAL** |
| **Cardiovascular / ion channels** | Direct `Ca²⁺`/`Na⁺`/`K⁺` block, muscle AP loss, preischemic cardiodepression (`PMID:1379190`, `1328847`, `8732249`, `1381016`) | **HIGH** |
| **Autophagy / aging biology** | Inhibits basal autophagic flux via lysosomal alkalinization identically to chloroquine (`PMID:35285161`) | **CRITICAL (anti-longevity)** |
| **Cytotoxicity / genotox / repro** | Trophoblast `100 µM` lethal, `10–20 µM` antiproliferative (`PMID:9194406`); potentiates DOX clastogenicity (`PMID:2222519`); no GLP carcinogenicity/DILI/Ames/black-box data (never filed) | **HIGH / UNASSESSED** |
| **Metabolic / endocrine / DDI** | Impairs muscle glucose uptake (`PMID:7592735`) & insulin secretion (`PMID:2657441`); strong CYP/first-pass DDI risk (`PMID:10706407`, `10784416`) | **MODERATE–HIGH** |
| **Lab / OTC / generic access** | **Discontinued** (last RCT 1995; last sponsor paper 2000). **NOT approved, NOT OTC, NOT a cheap generic.** Research chemical only (CAS `109826-26-8`, `109826-27-9`, `274264-08-3`) | **NO CLINICAL ACCESS** |

**Final Classification:** **`REJECTED_CLINICAL_SAFETY`**. Zaldaride is unfit for chronic daily or intermittent systemic NLRP3 repurposing. Its direct `Kv` channel blockade (`0.81 µM`), unassessed hERG risk on a classic proarrhythmic `1-(piperidin-4-yl)benzimidazol-2-one` core, broad ion-channel/metabolic disruption, chloroquine-like **basal autophagy inhibition**, and 14–100,000× `Cmax,u` shortfall decisively disqualify clinical repurposing. If pursued solely as an *in vitro* medicinal-chemistry probe to test whether the `pyrrolo[1,2-a][4,1]benzoxazepine` moiety confers NLRP3 NACHT potency, it requires recombinant NLRP3 ATPase/SPR confirmation (testing `(S)-(+)` vs `(R)-(-)`), CaM-independent selectivity, hERG/Nav1.5/Cav1.2 patch-clamp, and lysosomal-pH/autophagic-flux assays before any further work.