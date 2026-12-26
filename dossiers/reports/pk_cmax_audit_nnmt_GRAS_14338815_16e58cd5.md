<!-- task_key=pk_cmax_audit:nnmt_GRAS_14338815 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Tier 10 Clinical Pharmacokinetics Audit: `nnmt_GRAS_14338815`

**Candidate:** `4-AMINO-5,6-DIMETHYLTHIENO[2,3-D]PYRIMIDIN-2(1H)-ONE` (ADTP; Senomyx `S1471`)  
**Target:** Nicotinamide N-methyltransferase (`NNMT`)  
**Identifiers:** PubChem `CID 14338815` | CAS `121746-18-7` (free base), `1033366-59-4` (HCl salt) | `FEMA 4669` | `JECFA 2117` | EU FLAVIS `16.116` / `16.120` | `DTXSID401019838`  
**Physicochemical Properties:** MW `195.24 g/mol` | `XLogP 0.2` | `RotatableBondCount 0` | SMILES `Cc1sc2nc(=O)[nH]c(N)c2c1C`  
**Docking / MD:** Consensus score `-8.641 kcal/mol` (`STABLE_BINDER`)  
**Verdict:** `PK_LOW_EXPOSURE`

---

## 1. Human Dosing Regimen & Oral Bioavailability (`%F`)

* **Regulatory & Use Status:** `4-Amino-5,6-dimethylthieno[2,3-d]pyrimidin-2(1H)-one` is **not an FDA- or EMA-approved drug** and is **not marketed as a systemically dosed OTC dietary supplement**. It is regulated strictly as a synthetic food flavoring / sweetness-modifying adjuvant (**FEMA GRAS List 25, No. 4669**; **JECFA No. 2117**, evaluated at the 76th JECFA meeting in WHO Food Additives Series No. 67 / TRS 974; **EFSA FGE.301**, Commission Implementing Regulation (EU) No 872/2012).
* **Dietary Exposure vs. Therapeutic Dose:** No human clinical dosing regimen exists. In international food safety evaluations, JECFA used the Single Portion Exposure Technique (**SPET**) with an estimated high-portion dietary intake of **~4,500 µg/day (4.5 mg/day)** and concluded *"no safety concern at current estimated levels of intake when used as a flavouring agent"* (no numerical ADI assigned).
* **Preclinical Toxicology Margin:** A 90-day oral rat toxicity study cited in JECFA evaluations established a **NOAEL of 60 mg/kg bw/day** (~4.2 g/day human body-weight equivalent before allometric scaling). However, human maximum tolerated dose (MTD) and chronic pharmacological safety at therapeutic doses remain untested.
* **Oral Bioavailability (`%F`):** **Unknown / Not publicly reported.** No human ADME or absolute oral bioavailability (`%F`) data exist in FDA/EMA labels, PubMed, or EuropePMC; any toxicokinetic data submitted to FEMA/JECFA dossiers are not publicly tabulated with human `%F` metrics.

---

## 2. Human Peak Plasma `Cmax`, Protein Binding (`fu`), & BBB Penetration

| PK Parameter | Verified Human Value | Evidence Source / Status |
| :--- | :--- | :--- |
| **Typical Human Dose** | No clinical dose (~4.5 mg/day SPET dietary flavoring ceiling) | JECFA No. 2117 / FEMA 4669 |
| **Oral Bioavailability (`%F`)** | **Not reported (Unknown)** | No FDA/EMA label; 0 human PK papers in PubMed/EuropePMC |
| **Plasma Protein Binding (`fu`)** | **Not reported (Unknown)** | Absent from public databases |
| **Total Peak Plasma `Cmax`** | **Not reported (Unknown)** | Absent from public databases |
| **Unbound Peak Plasma `Cmax,u`** | **Not reported (Unknown)** | Absent from public databases |
| **Half-life (`t1/2`)** | **Not reported (Unknown)** | Absent from public databases |
| **BBB Penetration (`Kp,uu`)** | **Not measured (Unknown)** | Polar small molecule (`XLogP 0.2`, MW `195.24`); uncharacterized CNS PK |

* **Literature Verification:** Pre-fetched PubMed `pubmed_novelty` returned `0` hits and `pubmed_pk_safety` returned only `PMID: 37100472` (*Anal Chim Acta* 2023, SERS analytical food-residue detection). Supplemental EuropePMC searches returned 7 food/sweetener/analytical records (`PMID: 37100472`, `PMID: 40558445`, `PMID: 41857668`, `PMID: 32517354`, `PMID: 24219506`, and two 2009 sweetener patent records) with **zero human or mammalian PK/Cmax reports**.

---

## 3. Target Potency Comparison (`NNMT`) & ClinicalTrials.gov Check

* **Putative Target Potency:** The computational consensus binding score of `-8.641 kcal/mol` (`STABLE_BINDER`) corresponds thermodynamically to a nominal dissociation constant of $K_d \approx \exp(\Delta G / RT) \approx 460\text{ nM}$ (~`0.46 µM` at `298 K`; practically spanning `~0.1–1 µM` given docking uncertainty). No experimental biochemical `IC50` or `Ki` against human NNMT is published for ADTP.
* **Exposure Gap Analysis:** At the trace food-flavoring exposure (`~4.5 mg/day` = `23.0 µmol/day` at MW `195.24`), systemic delivery is uncharacterized and expected to yield uncertain, potentially sub-therapeutic unbound tissue levels depending on `%F`, first-pass metabolism, and `fu`. Because neither human `Cmax,u` nor `%F` has been measured, **systemic NNMT target engagement (`Cmax,u ≥ IC50`) cannot be substantiated**.
* **ClinicalTrials.gov Audit:** Direct queries against ClinicalTrials.gov API v2 (`4-amino-5,6-dimethylthieno`, `121746-18-7`, `1033366-59-4`, `FEMA 4669`) returned **0 registered clinical trials** (aging-related or otherwise).

---

## 4. Verdict & Development Path

**Verdict: `PK_LOW_EXPOSURE`**

Although `4-amino-5,6-dimethylthieno[2,3-d]pyrimidin-2(1H)-one` (`FEMA 4669`) carries a benign food-flavoring regulatory profile at trace intake (rat 90-day NOAEL `60 mg/kg/day`), its **complete lack of human PK data (`%F`, `fu`, `Cmax`, `t1/2`, BBB)** and **trace-level dietary exposure (`~4.5 mg/day` SPET)** preclude verifying therapeutically relevant unbound systemic exposure against putative sub-micromolar NNMT potency.

**Required Next Steps / Workarounds:**
1. Run experimental **NNMT enzymatic `IC50` assay** and **in vitro ADME** (Caco-2 permeability, hepatocyte intrinsic clearance, plasma protein binding `fu`) prior to any repurposing commitment.
2. Conduct a **rodent IV/PO pharmacokinetic study** (preferably with the higher-solubility HCl salt `CAS 1033366-59-4`) to establish oral `%F`, unbound `Cmax,u`, and adipose/liver/brain partitioning, as GRAS status as a trace flavor modifier does not exempt pharmacological dose escalation from full IND toxicology and Phase 1 SAD/MAD PK trials.