<!-- task_key=deep_red_team:15pgdh_CHEMBL14698:r2 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Deep Red-Team Dossier (Round 2): `CHEMBL14698` vs. 15-PGDH (`HPGD`, `CHEMBL1293255`)

**Verdict: `DOWNGRADE_RISK`** | **Target:** 15-Hydroxyprostaglandin dehydrogenase `[NAD(+)]` (`UniProt: P15428`, PDB `2GDZ`, 1.65 Å)  
**Candidate:** `CHEMBL14698` — 3-(benzylthio)-4-hydroxy-6-(2-methylphenyl)-2*H*-pyran-2-one (`C19H16O3S`, MW `324.40 Da`, `ALogP 4.61`, `PSA 50.44 Å²`, HBD `1`, HBA `4`, RTB `4`, `3` aromatic rings, `Ro5 = 0`, `QED = 0.71`)  
**Identifiers:** SMILES `Cc1ccccc1-c1cc(O)c(SCc2ccccc2)c(=O)o1` | InChIKey `VENKRQMGDZPEIV-UHFFFAOYSA-N` | PubChem `CID 54681279` | SureChEMBL `6958994` | BindingDB `50287042`  
**In Silico Profile (Unvalidated):** Consensus docking `-10.171 kcal/mol`, MD `STABLE_BINDER` (RMSD `1.27 Å`, interaction `-34.54 kcal/mol`), `max_tanimoto = 0.1944` vs known 15-PGDH ligands.  
**Executive Delta vs Round 1:** Round 1 (`PROMISING_NOVEL`) dismissed `CHEMBL14698` as having only a *"weak 14.16 µM HIV-1 PR off-target"* and being PAINS-free. Deep verification overturns that complacency on five counts: (1) a **56.6× HIV-1 protease potency cliff** exists inside `>= 0.70` Tanimoto (`CHEMBL14437`, `IC50 = 250 nM`; `CHEMBL14751`, `260 nM`), with the substructure reaching **`14.0 nM`**; (2) **zero experimental 15-PGDH data** exists (the sole substructure hit `CHEMBL1492922` is a promiscuous Michael-acceptor HTS artifact); (3) **no composition-of-matter (CoM) novelty**, plus a `SureChEMBL 6958994` patent-extraction hit and an active 15-PGDH method-of-use (MoU) patent thicket; (4) **acidic 4-hydroxy-2-pyrone + 3-benzylthioether** class liabilities (Tipranavir boxed warnings for hepatotoxicity & ICH/platelet inhibition, high PPB, S-oxidation soft spot, NADH optical interference); and (5) **on-target colorectal tumor-suppressor risk** under chronic dosing.

---

## 1. Patent / Freedom-to-Operate (FTO) & Prior-Art Audit

`CHEMBL14698` is **known 1996 prior art**, originally synthesized as an HIV-1 protease inhibitor (Vara Prasad et al., *Bioorg Med Chem Lett* 1996; 6:1133–1138, DOI `10.1016/0960-894X(96)00185-0`, ChEMBL doc `CHEMBL1149949`). *(Data-hygiene correction: a web BioLiP index erroneously linked `CHEMBL14698` to PDB `1ODW`; direct RCSB PDB retrieval confirms `1ODW` is an aminodiol HIV-1 protease complex, 2.1 Å, 1996, not `CHEMBL14698`.)*

* **1990s Scaffold Patents (Expired — No CoM Block):** Warner-Lambert / Parke-Davis patents covering 4-hydroxy-2-pyrone and 5,6-dihydropyrone HIV protease inhibitors — `US6005103` (priority 19 Nov 1993, filed 12 Oct 1994, granted 21 Dec 1999), `WO1995030670` (filed 4 May 1995), and `US5504104` — have passed their 20-year statutory term (~2013–2015).
* **Unresolved `SureChEMBL` Hit:** EBI UniChem cross-references `VENKRQMGDZPEIV-UHFFFAOYSA-N` to **`SureChEMBL 6958994`**, proving the exact molecule has been mined from patent text. Legacy SureChEMBL REST endpoints returned HTTP 404, so exact patent document enumeration could not be verified automatically — **manual patent-counsel audit of `SCHEMBL6958994` is mandatory** before chemistry spend. No confirmed active CoM patent warrants `PATENT_BLOCK` today.
* **Active 15-PGDH Patent Thicket (MoU / Crowded Landscape):**
  * **Case Western / UT Southwestern:** `WO2013158649A1` / `US9790233B2` (`CHEMBL5726509`, priority 16 Apr 2012, term ~2033) covers `SW033291`-type bicyclic inhibitors and methods of modulating 15-PGDH for tissue repair.
  * **Epirium Bio (`MF-300`):** `WO2021151014` and `WO2024158931` (priority Jan 2023) cover next-generation reversible heterocyclic 15-PGDH inhibitors and neuromuscular/sarcopenia treatment methods (`NCT07613684`, Phase 1, completed, `n = 100`; `NCT07921420`, Phase 2 sarcopenia, not yet recruiting, est. `n = 225`).
  * **Stanford / Baylor / Standigm:** Broad indication/MoU filings (`WO2022126125`, `WO2023070008`, `WO2023076986`, `US20240100027A1`, `WO2022159454`, `WO2023183412`, `WO2023250467`; Standigm `KR2023118694`, `KR2023118695`, `KR102621694B1`) claim 15-PGDH inhibition for aging muscle, NMJ integrity, and joint/tissue regeneration.
