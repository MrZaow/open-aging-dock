<!-- task_key=pk_cmax_audit:maob_CHEMBL3642985 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-pro) -->

# Tier 10 Clinical PK & Cmax Audit: STX107 (`CHEMBL3642985`) vs. MAO-B (`P27338`)

**Verdict: `PK_LOW_EXPOSURE`** *(with unverified mGluR5/MAO-B selectivity, CNS class, and acetylene-metabolism safety risks)*

## 1. Executive Summary & Identity Verification

**STX107** (`STX-107`; PubChem CID `16662948`; CAS `935685-90-8`; UNII `O55CA1TU5D`; DrugBank `DB16943`; DSSTox `DTXSID90586565`; InChIKey `SYOSUEIMOYEGKU-UHFFFAOYSA-N`; BindingDB `BDBM109095`) is an **unapproved Phase 2 mGluR5 (`GRM5`, UniProt `P41594`) negative allosteric modulator (NAM)** invented by Merck Sharp & Dohme (`US8609852B2`, Ex. 1, priority `2004-10-07`, `Expired - Lifetime`, anticipated expiry `2025-10-06`) and clinically tested by Seaside Therapeutics for Fragile X syndrome (FXS). OpenAgingLab nominated STX107 against **human MAO-B (`CHEMBL2039`, UniProt `P27338`, 520 aa)** from docking (`-11.488 kcal/mol`) and MD (`STABLE_BINDER`).

**Key Finding:** No FDA/EMA label, DailyMed entry, or openFDA record exists (HTTP 404 on `label`, `event`, `drugsfda`). **Zero human PK values** (`%F`, `Cmax`, `AUC`, `t1/2`, `fu`, food effect, or `Kp,uu`) are published in PubMed, EuropePMC, or ClinicalTrials.gov (`hasResults: False` across all 3 trials). Based on clinical single oral doses (**10 and 30 mg PO**, `NCT01325740`) and transparent exposure scaling, STX107 is **unlikely to reach free concentrations covering 100 nM-10 uM MAO-B potency** without exceeding its primary mGluR5 `Ki` (`20 nM`) by **5-500x**.

*Structure Check:* Task SMILES `Cc1nc(C#Cc2ccc(-c3cc(F)cc(C#N)c3)nc2)cs1` matches PubChem `CC1=NC(=CS1)C#CC2=CN=C(C=C2)C3=CC(=CC(=C3)C#N)F` (`3-fluoro-5-{5-[(2-methyl-1,3-thiazol-4-yl)ethynyl]pyridin-2-yl}benzonitrile`; HCl salt in `US8609852B2` Ex. 1, ESI `M+H+ = 320.0`).

## 2. Regulatory, Physicochemical & PK Parameter Table

| Parameter | STX107 (`CHEMBL3642985`) | Source / Note |
| :--- | :--- | :--- |
| Formula / MW | `C18H10FN3S` / `319.36 g/mol` (PubChem `319.4`) | `1 ng/mL = 3.131 nM` |
| Lipophilicity / TPSA | `XLogP3 = 3.8`, `ALogP = 3.92`; `TPSA = 77.8 A2` (incl. S) / `49.57 A2` (excl. S) | PubChem / ChEMBL (`QED = 0.64`) |
| Ro5 / CNS Profile | `HBD=0`, `HBA=4-5`, `RotB=1-3`, `3` aromatic rings, neutral, `0` Ro5 violations | Passive BBB-favorable |
| Approval / Labels | Unapproved (`max_phase=2.0`, `withdrawn=False`, `black_box=0`) | ChEMBL; openFDA 404 |
| Oral Regimen | Single PO suspension (Ph1) or **10 mg / 30 mg PO capsule** (Ph2) | `NCT00965432`, `NCT01325740` |
| Bioavailability (`%F`) | **Undisclosed** *(analog mavoglurant `Fa >= 50%`)* | `PMID:23775850` |
| Food Effect | **Undisclosed** | No fed/fasted data |
| Plasma `fu` | **Undisclosed** *(assumed `0.01-0.05` for neutral `LogP 3.8-3.9`)* | Modeling assumption only |
| `Cmax,total` | **Undisclosed** *(scaled at 10-30 mg: `7.0-300 ng/mL` = `21.9-939.4 nM`)* | Section 3 matrix |
| `Cmax,u` | **Undisclosed** *(scaled: `0.22-46.97 nM`)* | `Cmax,total * fu` |
| `AUC` / `Tmax` / `t1/2` | **Undisclosed** *(mavoglurant: `Tmax 2.5 h`, `t1/2 12 h`)* | `PMID:23775850` |
| Metabolism / CYP | **Undisclosed**; heterobiaryl acetylene liability; MTEP/MPEP inhibit **CYP1A2 (`Ki 0.5-1 uM`)** & weak CYP2C19 (`IC50 >50 uM` for 3A4/2C9/2D6/2A6/2B6/2E1) | `PMID:41582453`, `PMID:15193955` |
| BBB Penetration | Qualitatively CNS-penetrant (PET blocking vs `[11C]FPEB`, `[11C]SP203`); `B/P` & `Kp,uu` **undisclosed** | `NCT01896843`, `PMID:27629098` |
| mGluR5 Potency | Rat **`Ki = 20 nM`** (`pChEMBL 7.70`), **Ca2+ `IC50 = 3 nM`**, short residence `<10 min` | `US8609852B2` Ex. 111; `PMID:32358164` |
| MAO-B Potency | **Not measured** (`0` records in `CHEMBL2039`, `0` among `T>=0.70` analogs) | ChEMBL API |

