<!-- task_key=pk_cmax_audit:nlrp3_BROAD_03747 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-pro) -->

# OpenAgingLab `pk_cmax_audit`: Ridinilazole (`BROAD_03747`) vs. NLRP3

- **Candidate / Target:** `nlrp3_BROAD_03747` (ridinilazole, SMT19969) vs. Human NLRP3 (`UniProt: Q96P20`, 1,036 aa)
- **Prior / Structure:** Ph 3 | Consensus `-9.574 kcal/mol` | MD `STABLE_BINDER` | `CHEMBL3753858` | `C24H16N6` | MW `388.43 g/mol` | InChIKey `UHQFBTAJFNVZIV-UHFFFAOYSA-N`
- **SMILES:** Symmetrical bis-benzimidazole (`2,2'-di(pyridin-4-yl)-1H,1'H-5,5'-bibenzimidazole`); matches `CHEMBL3753858` canonical tautomer.
- **Regulatory:** **Investigational / Not Approved.** OpenFDA `404`; DailyMed `0` SPLs (Dec 2026); ChEMBL `first_approval: null`; no EMA approval. FDA Fast Track July 2015 (`PMID:26949507`); stalled post-Ph 3 (`PMID:38305378`; `PMID:41919310`).
- **Verdict:** **`PK_LOW_EXPOSURE`** *(plus AT-DNA minor-groove off-target barrier)*

## 1. Executive PK Conclusion

Ridinilazole is a **gut-restricted, minimally absorbed oral antibacterial** engineered to stay within the colon for *Clostridioides difficile* infection (CDI). At the clinical regimen (**200 mg PO BID x 10 d**), systemic plasma levels hover near the LC-MS/MS **LLOQ (`0.1 ng/mL` = `0.257 nM`)**: mean **`Cmax,total = 0.141 ng/mL` (`0.363 nM`)** in fed healthy men (`PMID:25880933`) and median **`0.14 ng/mL` (`0.360 nM`)** in CDI patients with inflamed mucosa (`PMID:28461207`).

Even at `fu = 1.00` (zero protein binding ceiling), `Cmax,u` (`0.363 nM`) sits **275x below `100 nM`**, **2,755x below `1 uM`**, and **27,548x below `10 uM`**. For a planar lipophilic hexa-aromatic (`AlogP = 5.23`), realistic `fu = 0.01-0.05` yields **`Cmax,u = 0.0036-0.018 nM`** (**5,510x-27,548x below `100 nM`**). Because systemic NLRP3 engagement is unreachable—and forcing exposure crosses its experimentally proven **AT-DNA minor-groove `Kd` (`21.3-87 nM`, `PDB: 7Z9P`)**—oral ridinilazole fails systemic repurposing.

## 2. Physicochemical & Clinical PK Parameter Table