* **Commercialability:** Zero CoM protection on `CHEMBL14698` itself; defensible IP requires a genuinely novel, patentable analog series avoiding both `SCHEMBL6958994` prior art and existing MoU claims.

---

## 2. ChEMBL Close-Analog Selectivity (`>= 0.70` Tanimoto) & Substructure SAR

All 19 ChEMBL analogs at `>= 0.55` Tanimoto (including 4 at `>= 0.70`) map **exclusively to HIV-1 protease (`CHEMBL243`)**, exposing an acute off-target potency cliff missed in Round 1:

| Compound | Tanimoto | Key Modification vs `CHEMBL14698` | Target | Potency (`IC50`) | `pChEMBL` | Fold vs Parent | Source |
| :--- | :---: | :--- | :--- | :---: | :---: | :---: | :--- |
| **`CHEMBL14698`** | `1.000` | `6-(o-tolyl)-3-(benzylthio)` | HIV-1 PR (`CHEMBL243`) | `14,160 nM` | `4.85` | `1.0×` | `CHEMBL1149949` |
| **`CHEMBL14437`** | **`0.723`** | `6-(4-OH-3,5-diMe-Ph)` | HIV-1 PR (`CHEMBL243`) | **`250 nM`** | **`6.60`** | **`56.6×`** | `CHEMBL1149949` |
| **`CHEMBL14751`** | **`0.702`** | `6-(3,5-diMe-Ph)` | HIV-1 PR (`CHEMBL243`) | **`260 nM`** | **`6.58`** | **`54.5×`** | `CHEMBL1149949` |
| `CHEMBL14931` | `0.702` | `6-(p-tolyl)` | HIV-1 PR (`CHEMBL243`) | `12,260 nM` | `4.91` | `1.2×` | `CHEMBL1149949` |
| `CHEMBL14859` | `0.620` | `6-(4-COOH-Ph)` | HIV-1 PR (`CHEMBL243`) | `360 nM` | `6.44` | `39.3×` | `CHEMBL1149949` |
| `CHEMBL14298` | `0.642` | `6-(4-OMe-2-Me-Ph)` | HIV-1 PR (`CHEMBL243`) | `740 nM` | `6.13` | `19.1×` | `CHEMBL1149949` |
| `CHEMBL14792` | `0.674` | `6-(m-tolyl)` | HIV-1 PR (`CHEMBL243`) | `860 nM` | `6.07` | `16.5×` | `CHEMBL1149949` |
| `CHEMBL275546` | `<0.55` | `6-(m-tolyl)-3-(2-iPr-PhS)` | HIV-1 PR (`CHEMBL243`) | **`14.0 nM`** | **`7.85`** | **`1,011×`** | `CHEMBL1129760` / `PMID:15923115` |