*ChEMBL Curation Note:* `CHEMBL3642985` / PubChem AID `1800231` (`BindingDB_6107_1`) erroneously cites `[3H]LY354740` (group II mGluR ligand) for `Ki = 20.0 nM` (rat mGluR5, `CHEMBL2564`). `US8609852B2` Ex. 109 confirms the actual radioligand was **`[3H]M-MPEP`** (`[3H]methoxymethyl-3-[(2-methyl-1,3-thiazol-4-yl)ethynyl]pyridine`, `10 uM` MPEP nonspecific).

## 3. Free-Concentration Math (`Cmax,u` vs. `IC50`)

With `MW = 319.36 g/mol`, `Cmax,total (nM) = Cmax,total (ng/mL) * 1000 / 319.36`, and `Cmax,u = Cmax,total * fu`. Scaling anchors on **mavoglurant (`CHEMBL3087515`, `MW 313.40`, `200 mg PO -> Cmax = 140 ng/mL = 446.7 nM`, i.e., `0.70 ng/mL/mg`; `PMID:23775850`)**, bracketed by moderate (`3.0 ng/mL/mg`) and high (`10.0 ng/mL/mg`) hypothetical CNS exposures at STX107's `10 mg` and `30 mg` single PO doses (`NCT01325740`).

| Scenario, Dose | `Cmax,tot` (`ng/mL`) | `Cmax,tot` (`nM`) | `fu` | `Cmax,u` (`nM` / `uM`) | `/100 nM` | `/1 uM` | `/10 uM` | `/mGluR5 Ki` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Low (`0.7`), `10 mg` | `7.0` | `21.9` | `0.01` | `0.22` (`0.0002`) | `0.002` | `0.0002` | `0.00002` | `0.011x` |
| Low (`0.7`), `10 mg` | `7.0` | `21.9` | `0.05` | `1.10` (`0.0011`) | `0.011` | `0.0011` | `0.00011` | `0.055x` |
| Low (`0.7`), `30 mg` | `21.0` | `65.8` | `0.02` | `1.32` (`0.0013`) | `0.013` | `0.0013` | `0.00013` | `0.066x` |
| Low (`0.7`), `30 mg` | `21.0` | `65.8` | `0.05` | `3.29` (`0.0033`) | `0.033` | `0.0033` | `0.00033` | `0.164x` |
| Mod (`3.0`), `10 mg` | `30.0` | `93.9` | `0.02` | `1.88` (`0.0019`) | `0.019` | `0.0019` | `0.00019` | `0.094x` |
| Mod (`3.0`), `30 mg` | `90.0` | `281.8` | `0.01` | `2.82` (`0.0028`) | `0.028` | `0.0028` | `0.00028` | `0.141x` |
| Mod (`3.0`), `30 mg` | `90.0` | `281.8` | `0.02` | `5.64` (`0.0056`) | `0.056` | `0.0056` | `0.00056` | `0.282x` |
| Mod (`3.0`), `30 mg` | `90.0` | `281.8` | `0.05` | `14.09` (`0.0141`) | `0.141` | `0.0141` | `0.00141` | `0.705x` |
| High (`10`), `10 mg` | `100.0` | `313.1` | `0.02` | `6.26` (`0.0063`) | `0.063` | `0.0063` | `0.00063` | `0.313x` |
| High (`10`), `30 mg` | `300.0` | `939.4` | `0.01` | `9.39` (`0.0094`) | `0.094` | `0.0094` | `0.00094` | `0.470x` |
| High (`10`), `30 mg` | `300.0` | `939.4` | `0.02` | `18.79` (`0.0188`) | `0.188` | `0.0188` | `0.00188` | `0.939x` |
| High (`10`), `30 mg` | `300.0` | `939.4` | `0.05` | `46.97` (`0.0470`) | `0.470` | `0.0470` | `0.00470` | `2.348x` |