| Parameter | Value / Evidence | Condition / Matrix | Source |
| :--- | :--- | :--- | :--- |
| **MW (freebase)** | `388.43 g/mol` (`1 ng/mL = 2.5745 nM`) | Reference | `CHEMBL3753858` |
| **Physchem** | `AlogP 5.23`, `TPSA 83.14 A^2`, `HBD 2`, `HBA 4`, `6` arom. rings, `3` rot. bonds, `Ro5 = 1`, `QED 0.43` | Freebase *(Note 1)* | `CHEMBL3753858` |
| **Clinical Oral Dose** | `200 mg BID x 10 d` (Ph 1 SAD `2-2,000 mg`; MAD `200`/`500 mg BID`) | PO (tablet/caps/susp) | `PMID:25880933`; `NCT03595553` |
| **Bioavailability (`%F`)** | **NR (no IV arm)**; negligible. Rat `14C` `50 mg/kg PO`: `>99%` fecal, zero systemic radioactivity. Implied human ceiling **`F < 0.03%`** *(Note 2)* | Preclinical & back-calc. | `PMC6252838`; `PMID:25880933` |
| **Food Effect** | Positive near LLOQ, clinically negligible: `1,000 mg SD` fasted mostly BLQ (`<0.1 ng/mL`) vs. high-fat fed (895 kcal) 6/6 quant., mean `0.211 ng/mL` (`0.102-0.296`) | Ph 1 healthy males (`n=6`) | `PMID:25880933` |
| **`Cmax,total` Fasted** | Mostly BLQ (`<0.1 ng/mL`; `<0.257 nM`) up to `2,000 mg SD` (isolated `0.103-0.133 ng/mL`) | Ph 1 SAD | `PMID:25880933` |
| **`Cmax,total` Fed `200 mg BID`** | D1: `0.120 ng/mL` (1/6 quant.); **D10 mean `0.141 ng/mL` (`0.363 nM`, `0.108-0.243`, 5/6 quant.)** | Ph 1 MAD (`n=6`) | `PMID:25880933` Table 3 |
| **`Cmax,total` Fed `500 mg BID`** | D1: `0.148` (`0.110-0.305`, 4/6 quant.); D10: `0.177 ng/mL` (`0.456 nM`, `0.105-0.279`, 6/6 quant.) | Ph 1 MAD (`n=6`) *(Note 3)* | `PMID:25880933` Table 3 |
| **CDI Plasma `200 mg BID`** | 3-5 h post-dose: D1 med `0.00` (`0-0.59`), D5 med `0.09` (`0-1.31`), **D10 med `0.14 ng/mL` (`0-1.06`)**; max `1.31 ng/mL = 3.373 nM` | Ph 2 inflamed GI (`NCT02092935`) | `PMID:28461207` |
| **`AUC0-tlast` (Fed)** | `200 mg BID` D10: **`0.670 ng*h/mL` (`1.725 nM*h`, `0.524-1.30`)**; `500 mg BID` D10: `1.15`; `1,000 mg SD`: `1.33 ng*h/mL` (`0.706-3.46`) | Ph 1 worst-case BLQ | `PMID:25880933` Table 3 |
| **`Tmax` / `t1/2` / `Vss` / `CL`** | `Tmax ~4 h` (fed); **`t1/2`, `Vss`, `CL`: NR** (insufficient quantifiable points) | Human plasma | `PMID:25880933` |
| **Protein Binding (`fu`)** | **NR / Undisclosed** in labels or literature; sensitivity matrix in Sec. 3 | Human plasma | Gap (`AlogP 5.23`) |
| **Metabolism (CYP/UGT)** | **Negligible.** Feces: `97.72-100.00%` unchanged parent (D5/D10); each metabolite `<0.3%`. CYP/UGT panel NR | Human feces LC-MS (`n=3`) | `PMID:25880933` Table 6 |
| **Fecal Concentration** | Ph 1 `200 mg BID`: D5 `1,466` (`±547`), **D10 `1,364` (`±446`) `ug/g` (`~3.51 mM`)**. Ph 2: D10 `1,373` (`±1,390`) `ug/g` (`>5,000x` `MIC90 0.125-0.25 ug/mL`) | Stool lumen | `PMID:25880933`; `PMID:28461207` |
| **BBB / CNS Penetration** | **NR; expected negligible.** Zero systemic radioactivity in rat QWBA; bacterial efflux-sensitive (`Delta-Eff6` *E. coli*); `TPSA 83.14 A^2`; pM plasma gradient | Preclinical / computed | `PMC6252838`; `PMID:37093023` |
| **Preclinical Plasma PK** | Hamster `25 mg/kg PO`: mostly `<1.0 ng/mL` (isolated `1.3-7.1 ng/mL`, `PMID:25652749`); `<25 ng/mL` (`PMID:25022586`). 28-d GLP rat/dog `1,000 mg/kg/d`: no tox | Hamster, rat, dog | `PMC6252838` |

*Notes:* **(1)** `PMID:26949507` claimed ridinilazole fails 4/5 Lipinski rules, whereas `CHEMBL3753858` computes 1 violation (`AlogP 5.23`); poor solubility/stacking likely drives retention. **(2)** Illustrative check `F = (AUC * CL) / Dose` at `200 mg` (`AUC0-tlast 0.670 ug*h/L`) across `CL = 1-90 L/h` gives `F = 0.00034%-0.030%` (not measured). **(3)** Table 3 reports `0.305 ng/mL` on Day 1 `500 mg BID` (Day 10 max `0.279`); abstract loosely assigns `0.305` to Day 10. *(PubChem CID query returned HTTP 429.)*

## 3. Unbound `Cmax,u` Math & NLRP3 Engagement Ratios

`Cmax,total (nM) = Cmax,total (ng/mL) * (1000 / 388.43) = Cmax,total (ng/mL) * 2.5745`; `Cmax,u = Cmax,total * fu`.