* **Substructure Search (`O=c1occc(O)c1S`, `n = 75` molecules, all `max_phase = null`):** `63/75` compounds (`68` records) hit HIV-1 protease down to `14.0 nM` (`CHEMBL275546`, confirmed both biochemically and in MT-4 cells, `CHEMBL1144371`, `PMID:15923115`). Note: **zero** human aspartyl proteases (e.g., BACE1, cathepsin D, renin) have been counter-screened for `CHEMBL14698` — a clear selectivity blind spot for an acidic `4-hydroxy-2-pyrone` aspartyl-protease pharmacophore.
* **False Lead Alert — `CHEMBL1492922` (Sole `CHEMBL1293255` Substructure Hit):** Although `CHEMBL1492922` (`COC(=O)/C(=C1/Oc2cc(C)oc(=O)c2S1)C(F)(F)F`) recorded `Potency = 7,943.3 nM` (`pChEMBL = 5.10`, Active) against 15-PGDH in `CHEMBL1201862`, it is a fused oxathiole bearing an exocyclic `CF3`-ester Michael acceptor with **3 ChEMBL structural alerts** (`Dundee` Michael acceptor `C=!@CC=[O,S]`, `MLSMR` Ester, `MLSMR` Beta-halo carbonyl) and promiscuous activity across **60 PubChem assays** (`RORγ 708 nM`, `HSF-1 1,499 nM`, `TDP1 2,060 nM`, `RecA 3,740 nM`, `HIF-1α 3,981 nM`, `TGF-β 5,623 nM`, `Tau 8,912 nM`, TB `H37Rv <100 nM` with Vero/THP-1 `CC50 = 7.26–10.22 µM`). It provides **zero valid SAR support** for `CHEMBL14698`.

---

## 3. Structural Alerts, Reactive Metabolites, Binding Mode & Assay Interference

* **Automated Filters:** ChEMBL `compound_structural_alert` reports **`0` alerts** for `CHEMBL14698` (consistent with PAINS-free status). However, key **medicinal-chemistry liabilities evade automated PAINS rules**:
  1. **Acidity / Protonation State:** `4-hydroxy-2-pyrones` are vinylogous carboxylic acids (`pKa ~4.7–4.9`, >99% anionic enolate at pH 7.4). Docking to 15-PGDH (`PDB: 2GDZ`, `PMID:21072165`) places `CHEMBL14698` in a plausible canonical pocket (`LEU139`, `ALA140`, `MET143`, `GLN148`, `GLY184`, `ILE190`, `ILE194`, `ILE210`, `NAD302`) bordering the SDR catalytic triad (`Ser138`, `Tyr151`, `Lys155`), yet **enolate vs neutral tautomer sensitivity** must be re-docked and protonation-corrected.
  2. **3-Benzylthioether Soft Spot:** Susceptible to CYP/FMO S-oxidation (sulfoxide/sulfone) and benzylic hydroxylation → hemithioacetal cleavage releasing benzylthiol / reactive electrophilic species (DILI/idiosyncratic risk). *Critically*, best-in-class 15-PGDH ligands `SW033291` (`CHEMBL4061483`, `Ki = 0.1 nM`, `IC50 = 2.2 nM`, `PMID:26068857`, `PMID:28398755`) and `(+)-SW209415` (`CHEMBL4070789`, `Ki = 0.06 nM`, `IC50 = 1.3 nM`, `PMID:29472361`) rely on a **chiral butylsulfoxide** H-bond acceptor, meaning oxidized metabolites of `CHEMBL14698` could either gain potency or lose selectivity unpredictably.
  3. **Bioisostere Check (Warfarin / 4-Hydroxycoumarin):** `4-hydroxy-2-pyrone` is a classical 4-hydroxycoumarin mimic; although no VKORC1 assay data exists for `CHEMBL14698`, coagulation/VKORC1 counter-screening is warranted.
  4. **Assay-Interference Risk (High):** Rigid conjugated `6-aryl-4-hydroxy-2-pyrones` absorb strongly in the UV (~`290–350 nm`), creating severe **inner-filter / fluorescence-quenching risk** in standard **NADH (`340/460 nm`)** 15-PGDH assays. Coupled with lipophilic planarity (`ALogP 4.61`, potential **colloidal aggregation**) and bidentate `4-OH/2-C=O` **metal chelation**, orthogonal detergent-tolerant (`0.01% Triton X-100`) and LC-MS/MS `15-keto-PGE2` readout verification is mandatory.
* **Potency Gap vs Benchmarks:** `MF-300` (`IC50 ~0.8–1.6 nM`), `SW033291` (`Ki 0.1 nM`), `(+)-SW209415` (`Ki 0.06 nM`), and 2025 bicyclic modulators (`CHEMBL6151495`, `CHEMBL6170291`, `IC50 = 0.05 nM`, `PMID:40104792`) define a **sub-nanomolar bar** (`CHEMBL1293255` holds `26,086` records, `25,016` with `pChEMBL`).

---

## 4. Clinical PK, Unbound `Cmax` Math & Safety / Liability Assessment

