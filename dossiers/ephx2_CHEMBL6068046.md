# Tier 1 Primary Audit: Cenacitinib (`CHEMBL6068046` / VTX958) vs. sEH (`EPHX2`)

## 1. Executive Summary & Verdict
- **Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit:** **`INTERMITTENT_PULSE_ONLY`** *(conditional; **NOT** a `CHRONIC_DAILY_CANDIDATE` at clinical 225–300 mg BID doses, and **NOT** yet `REJECTED_CLINICAL_SAFETY` given 0 deaths, 0 drug-related SAEs, 0 Hy's Law bilirubin shifts, and a placebo-like 50 mg BID arm).*
- **Summary:** Cenacitinib (**VTX958**, Ventyx Biosciences; Eli Lilly acquisition agreement Jan 7, 2026) is an investigational oral allosteric **TYK2 JH2** inhibitor (Kd 0.058 nM) bearing a central **1,3-disubstituted urea** (`-NH-C(=O)-NH-`)—the canonical transition-state-mimic pharmacophore of soluble epoxide hydrolase (**sEH / `EPHX2`**, `CHEMBL2409`, `UniProt P34913`). It is **novel** on sEH (0 PubMed/EuropePMC/ChEMBL bioactivity hits), docks at **`-11.08 kcal/mol`** onto catalytic `ASP335`/`TYR383`/`TRP336`, and mirrors kinase-urea precedent (**sorafenib** IC50 12.0 nM; **regorafenib** IC50 0.5 nM). Four blockers prevent `PROMISING_NOVEL`: (1) zero experimental `EPHX2` IC50/Ki; (2) undisclosed human `%F`, `Cmax`, `AUC`, `t1/2`, `fu`, CYP/UGT metabolism, and hERG/QTc; (3) unavoidable sub-nM **TYK2 immunosuppression** (URTI 11.6% vs. 2.3% placebo); and (4) **dose-dependent Phase 2 ALT/AST/GGT elevations** (14.0% ALT, 5% Grade ≥3 ALT & GGT at 300 mg BID) with all three Phase 2 trials terminated.

## 2. Identity & Physicochemical Profile

| Field | Verified Value |
| :--- | :--- |
| **INN / Code / Status** | Cenacitinib (`PL131`, INN `13191`) / **VTX958** · Max Phase 2 (3 trials terminated; unapproved) |
| **IDs** | `CHEMBL6068046` · PubChem `CID 156338076` · CAS **`2641636-52-2`** · UNII `SB88R8KGL3` · `DB21735` · `CHEBI:759964` · `NCI-C211802` |
| **InChIKey / Formula / MW** | `WMXUGUJEUBVMSQ-WDEREUQCSA-N` · `C19H19F2N7O3` · **431.40 Da** (exact 431.1517) |
| **Descriptors** | XLogP3 `1.9` · ALogP `2.66` · TPSA `113.84 Å²` · HBD `4` · HBA `8` (`9` PubChem) · RTB `5` · HA `31` · QED `0.4912` · Ro5 viol. `0` |
| **SMILES** | `CNc1cc(Nc2cc(F)cc3c2OCCO3)nc2c(NC(=O)N[C@@H]3C[C@@H]3F)cnn12` |
| **Primary / Audit Target** | Primary: **TYK2 JH2** (allosteric) · Audit: **sEH (`EPHX2`, `CHEMBL2409`, `P34913`)** |

## 3. Novelty, Structural / SAR Analysis & Primary Pharmacology
- **Literature Novelty:** **Confirmed novel.** `cenacitinib`/`VTX958`/`2641636-52-2` return **0** ChEMBL activities (`CHEMBL2409` or any target), **0** PubMed `EPHX2`/sEH hits, and **0** `TYK2 AND EPHX2` hits. EuropePMC lists 15 `VTX958` reviews/articles (e.g., `PMID:37863021`, `38399292`, `39711916`, `41312187`, plus `PMID:42582698`/`PMC13458456` on its CF3-free 2-fluorocyclopropyl group); none cite sEH. sEH is a validated aging/neuroinflammation target (`PMID:39503424`, `43101376`, `43121311`, `42903448`).
- **Pharmacophore & Docking Check:** Low `max_tanimoto` (`0.1978`) reflects the `pyrazolo[1,5-a]pyrimidine` + `7-fluoro-2,3-dihydro-1,4-benzodioxin` core vs. adamantyl-ureas, yet cenacitinib retains a **1,3-disubstituted alkyl-aryl urea** (`(1R,2S)-2-fluorocyclopropyl` urea) matching the canonical sEH transition-state-mimic motif (`PDB:3ANS` 1.98 Å, `3WKE` 2.75 Å [t-AUCB], `4OCZ` 2.94 Å, `5AM3` 2.20 Å). Consensus score **`-11.08 kcal/mol`** (`conf1 -11.041`, `conf2 -11.119`; `LE 0.357 kcal/mol/HA`; 12 contacts, 5 polar; uncalibrated `RT ln(Kd)` ~`7.6 nM`, range `7.1–8.1 nM`). Contacting residues map directly to the **`P34913` catalytic pocket**: nucleophile **`ASP335`** (urea NH H-bonds), oxyanion/substrate-binding **`TYR383`** (urea C=O H-bond, pairing with `TYR466`), floor **`TRP336`**, and tunnel **`LEU408`, `SER412`, `MET419`, `ASP496`, `PHE497`, `LEU499`, `TRP525`** (next to proton acceptor `HIS524`).
- **Kinase-Urea Precedent & Selectivity Risk:** Urea kinase inhibitors potently hit human sEH (`CHEMBL2409`): **sorafenib** (`CHEMBL1336`) **IC50 = 12.0 nM** and **regorafenib** (`CHEMBL1946170`) **IC50 = 0.5 nM** (`CHEMBL2396585`, `PMID:23726028`, `US-9029401-B2`). Non-urea **deucravacitinib** (`CHEMBL4435170`) has `0` `CHEMBL2409` records. Nearest ChEMBL analogs (`50–54%` sim, e.g., `CHEMBL6044813`, `6011935`, `5999128`; patents `US-10508120-B2`/`CHEMBL5727451`, `US-10577373-B2`/`CHEMBL5727578`) retain TYK2 Kd ≤ `0.2–0.6 nM`. **At systemic doses, TYK2 suppression cannot be separated from sEH inhibition.**

| TYK2 / JAK Assay (Ventyx S-1/A & FY24 10-K) | VTX958 | Deucravacitinib (`CHEMBL4435170`) | Note |
| :--- | :---: | :---: | :--- |
| TYK2-JH2 / JAK1-JH2 `Kd` | **`0.058 nM`** / `240 nM` | `0.009 nM` / `0.43 nM` | **4,138×** vs. 47.8× (**~87×** more selective) |
| IFNα PBMC / WB `IC50` | `12 nM` / **`170 nM`** | `5 nM` / `32 nM` | WB/PBMC shift: **14.2×** vs. 6.4× |
| IL-12 PBMC / WB `IC50` | `21 nM` / **`324 nM`** | `10 nM` / `78 nM` | WB/PBMC shift: **15.4×** vs. 7.8× |
| IL-23 / IL-12+18 PBMC `IC50` | `5 nM` / `35 nM` | `10 nM` / `8 nM` | JAK1 (IL-4/6/10/22, IFNγ): **`>10,000 nM`** |

## 4. Oral PK, Delivery & Free-Concentration Math (`Cmax,u` vs. `IC50`)

| PK / ADME Parameter | Cenacitinib / VTX958 | Deucravacitinib (OpenFDA Sotyktu Ref.) |
| :--- | :--- | :--- |
| **Oral Clinical Dose** | IR `50–300 mg BID`, `300 mg QD` (Ph1: `500 mg` SAD, `350 mg BID` MAD); ER **`375 mg QD`** | `6 mg QD` (50–100× lower mass dose) |
| **`%F` / Metabolism / DDI** | **UNDISCLOSED** (CYP/UGT/SULT, mass balance, metabolites, P-gp/BCRP unpublished) | `F = 99%`; CYP1A2 (BMT-153261), 2B6/2D6, CES2, UGT1A9 |
| **PPB / `fu`** | **UNDISCLOSED** *(est. `fu ≈ 0.065–0.10` from 14–15× WB/PBMC shift)* | `82–90%` (`fu 0.10–0.18`; B/P `1.26`) |
| **Total & Unbound `Cmax`** | **UNDISCLOSED** (no numeric Ph1 PK table in filings/PubMed) | `45 ng/mL` (`105.8 nM`); `Cmax,u 10.6–19.0 nM` |
| **`t1/2` / `Tmax` / `Vd` / BBB** | **UNDISCLOSED** (BID IR for 24 h coverage) · BBB likely **low** (`TPSA 113.8 Å²`, `HBD 4`) | `10 h` / `2–3 h` / `140 L` |

- **Scenario Math *(NOT measured human PK)*:** Ventyx's 8-K Ex 99.2 reports **ER `375 mg QD`** (approximating IR `225–300 mg BID`) maintained **IL-12 `IC90`** for most of the day. From `IL-12 WB IC50 = 324 nM` (MW `431.40`): `IC90 = 2,916 nM` (`1,258 ng/mL`, Hill `h=1.0`), `1,402 nM` (`605 ng/mL`, `h=1.5`), or `972 nM` (`419 ng/mL`, `h=2.0`). Validating the shift heuristic on deucravacitinib (`WB/PBMC 6.4–7.8×` vs. `1/fu = 5.6–10×`), VTX958's **14.2–15.4×** shift implies `fu ≈ 0.065–0.10` (PBMC serum % and B/P undisclosed), yielding free trough **`C_u ≈ 63–190 nM`** (`fu 0.065`) or `97–292 nM` (`fu 0.10`), so peak **`Cmax,u` ~ `100–300 nM`** at `300 mg BID` IR.
- **`Cmax,u / sEH IC50` Ratio at `300 mg BID` (100–300 nM free):** `1 nM` → `100–300×` (strong; `≤50 mg BID` feasible); `10 nM` → `10–30×`; `50 nM` → `2–6×`; `100 nM` → `1–3×`; `500 nM` → `0.2–0.6×` (inadequate).
- **Delivery:** Oral tablets already achieve systemic target coverage (Ro5 `0`, no phytosome/liposomal/sublingual need); ER reduces `Cmax` and `%CV` vs. IR. Poor predicted CNS/BBB penetration limits AD/neurodegeneration use without optimization.

## 5. Clinical Outcomes, Safety Table & Regimen Fit
- **Trials (all terminated):** **Ph1 SAD/MAD** (`N=96`, ≤`500 mg` SAD / `350 mg BID` ×14d MAD): mild TEAEs, 0 DLTs/discontinuations/drug-related SAEs, no lipid/CPK/hematology signal (FY24 10-K). **`NCT05655299` (Ph2 PsO SERENITY, `N=222`/`220`, terminated — business decision):** Wk 16 PASI-75 `48.8%` (300 BID), `48.9%` (225 BID), `31.8%` (300 QD), `24.4%` (50 BID) vs. `14.0%` placebo (`p<0.001` both BID high doses; OR `5.77`, `6.05`), but below Ph3 bar. **`NCT05715125` (Ph2 PsA, `N=205`, terminated):** no results. **`NCT05688852` (Ph2 CD HARMONY, `N=107`/`109`, terminated):** missed Wk 12 CDAI (`-113.6`, `-134.1` vs. `-104.3`, `p>0.05`) despite SES-CD endoscopic response (`32.4%`, `24.3%` vs. `5.7%`, `p=0.007`/`0.026`); 0 serious infections, VTE, MACE, or deaths in active arms (`DOI:10.1093/ecco-jcc/jjae190.1175`).

| `NCT05655299` Safety (16-wk PC) | Pbo (`n=43`) | 50 BID (`45`) | 300 QD (`44`) | 225 BID (`45`) | 300 BID (`43`) | LTE 300 BID (`132`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Any TEAE / Drug-Related *(8-K)* | `41.9%` / `7%` | `37.8%` / `11%` | `45.5%` / `16%` | `62.2%` / `22%` | `58.1%` / `23%` | NR |
| AE→Disc. *(8-K / CT.gov flow)* | `1 (2%)` | `1 (2%)` | `3 (7%)`/`2` | `5 (11%)` | **`5 (12%)`** | `1 (0.8%)` |
| SAE (All / Drug-Rel.) · Deaths | `1`/`0` · `0` | `1`/`0` · `0` | `1`/`0` · `0` | `0`/`0` · `0` | `1`/`0` · `0` | `4 (3.0%)`/NR · `0` |
| **ALT↑ (≥5% CT.gov / Grade ≥3)** | `0%` / `0%` | `0%` / `0%` | `6.8%` / `2%` | `4.4%` / `2%` | **`14.0%` / `5%`** | `3.8%` / NR |
| **AST↑ (≥5% / Grade ≥3)** | `2.3%` / `0%` | `0%` / `0%` | `2.3%` / `2%` | `0%` / `0%` | **`9.3%` / `2%`** | `3.8%` / NR |
| **GGT / Bili / ALP Grade ≥3** | `0`/`0`/`0` | `0`/`0`/`0` | `0`/`0`/`0` | `2%`/`0`/`0` | **`5%`**/`0`/`0` | NR |
| URTI / Acne *(CT.gov)* | `2.3%`/`0%` | `2.2%`/`0%` | `6.8%`/`0%` | `6.7%`/`6.7%` | **`11.6%`**/`2.3%` | `3.8%`/`3.0%` |
| CPK↑ (≥5%/Gr≥3) · TG Gr≥3 | `4.7%`/`7%` · `7%` | `0%`/`2%` · `2%` | `0%`/`2%` · `0%` | `0%`/`5%` · `7%` | `7.0%`/`2%` · `2%` | `3.0%`/NR · NR |

*SAEs (all unrelated in PC): MI (Pbo), vomiting (50 BID), colon cancer (300 QD), appendicitis (300 BID). Grade ≥3 cytopenias, creatinine, cholesterol, INR = `0` all arms.*
- **Key Risks & Gaps:** Clear dose-dependent **ALT/AST/GGT hepatobiliary signal** (no Grade ≥3 bilirubin/Hy's Law), **URTI 5× placebo**, and **acne** (TYK2 class). Deucravacitinib has **no FDA boxed warning** (OpenFDA), though infection/TB warnings apply. **hERG/QTc, CYP/UGT DDI, Ames/genotoxicity, carcinogenicity, reprotox** (1 LTE pregnancy dropout), and bioactivation remain **undisclosed**.
- **Regimen Classification:** **`INTERMITTENT_PULSE_ONLY`** (conditional). Daily `225–300 mg BID` fails healthy-aging chronic safety criteria (`CHRONIC_DAILY_CANDIDATE`); however, `50 mg BID` matched placebo on LFTs/URTI/dropouts, avoiding outright `REJECTED_CLINICAL_SAFETY` pending potency/ADME data.

## 6. Access, IP & Next-Step Gates
- **Access / IP:** **NOT OTC / NOT generic / NOT approved.** Research vendors (PubChem, CAS `2641636-52-2`): **MedChemExpress (`HY-159827`)**, **TargetMol (`T201149`)**, **Adooq (`A33306`)**, Biorbyt, Molport. Patents: `US-11753411-B2`, `US-20210139486-A1` (cpd 5), `EP-4054581-B1`, `CN-114929226-B`, `WO-2024011136-A1`, `WO-2024151992-A1`, `US-20260176281-A1`; composition-of-matter expires **Nov 2040** (polymorph/process **2043–2044**, FY24 10-K). Owned by Ventyx (**Eli Lilly** merger announced Jan 7, 2026).
- **Go/No-Go Gates:** (1) Measure recombinant human/rodent **sEH `IC50`/`Ki`** vs. sorafenib/regorafenib (go: `≤20 nM`, ideal `≤5 nM`); (2) Run **hERG, CYP/TDI, Caco-2/MDCK, `fu`, HLM/hepatocyte DILI/BSEP** panel; (3) If active, pursue **SAR decoupling** sEH urea binding from TYK2 JH2 (`Kd >> 1 µM`).

## 7. Verified References
`CHEMBL6068046`, `CHEMBL2409`, `UniProt P34913`, `CID 156338076`, `CAS 2641636-52-2`, `UNII SB88R8KGL3`, `CHEMBL4435170`, `CHEMBL1336`, `CHEMBL1946170`, `CHEMBL2396585`, `CHEMBL5727451` (`US-10508120-B2`), `CHEMBL5727578` (`US-10577373-B2`); `PDB:3ANS`, `3WKE`, `4OCZ`, `5AM3`; `PMID:23726028` (`10.1016/j.bmcl.2013.05.011`), `PMID:42582698` (`PMC13458456`), `PMID:37863021`, `38399292`, `39711916`, `41312187`, `39503424`, `43101376`, `43121311`, `42903448`; `DOI:10.1093/ecco-jcc/jjae190.1175`; `NCT05655299`, `NCT05688852`, `NCT05715125`; OpenFDA Sotyktu label; Ventyx SEC `CIK 0001851194` S-1/A (`2021-10-15`), 8-K Ex 99.1/99.2 (`2023-11-06`), FY24 10-K (`2025-02-27`), 8-K Ex 99.1 (`2026-01-07`); `US-9029401-B2`.