| Regimen / Scenario | `Cmax,total` (`ng/mL` / `nM`) | `fu` | `Cmax,u` (`nM`) | `/ 100 nM` | `/ 1 uM` | `/ 10 uM` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Ph 1 Fasted `<=2,000 mg` (LLOQ) | `0.100` / `0.257` | `0.01` | `0.0026` | `0.000026x` | `2.6e-6x` | `2.6e-7x` |
| **Ph 1 Fed `200 mg BID` D10 mean** | **`0.141` / `0.363`** | `0.01` | `0.0036` | `0.000036x` | `3.6e-6x` | `3.6e-7x` |
| **Ph 1 Fed `200 mg BID` D10 mean** | **`0.141` / `0.363`** | `0.05` | `0.0181` | `0.000181x` | `1.8e-5x` | `1.8e-6x` |
| **Ph 1 Fed `200 mg BID` D10 mean** | **`0.141` / `0.363`** | `0.10` | `0.0363` | `0.000363x` | `3.6e-5x` | `3.6e-6x` |
| **Ph 1 Fed `200 mg BID` D10 mean** | **`0.141` / `0.363`** | `1.00`* | **`0.3630`** | **`0.00363x`** | `3.6e-4x` | `3.6e-5x` |
| Ph 1 Fed max (`500 mg BID` D1) | `0.305` / `0.785` | `0.01` / `1.00`* | `0.0079` / `0.7852` | `7.9e-5x` / `0.0079x` | `7.9e-6x` / `7.9e-4x` | `7.9e-7x` / `7.9e-5x` |
| Ph 2 CDI D10 median (`200 mg BID`) | `0.140` / `0.360` | `0.01` / `1.00`* | `0.0036` / `0.3604` | `3.6e-5x` / `0.0036x` | `3.6e-6x` / `3.6e-4x` | `3.6e-7x` / `3.6e-5x` |
| **Ph 2 CDI D5 max outlier** | **`1.310` / `3.373`** | `0.01` | `0.0337` | `0.000337x` | `3.4e-5x` | `3.4e-6x` |
| **Ph 2 CDI D5 max outlier** | **`1.310` / `3.373`** | `0.05` | `0.1686` | `0.00169x` | `1.7e-4x` | `1.7e-5x` |
| **Ph 2 CDI D5 max outlier** | **`1.310` / `3.373`** | `1.00`* | **`3.3726`** | **`0.0337x`** | `0.00337x` | `3.4e-4x` |

*\*Mathematical ceiling assuming zero protein binding.* Even in the worst inflamed-GI outlier (`1.31 ng/mL`) with `fu = 1.00`, `Cmax,u` reaches only **3.4%** of `100 nM` (`0.034%` of `10 uM`). Normative systemic exposure is **275x-27,548x too low** for a `100 nM` target (`fu = 1.0` to `0.01`).

## 4. ClinicalTrials.gov & NLRP3/Aging Novelty

**0** registered trials evaluate aging, longevity, inflammaging, IBD/colitis, or NLRP3 (CT.gov v2 API, Dec 2026). All `4` canonical studies (`NCT03595566` aliases merged `SMT19969/C004` = `NCT03595553`, BARDA `HHS0100201700014C`) investigate **CDI**:

| NCT ID | Ph / Status | `n` | Key Findings |
| :--- | :---: | :---: | :--- |
| `NCT02092935` | Ph 2 / Comp. | 100 | `200 mg BID` vs VAN `125 mg QID`: SCR `66.7%` vs `42.4%` (`p=0.0004`); D10 med plasma `0.14 ng/mL` (`PMID:28461207`) |
| `NCT02784002` | Ph 2 / Comp. | 27 | `200 mg BID` vs fidaxomicin `200 mg BID`; open-label safety, no CT.gov results posted |
| `NCT03595553`/`NCT03595566` | Ph 3 / Comp. | 759 | Median age `62 y` (`43.4% >=65 y`, `21.6% >=75 y`). Missed SCR superiority (`73%` vs `70.7%`, `+2.2%`, 95% CI `-4.2, 8.6%`); rCDI `-53%` (`8.1%` vs `17.3%`, `p=0.0002`); TEAEs `47.1%` vs `47.2%`; serious TEAEs `13.4%` vs `12.5%`; CT.gov deaths `26/374` vs `24/377` (`PMID:38305378`) |
| `NCT04802837` | Ph 3 / Term. | 2 | Adolescent PK/safety (`12-17 y`), terminated for corporate partnering; 0 AEs (`n=1` RDZ) |