`CHEMBL14698` has **`0` clinical trials**, **`0` PK/ADME/tox assays**, and **`0` AMES/hERG/DILI measurements**. Class-level context is anchored by the closest FDA-approved `4-hydroxy-2-pyrone`-class clinical drug, **tipranavir (`APTIVUS`, `CHEMBL222559`)** — *caveat: tipranavir is a larger, saturated `5,6-dihydro-4-hydroxy-2-pyrone` sulfonamide (`MW 602.68 Da`, `ALogP 7.33`), so sulfonamide allergy and exact PK do not transfer 1:1, but acidic lipophilic pyrone toxicologies remain highly informative*:

* **Tipranavir FDA Label PK (`500/200 mg` TPV/r BID steady state):** `Cmax = 94.8 ± 22.8 µM` (F, `n = 14`) / `77.6 ± 16.6 µM` (M, `n = 106`); `Ctrough = 41.6 ± 24.3` (F) / `35.6 ± 16.7 µM` (M); `AUC0-12h = 851` (F) / `710 µM·h` (M); `t1/2 = 5.5–6.0 h`; **PPB `>99.9%` (`fu < 0.001`)** (HSA + `α1`-AGP); predominant CYP3A4 substrate; P-gp substrate/inducer (~70% trough drop Day 1→steady state). *(Early Parke-Davis analog PD 178390 showed improved oral PK/CYP3A4 over 6-phenyl pyrones, `PMID:10658583`.)*
* **Tipranavir Class Warnings (FDA DailyMed / ChEMBL `drug_warning`):**
  * **Hepatotoxicity (`EFO:0011052`, Boxed Warning):** Clinical hepatitis and hepatic decompensation including fatalities.
  * **Intracranial Hemorrhage & Platelets (`EFO:0011057`, Boxed Warning; Sec 5.3/5.5):** Fatal/non-fatal ICH; rat dose-dependent bleeding/death worsened by vitamin E. Human Factors II/VII/PT/aPTT were unchanged, but **tipranavir inhibits ADP/collagen-induced platelet aggregation and `TxB2` formation *in vitro* and *in vivo*** (`PMID:18156609`, Graff et al., *J Antimicrob Chemother* 2008).
  * **AMES / Carcinogenicity:** Negative in 5-assay genotoxicity battery (Ames, CHO, human lymphocytes, mouse micronucleus); murine hepatocellular adenomas/carcinomas observed in 2-year studies (human relevance unknown).
  * **hERG / QT:** *In vitro* hERG inhibition noted (no action potential shift to `10 µM` guinea pig papillary; no QT change in beagle dogs to `160 mg/kg`), **but** clinical TQT (`n = 81`) showed `ΔΔQTcF = 3.2 ms` (95% UCI `5.6 ms`) at `500/200 mg` and **`8.3 ms` (95% UCI `10.9 ms`, >10 ms threshold)** at supratherapeutic `750/200 mg`.

### Free-Concentration Scenario Math (`Cmax,u` for Hypothetical Unmeasured 15-PGDH `IC50`)
Targeting `Cmax,u = 10 × IC50` (for ~90% reversible occupancy) and assuming acidic lipophilic PPB `95–99.9%` (`fu = 0.05–0.001`; compare tipranavir ceiling `Cmax,u ≈ 94.8 nM` at `Cmax = 94.8 µM`, `fu = 0.001`):

| Hypothetical 15-PGDH `IC50` | Required `Cmax,u` (`10×`) | Req. `Cmax,total` (`fu = 0.05`) | Req. `Cmax,total` (`fu = 0.01`) | Req. `Cmax,total` (`fu = 0.001`) | Margin vs `CHEMBL14698` HIV-1 PR (`14.16 µM`) | Margin vs `CHEMBL14437` (`250 nM`) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`10 nM`** | `100 nM` | `2.0 µM` | `10.0 µM` | `100.0 µM` | `141.6×` | **`2.50×`** |
| **`100 nM`** | `1,000 nM` | `20.0 µM` | `100.0 µM` | `1,000 µM` | `14.2×` | **`0.25×` (FAIL)** |
| **`1,000 nM`** | `10,000 nM` | `200.0 µM` | `1,000 µM` | `10,000 µM` | **`1.4×` (FAIL)** | **`0.03×` (FAIL)** |

**Interpretation:** Even at a highly optimistic `IC50 = 10 nM` (~10× weaker than `MF-300`), `CHEMBL14698` barely preserves a `2.5×` margin against the `CHEMBL14437` HIV-1 PR potency pharmacophore; at `>= 100 nM`, total plasma levels required under realistic PPB (`100–1,000 µM`) blow past tipranavir's hepatotoxic/ICH/QT-borderline exposure ceiling (`77.6–94.8 µM`).