**Required `Cmax,total` for `Cmax,u = IC50` (`Kp,uu = 1.0`, `fu = 0.01-0.05`):**
- `IC50 = 100 nM`: `2,000-10,000 nM` (`638.7-3,193.6 ng/mL`) — **5x mGluR5 `Ki`** (`33x` `IC50 = 3 nM`).
- `IC50 = 1 uM`: `20,000-100,000 nM` (`6,387.2-31,936.0 ng/mL`) — **50x mGluR5 `Ki`**.
- `IC50 = 10 uM`: `200,000-1,000,000 nM` (`63.9-319.4 ug/mL`) — **500x mGluR5 `Ki`**.

Even at `30 mg PO`, `300 ng/mL`, and `fu = 0.05`, `Cmax,u` (`46.97 nM`) stays `<0.5x` of `100 nM` and `<0.05x` of `1 uM`.

## 4. ClinicalTrials.gov & Aging/Neurodegeneration Landscape

| NCT ID | Agent / Sponsor | Phase / Status | Population & Regimen | Relevance |
| :--- | :--- | :--- | :--- | :--- |
| `NCT00965432` | STX107 / Seaside+NIH | Ph1 / COMPLETED (`2009-10`) | Healthy M `18-50 y` (est. `n=40`), PO susp. | FIH PK/safety; **no results** |
| `NCT01325740` | STX107 / Seaside | Ph2 / **SUSPENDED** (*pending eval.*) | FXS M `18-50 y` (est. `n=16`), `10/30 mg` PO | Only patient trial; **no results** |
| `NCT01896843` | STX107 / NIMH | Ph1 / COMPLETED (`2013-16`) | Healthy `18-55 y` (`n=19`), PET blocking | `[11C]FPEB`/`[11C]SP203`; **no RO** |
| `NCT04805983`, `NCT05804383` | BMS-984923 / Yale, Allyx | Ph1 / COMPLETED | AD (`n=36`, `n=51`), PO capsules | Aging/AD mGluR5 comparator |
| `NCT06309147` | BMS-984923 / Allyx | Ph1 / UNKNOWN | PD (est. `n=18`), `50 mg` PO | Aging/PD comparator |
| `NCT01491932`, `NCT00888004` | Mavoglurant / Novartis | Ph2 / COMPLETED | PD-LID | `100 mg BID`: `-32%` LNG AUC (`PMID:25943176`) |
| `NCT04857359` | Dipraglurant / Addex | Ph2/3 / TERMINATED | PD-LID | Class attrition (`PMID:39698283`) |
| `NCT01145755` | AZD2066 / AstraZeneca | Ph2 / TERMINATED | MDD (`n=131`, `18 mg QD`) | Narrow CNS window |

**Zero STX107 trials** target aging, longevity, Alzheimer's, Parkinson's, or inflammation.

## 5. Mechanistic, Selectivity & Chemotype Safety Risks