**Target Novelty:** **0** NLRP3 bioassays exist in ChEMBL (`CHEMBL3753858` has 10 assays from `CHEMBL3751811`: *C. difficile* `MIC90 0.06-0.125 ug/mL`, gyrase/topo IV `IC50 >50 uM`), and **0** EuropePMC papers demonstrate direct NLRP3/inflammasome inhibition.

## 5. Safety & DNA Minor-Groove Off-Target Barrier

Across `466` dosed adults in Ph 1 (`n=42` active), Ph 2 (`n=50`), and Ph 3 (`n=374`, 10-d courses), ridinilazole showed mild GI-predominant AEs (Ph 2: nausea `20%`, abdominal pain `12%`; Ph 3 CT.gov: diarrhea `21/374`, nausea `11/374`), clean Ph 1 ECGs, and benign 28-d GLP rat/dog tox at `1,000 mg/kg/d`—**all dependent on non-absorption**. Crucially, overturning `PMID:26949507`, Mason et al. (`PMID:37093023`, **`PDB: 7Z9P`**) proved ridinilazole is a **Hoechst-like AT-selective DNA minor-groove binder** (`AATTT`/`ATTTT`; `Kd = 21.3 nM` on `CGCAAATTTGCG`, `21.6 nM` on `CGCGAATTGCGC`, `87 nM` on *C. difficile* `metK`), triggering >100x fluorescence enhancement and broad transcriptional dysregulation (plus dsDNA-virus activity: vaccinia `IC50 = 21 nM`, mpox, HCMV; `PMID:41417496`, `PMID:42970349`). Clinical `Cmax,total` (`0.363-3.37 nM`) stays `6-59x` below DNA `Kd` at `fu=1.0`, whereas **engineering `Cmax,u >= 100 nM` for NLRP3 would exceed DNA `Kd` by `4.7x`**, risking genotoxicity and chromatin disruption.

## 6. Verdict & Recommendations

**Verdict: `PK_LOW_EXPOSURE`** — **Oral systemic NLRP3: NO-GO** (`275x-27,548x` below `100 nM`, `2,755x->2.75e6x` below `1-10 uM`, no BBB access, no >10 d human data). **Systemic analoging/solubilization: discouraged** (`21.3 nM` AT-DNA `Kd`, `PDB: 7Z9P`). Only niche option: validated colonic-lumen NLRP3 assay (`~3.5 mM` local exposure), though `PMID:38305378` links clinical benefit to microbiota/bile-acid preservation.

## 7. Verified Citations

- `PMID:25880933` (`PMC4349307`, `DOI:10.1186/s12879-015-0759-5`): Vickers R et al., *BMC Infect Dis* 2015;15:91 (`ISRCTN10858225`).
- `PMID:28461207` (`PMC5483507`, `DOI:10.1016/s1473-3099(17)30235-9`): Vickers RJ et al., *Lancet Infect Dis* 2017;17:735-744 (`NCT02092935`).
- `PMID:38305378` (`PMC11175683`, `DOI:10.1093/cid/ciad792`): Okhuysen PC et al., *Clin Infect Dis* 2024;78:1462-1472 (`NCT03595553`/`NCT03595566`).
- `PMID:37093023` (`PMC10246881`, `DOI:10.1128/aac.01563-22`): Mason CS et al., *Antimicrob Agents Chemother* 2023;67:e0156322 (`PDB: 7Z9P`).
- `PMID:26949507` (`PMC4756575`, `DOI:10.1039/c5md00238a`): Mann J et al., *Medchemcomm* 2015;6:1420-1426 (`CHEMBL3751811`).
- `PMC6252838`: Duperchy E et al., *Open Forum Infect Dis* 2018;5(Suppl 1):S417 (rat QWBA, GLP tox, pooled PK).
- `PMID:25652749` (`PMC4498292`, `DOI:10.1093/jac/dkv005`): Sattar A et al., *J Antimicrob Chemother* 2015;70:1757-1762.
- `PMID:25022586` (`PMC4187990`, `DOI:10.1128/aac.02903-14`): Weiss W et al., *Antimicrob Agents Chemother* 2014;58:5714-5718.
- `PMID:41417496` (`PMC12716813`, `DOI:10.1099/jgv.0.002205`): Pinto H et al., *J Gen Virol* 2025;106.
- `PMID:42970349` (`PMC13727146`, `DOI:10.1099/jgv.0.002363`): El-Jesr M et al., *J Gen Virol* 2026;107.
- `PMID:41919310` (`PMC13034705`, `DOI:10.1080/20523211.2026.2643309`): Schmidt L et al., *J Pharm Policy Pract* 2026;19:2643309.