* **Chronic vs. Pulse Feasibility (On-Target Oncology Liability):** `15-PGDH` (`HPGD`) is a **validated GI tumor suppressor** and COX-2/`PGE2` antagonist (`PMID:15574495`, Yan et al., *PNAS* 2004; `PMID:16880406`, Myung et al., *PNAS* 2006). Crucially, **`SW033291` enhanced colon cancer liver metastasis via EMT gene upregulation** (`PMID:36288851`, Kim et al., *Anticancer Res* 2022). Although `15-PGDH` blockade rejuvenates aged muscle (`PMID:33303683`, Palla et al., *Science* 2021) and accelerates tissue repair (`PMID:26068857`; `PMID:36322935`), **indefinite chronic systemic dosing in older adults is high-risk** unless restricted to short-term pulse regimens, localized delivery, or tight CRC screening/exclusion.

---

## 5. Integrated FTO & Liability Matrix

| Dimension | Rating | Key Verified Evidence | Required Go/No-Go Action |
| :--- | :---: | :--- | :--- |
| **FTO / Patent** | **AMBER** | 1990s patents expired (`US6005103`, `WO1995030670`); `CHEMBL14698` is 1996 prior art & `SureChEMBL 6958994`; active MoU thicket (`US9790233B2`, Epirium, Stanford/Baylor, Standigm) | Manual audit of `SCHEMBL6958994`; counsel FTO review; redesign for CoM novelty |
| **On-Target Validation** | **RED** | **Zero** experimental `15-PGDH` data; `CHEMBL1492922` is promiscuous Michael-acceptor artifact (60 assays) | Recombinant `h15-PGDH` `IC50`/`Ki` via **orthogonal LC-MS/MS `15-keto-PGE2`** + `0.01% Triton X-100` |
| **Off-Target Selectivity** | **RED** | `>= 0.70` Tanimoto cliff: `CHEMBL14437` `250 nM` (`56.6×`), `CHEMBL14751` `260 nM` (`54.5×`); substructure `14 nM` (`1,011×`) vs HIV-1 PR | Counter-screen HIV-1 PR, human aspartyl proteases (BACE1, CatD, renin), **VKORC1**, & COX-1/2 |
| **Assay Interference** | **AMBER** | `0` ChEMBL alerts, but α-pyrone UV (`~290–350 nm`) risks **NADH `340/460 nm` quenching**; planarity/aggregation; metal chelation | Run spectral check, dynamic light scattering, detergent shift, & orthogonal MS readout |
| **Metabolism / DILI** | **RED** | Benzylthioether S-oxidation & benzylic cleavage soft spot; Tipranavir Boxed Warning hepatotoxicity (`EFO:0011052`) | HLM/RLM stability, metabolite ID (±GSH trapping), CYP3A4/2C9 TDI, BSEP & HepG2 tox |
| **Heme / Bleeding** | **AMBER** | 4-hydroxycoumarin bioisostere; Tipranavir Boxed Warning ICH + platelet aggregation/`TxB2` suppression (`PMID:18156609`) | Human platelet aggregation (`ADP`/`collagen`), `TxB2`, PT/aPTT, & `VKORC1` assay |
| **AMES / hERG / QT** | **AMBER** | Unmeasured for `CHEMBL14698`; Tipranavir Ames-neg, hERG-pos, `ΔΔQTcF` UCI `10.9 ms` supratherapeutic | Mini-Ames (`±S9`, parent + sulfoxide), patch-clamp hERG, `PPB`/`fu`, & `logD7.4` |
| **Chronic Aging Safety** | **RED** | `15-PGDH` GI tumor suppressor (`PMID:15574495`, `16880406`); `SW033291` promotes colon cancer metastasis (`PMID:36288851`) | Design for **pulse/intermittent dosing** or tissue restriction; monitor CRC/polyp risk |

**Bottom Line:** Downgrade `CHEMBL14698` from `PROMISING_NOVEL` to **`DOWNGRADE_RISK`**. Gate progression strictly on orthogonal LC-MS/MS `h15-PGDH` potency (`IC50 <= 100 nM`, ideally `<10 nM` to compete with `MF-300`/`SW033291`), manual `SCHEMBL6958994` FTO clearance, replacement of the metabolically labile 3-benzylthioether with a non-reactive sulfoxide/bioisostere, and full platelet/DILI/hERG/aspartyl-protease counter-screening before any *in vivo* aging study.