1. **mGluR5-MAO-B Cross-Binding Precedent:** Human/NHP PET and autoradiography proved pro-psychotic mGluR5 NAMs **fenobam (`CHEMBL2103779`) and AZD9272** bind **MAO-B** at sites shared with `[11C]L-deprenyl-D2` (`PMID:31589885`; *Neuropharmacology* 2020; `PMID:33036760`). Thus STX107's docking (`-11.488 kcal/mol`) is plausible and requires enzymatic testing—yet also flags potential psychotomimetic risk.
2. **Acetylene & CYP1A2 Liability:** Diaryl/heterobiaryl acetylene mGluR5 NAMs carry metabolic bioactivation and hepatotoxicity risks (`PMID:41582453`). Related 2-methyl-4-ethynylthiazole **MTEP** (and MPEP) competitively inhibits **CYP1A2 (`Ki = 0.5-1 uM`)** (`PMID:15193955`).
3. **Rapid Off-Rate & Class Attrition:** STX107 shows short mGluR5 residence time (`<10 min` vs `>400 min` for mavoglurant/basimglurant; `PMID:32358164`). Clinical mGluR5 NAM failures reflect unconfirmed target engagement (`PMID:35489028`) and narrow safety/efficacy windows (`PMID:39698283`).

## 6. Verdict Rationale & Next Steps

**Verdict: `PK_LOW_EXPOSURE`** *(preferred over `PK_SAFETY_BLOCK` because `NCT01325740`'s `"pending further evaluation"` suspension lacks publicly confirmed clinical toxicity, FDA withdrawal, or posted AE data; dose escalation for MAO-B coverage would nonetheless pose mGluR5 CNS/psychotomimetic and acetylene/CYP1A2 risks).*

**De-risking Experiments:** (1) Measure recombinant hMAO-B/hMAO-A `IC50`/`Ki` plus time-dependent inhibition (internal alkyne) — only `<10-50 nM` potency could allow pulse engagement at `30 mg` PO; (2) profile human `fu`, hepatocyte `CLint`, CYP1A2/2C19/3A4, GSH-trapping, and hERG; (3) because `US8609852B2` expired (`2025-10-06`), use STX107 only as a tool probe and favor non-acetylene scaffolds for repurposing.

## 7. Verified Citations

- `PMID:32358164` (`PMC7705108`) Arsova et al., *Mol Pharmacol* 2020;98:49-60 (`10.1124/mol.119.119032`)
- `PMID:29522307` Fu et al., *ACS Chem Neurosci* 2018;9:1492-1502 (`10.1021/acschemneuro.8b00059`)
- `PMID:39698283` (`PMC11651194`) Kos et al., *ACS Pharmacol Transl Sci* 2024;7:3671-3690 (`10.1021/acsptsci.4c00213`)
- `PMID:35489028` (`PMC9060375`) Grabb & Potter, *J Clin Psychopharmacol* 2022;42:234-237 (`10.1097/jcp.0000000000001553`)
- `PMID:27629098` (`PMC5531344`) Lohith et al., *J Cereb Blood Flow Metab* 2017;37:2458-2470 (`10.1177/0271678x16668891`)
- `PMID:31589885` Varnäs et al., *Neuropharmacology* 2020;162:107809 (`10.1016/j.neuropharm.2019.107809`)
- `PMID:33036760` (`PMC8258980`) Varnäs et al., *Br J Anaesth* 2021;126:238-244 (`10.1016/j.bja.2020.08.052`)
- `PMID:15193955` Green et al., *Life Sci* 2004;75:947-953 (`10.1016/j.lfs.2004.02.009`)
- `PMID:15225713` Roppe et al., *Bioorg Med Chem Lett* 2004;14:3993-3996 (`10.1016/j.bmcl.2004.05.037`)
- `PMID:23775850` Walles et al., *Drug Metab Dispos* 2013;41:1626-1641 (`10.1124/dmd.112.050716`)
- `PMID:25943176` Sivasubramanian et al., *Int J Clin Pharmacol Ther* 2015;53:550-556 (`10.5414/cp202321`)
- `PMID:41582453` (`PMC12879744`) Henderson et al., *ACS Chem Neurosci* 2026;17:610-623 (`10.1021/acschemneuro.5c00896`)
- `US8609852B2` (`CHEMBL3639017`, expired `2025-10-06`); `NCT00965432`, `NCT01325740`, `NCT01896843`