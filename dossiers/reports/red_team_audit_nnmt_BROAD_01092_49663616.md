<!-- task_key=red_team_audit:nnmt_BROAD_01092 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Tier 4 Red-Team Audit: Chromocarb (`BROAD_01092`) × NNMT (`CHEMBL2346486`)

**Candidate:** `nnmt_BROAD_01092` | **Name:** Chromocarb (4-oxo-4H-chromene-2-carboxylic acid; free acid `CAS 4940-39-0`, `PubChem CID 2741`; diethylamine salt `CAS 23915-80-2`, `UNII R0O8TF63DH`, `CID 159960`)  
**SMILES / InChIKey:** `O=C(O)c1cc(=O)c2ccccc2o1` / `RVMGXWBCQGAWBR-UHFFFAOYSA-N` (`CHEMBL83628`)  
**Target:** Human Nicotinamide N-methyltransferase (NNMT, `CHEMBL2346486`, `UniProt P40261`, 264 aa, cytosolic)  
**Prior Audit:** `UNCERTAIN_NEEDS_DATA` (`tier_d_uncertain_resolution`)  
**Red-Team Verdict:** **`DOWNGRADE_RISK`**

---

## 1. Executive Critique of `prior_verdict` & `prior_reason`

The prior assessment rightly flagged missing experimental NNMT `IC50`, absent human `%F`/`Cmax,u`, and `pKa < 2.0` permeability risk, while crediting the strong computational pose (`consensus_kcal = -9.063`, `MD STABLE_BINDER`, RMSD `0.779 Å`, interaction `-23.8 kcal/mol`) and clean hERG (`>30 µM`). **Four material disqualifiers missed by the prior audit overturn that cautious stance and explain why the docking/MD score is very likely a protonation-state / fragment artifact:**

1. **Unaccounted `pKa < 2.0` protonation penalty & Asp197 electrostatic clash** collapses `-9.063 kcal/mol` toward **>50–100 mM** effective affinity if neutral `-COOH` was docked.
2. **Newly uncovered ChEMBL transporter/kinase hits** (`OATP1B1` **133.6%**, `OATP1B3` **93.0%** inhibition at 10 µM; **CK2 `IC50 = 5.98 µM`**; PTGS1 TR-FRET `AC50 = 23.9 µM`) contradict any assumption of benign selectivity.
3. **Regulatory / translational reality gap:** Broad tags it `Launched`, but ChEMBL records `max_phase = 2.0` (`first_approval = null`); in France, **CAMPEL 200 mg** (diethylamine salt) was delisted for `SMR insuffisant` (10 Dec 2002), discontinued (28 Feb 2007), and ANSM authorization archived (7 May 2011).
4. **Fragment promiscuity pattern:** Tiny planar core (`MW = 190.15`, 14 heavy atoms) recently produced *in silico* hits against SARS-CoV-2 helicase (`PMID: 40525420`, 2025) while failing wet-lab SARS-CoV-2 assays (`CHEMBL4303805` `-33.31%` Caco-2; `CHEMBL4651403` `IC50 > 20 µM`).

---

## 2. Structural & SAR Challenge (PDB `3ROD` & ChEMBL `CHEMBL2346486`)

Mapping the docked contact shell onto human NNMT ternary complex **`PDB 3ROD`** (2.72 Å, SAH + nicotinamide `NCA`, `PMID: 21823666`, `DOI: 10.1021/bi2007614`) shows chromocarb occupies the **canonical nicotinamide acceptor pocket**, not the SAM pocket:

| Residue (`3ROD` A) | Min Dist to `NCA` (Å) | Min Dist to `SAH` (Å) | Canonical Role (`UniProt P40261` / `3ROD`) |
| :--- | :---: | :---: | :--- |
| `SER213_A` | **2.77** (`OG–O7`) | 8.57 | H-bond anchor to NCA carboxamide |
| `TYR20_A` | **2.90** (`OH–C6`) | **3.07** | Catalytic pocket cap; mutagenesis destroys activity |
| `ASP197_A` | **2.98** (`OD1–N7`) | 7.62 | **Essential anionic acceptor** for NCA amide; mutagenesis abolishes activity |
| `TYR204_A` | **3.39** (`CE1–N1`) | **3.92** | Aromatic sandwich/packing with NCA ring |
| `SER201_A` | **3.43** (`OG–O7`) | 10.72 | Hydrophilic flap H-bond network |
| `ALA198_A` | **3.44** (`CB–N7`) | 9.71 | Hydrophobic pocket wall |
| `LEU164_A` | **3.46** (`O–C2`) | **3.30** | Hydrophobic shelf bridging NCA/SAH |
| `ASP167_A` | **4.11** (`CB–N7`) | 7.51 | Acidic pocket rim |
| `ALA168_A` | **4.79** (`CB–C2`) | **4.26** | Outer hydrophobic wall |
| `ALA247_A` | **5.50** (`CB–C4`) | 11.20 | Distal hydrophobic pocket floor |

**Critical thermodynamic calculation (AstraZeneca Sirius titration `CHEMBL3301375`: `pKa_A1 < 2.0`):**
- Fraction neutral `-COOH` at pH 7.4: $f_{\text{neutral}} = \frac{1}{1 + 10^{(7.4 - 2.0)}} \le \mathbf{3.98 \times 10^{-6}}$ (**>99.999% carboxylate anion `-COO-`**).
- If docking/MD used neutral `-COOH` (matching the input SMILES) to H-bond with `Asp197`/`Ser201`/`Ser213`, the mandatory protonation penalty is:
  $$\Delta G_{\text{prot}} = 2.303\,RT\,(\text{pH} - \text{p}K_a) \ge 1.4192 \times 5.4 = \mathbf{+7.66\text{ kcal/mol}}\ (37\,^\circ\text{C};\ +7.37\text{ kcal/mol at }25\,^\circ\text{C})$$
  (or **+8.23 kcal/mol** if `pKa ≈ 1.6`).
- Net binding free energy collapses from **`-9.063 kcal/mol`** ($K_d = 411\text{ nM}$ at 37 °C; `227 nM` at 25 °C; raw `LE = 0.647 kcal/mol/HA`) to **`-1.40 kcal/mol`** (**$K_d \approx 103\text{ mM}$** at 37 °C; `57.1 mM` at 25 °C; net **`LE = 0.100 kcal/mol/HA`**).
- Conversely, if docked ionized (`-COO-`), the anion confronts **Asp197** (`2.98 Å` from `NCA N7`) and `Asp167` with **no Lys/Arg counterion** inside the nicotinamide subpocket—strong electrostatic repulsion and Born desolvation penalty.
- **ChEMBL NNMT chemotype audit (`CHEMBL2346486`, 593 total activity rows):** **0 chromones** tested/active. Among **135** carboxylic-acid `IC50`/`Ki` rows, **130/135 (96.3%)** are **adenosine-bearing SAM/SAH bisubstrate mimics** whose carboxylate sits in the **SAM amino-acid pocket** (e.g., `CHEMBL4553052` $K_i = 0.19\text{ nM}$, `CHEMBL4580446` $K_i = 0.24\text{ nM}$, `CHEMBL4591248` $K_i = 0.50\text{ nM}$), and the only 2 small non-adenosine acids (`CHEMBL5182629`, `CHEMBL5183425`) are weak α-amino acids (`IC50 = 25 µM`). **Low `max_tanimoto` (0.1778) reflects electrostatic incompatibility, not privileged novelty.**

**Benchmark potency & cell-permeability comparison:**

| Inhibitor | Class / Charge (pH 7.4) | Potency | Cellular Status / Citation |
| :--- | :--- | :--- | :--- |
| **Chromocarb** | Chromone-2-acid (`-1`, `pKa < 2.0`) | **Untested** (net pred. `57–103 mM` if neutral-docked) | No NNMT data (`0` PubMed/EuropePMC/CT.gov hits) |
| **JBSNF-000088** | 6-MeO-nicotinamide (neutral) | hNNMT `IC50 = 1.8 µM` (mNNMT `5.0 µM`) | Active in cells (`U2OS 1.6 µM`, `3T3-L1 6.3 µM`); `PMID: 29483571` |
| **LL320** | Propargyl bisubstrate | Tight-binding `Ki ≈ 1.6 nM` | Polar probe; `PMID: 31724854` |
| **GYZ-319 / analog** | Alkene bisubstrate (`±` acid/amine) | Single-digit nM (`IC50`) | **Inactive in cells until isopropyl-ester prodrug masked acid** (`PMID: 34424711`, `PMID: 34572571`) |

---

## 3. Novelty, PK / Unbound Exposure Math & Delivery

- **Novelty verification:** PubMed (`chromone-2-carboxylic` + `NNMT`): **0 hits**; EuropePMC: **0 hits**; ClinicalTrials.gov: **0 studies** (`chromocarb`, `chromocarbe`, `chromone-2-carboxylic`). Total PubMed `chromocarb`/`Fludarene`/`Campel`/`Angiophtal`: 19 records (mostly 1981–1988 CVI/ophthalmology); EuropePMC: 36 records.
- **Human PK gap:** Historic oral dosing was **800–1200 mg/day** of the diethylamine salt (`MW = 263.29`, e.g., 4–6 × 200 mg capsules). Free-acid equivalents (`MW = 190.15`): **144.4 mg** per 200 mg salt, **288.9 mg** per 400 mg dose, **866.6 mg/day** at 1200 mg/day. `PMID: 3730530` (Aiache 1986, *n* = 8 volunteers) reported breakfast vs. lunch bioequivalence (`Cmax`, `tmax`, `AUC`) with reduced/delayed dinner absorption; `PMID: 3358250` (1988) studied PK/PD ratios. **Neither paper exposes quantitative `%F`, `Cmax`, `fu`, `Vd`, or `t1/2` in indexed abstracts/databases.**
- **Free-concentration bounding model (`400 mg` salt = `288.9 mg` acid equiv; $C_{\max,\text{tot}} = \frac{D \cdot F}{V_d \cdot \text{MW}}$):**

| Scenario (`400 mg` salt) | Assumed `%F` | Assumed $V_d$ (L) | Est. `Cmax,total` (µM) | Est. `Cmax,u` (`fu=0.20`) | Passive Cytosolic `[A-]_in,u` (`-60` to `-70 mV`) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Low F, ECF-like $V_d$ | 10% | 17.5 (0.25 L/kg) | `8.68` | `1.74` | `0.13–0.18 µM` |
| Mid F, ECF-like $V_d$ | 50% | 17.5 (0.25 L/kg) | `43.41` | `8.68` | `0.63–0.92 µM` |
| Low F, TBW-like $V_d$ | 20% | 42.0 (0.60 L/kg) | `7.23` | `1.45` | `0.11–0.15 µM` |
| Mid F, TBW-like $V_d$ | 50% | 42.0 (0.60 L/kg) | `18.09` | `3.62` | `0.26–0.38 µM` |

- **Double cytosolic barrier:** NNMT is intracellular (`P40261`). Because chromocarb is >99.999% anionic at pH 7.4, passive membrane permeability is minimal AND Nernst-Donnan exclusion ($e^{zFV_m/RT}$) at $V_m = -60$ to $-70\text{ mV}$ cuts equilibrium cytosolic free concentration to **`0.073–0.106×`** extracellular `Cmax,u`. **To achieve 50% NNMT occupancy (`[A-]_in,u / IC50 ≥ 1`) without active import, chromocarb would need an unmasked `IC50 ≤ 0.1–0.9 µM`**—implausible given `pKa` penalty/Asp197 clash and `0.65` raw LE ceiling.
- **Exception / formulation workaround:** Active **OATP1B1/1B3** hepatic uptake (if substrate, not pure inhibitor) could elevate hepatocyte `[A-]_in,u` selectively for liver/MASLD NNMT, leaving adipose/tumor/CNS untouched. An **esterase-sensitive prodrug** (ethyl/isopropyl ester, mirroring `PMID: 34572571`) improves uptake into cells, *but* still releases the anionic free acid intracellularly where Asp197 repulsion remains unsolved. Carboxamide conversion creates a **new chemical entity** (not repurposing) and introduces hits seen in `CHEMBL1430153` (benzylamide: Prelamin-A/C `50.1 nM`, Ran/Importin-β1 `290.9 nM`).

---

## 4. Selectivity, Off-Targets & Chronic Safety Audit (`CHEMBL83628`, 69 rows)

- **Validated clean panel (`CHEMBL5291721`, `PMID: 37468498`, 2023):** `AC50 > 30,000 nM` across **27 targets** including **hERG/`KCNH2` (`CHEMBL240`)**, `MAOA`, `DRD1`, `DRD3`, `HTR1A`, `HTR2B`, `OPRM1`, `CHRM1/2`, `ADRA1A/2A`, `ADORA3`, `HRH3`, `SLC6A2/3/4`, `ESR1`, `AR`, `PGR`, `ACHE`, `KDR`, `PDE3A`, `PDE4A`, `F2`, `TBXA2R`, and rat `Gabra1`. Also PTP1B `IC50 > 1 mM` (`PMID: 12852966`), MAO-A/B qualitatively inactive (`PMID: 20382016`), HDAC6 `-1.55%`/`10.17%`.
- **Newly flagged off-target & DDI liabilities:**
  - **OATP1B1 (`CHEMBL3039488`, `133.61%`) & OATP1B3 (`CHEMBL3039491`, `93.0%`) at 10 µM** (`PMID: 23571415`): Major potential hepatic DDI risk (statins, repaglinide, bilirubin) at portal concentrations near `8–43 µM` total; >100% value also mandates checking sodium-fluorescein fluorescence/background artifacts.
  - **CK2 (`CHEMBL5128851`, `IC50 = 5.98 µM`, `pChEMBL 5.22`, `PMID: 35580724`):** Directly overlaps modeled oral `Cmax,total` (`7–43 µM`); tension with `Not Active` CK2α thermal shift (`PMID: 28495381`) requires orthogonal verification. Chronic CK2 inhibition is undesirable for anti-aging regimens (cell-cycle/apoptosis/survival signaling).
  - **PTGS1/COX-1 (`CHEMBL5291869`, TR-FRET `AC50 = 23.9 µM` vs. fluorescence `>30 µM`):** Weak, likely assay-dependent signal.
  - **GPR35 privileged core:** `8-benzamidochromen-4-one-2-carboxylic acids` are single-digit nM human GPR35 agonists (`EC50 = 11.1–12.1 nM`, `PMID: 23713606`; `[3H]PSB-13253` `KD = 5.27 nM`, `PMID: 23888932`) with steep human-vs-rodent potency shifts. Unsubstituted chromocarb is untested, but SAR elaboration risks GPR35 agonism (gut/immune/vascular modulation).
- **Chronic vs. pulse safety, DILI, BBB, CMC:**
  - **DILI / acute tox:** Mouse i.p. `LD50 = 585 mg/kg` (registry/SDS); no documented clinical DILI signal or LiverTox entry—French withdrawal was efficacy-based (`SMR insuffisant`). However, **C2-carboxylic acid acyl glucuronidation** poses a theoretical idiosyncratic covalent-adduct risk under chronic high-dose (800–1200 mg/day) administration.
  - **BBB:** `PMID: 3034470` (1987) showed reduced *collagenase-induced BBB breakdown* (basal-lamina sparing), **not** CNS penetration. Low `MW` is offset by anionic charge (`pKa < 2.0`), predicting poor passive brain exposure (`CNS` NNMT unreachable).
  - **Primary pharmacology & efficacy:** Oral antioxidant data are inconsistent—**negative** in *ApoE-/-* mice (`50 mg/kg`, `PMID: 18243175`) vs. positive in rabbit vitrectomy (`100 mg/kg/d`, `PMID: 11878815`) and rat exercise (`50 mg/kg/d`, `PMID: 11881979`); historical phlebotonic efficacy did not sustain reimbursement (`PMID: 33141449`, Cochrane 2020).
  - **CMC / Nitrosamine salt risk:** The marketed **diethylamine salt** (`CHEMBL1189`) contains a secondary aliphatic amine susceptible to **N-nitrosodiethylamine (NDEA)** formation (EMA/FDA lifetime AI **`26.5 ng/day`**). Theoretical CMC flag (no recall documented), easily eliminated via `Na+`/`K+` salt.

---

## 5. Risk Matrix

| Dimension | Finding | Severity | Evidence |
| :--- | :--- | :---: | :--- |
| **Target Engagement / Docking Artifact** | `pKa_A1 < 2.0` adds `≥+7.66 kcal/mol` penalty (37 °C; net `Kd ≈ 103 mM`) or causes `-COO-` vs `Asp197` clash (`2.98 Å` to NCA). 0/593 ChEMBL NNMT chromones. | **CRITICAL** | `CHEMBL3301375`; `PDB 3ROD` (`PMID: 21823666`); `CHEMBL2346486` |
| **Cellular Permeability / Cytosolic PK** | >99.999% ionized; Nernst-Donnan exclusion (`0.073–0.106×`); unmasked NNMT acids fail in cells without ester prodrug. | **HIGH** | `CHEMBL3301375`; `PMID: 34572571` |
| **Human PK Quantification** | Missing indexed `%F`, `Cmax`, `fu`, `Vd`, `t1/2`; `Cmax,u` scenario math unlikely to clear potency bar passively. | **HIGH** | `PMID: 3730530`; `PMID: 3358250`; `0` CT.gov studies |
| **Hepatic DDI (`OATP1B1`/`1B3`)** | `133.61%` (OATP1B1) and `93.0%` (OATP1B3) inhibition at 10 µM (verify vs fluorescein artifact). | **HIGH** | `CHEMBL3039488`, `CHEMBL3039491` (`PMID: 23571415`) |
| **Kinase Off-Target (`CK2`)** | `IC50 = 5.98 µM` overlaps modeled `Cmax,total`; chronic anti-aging liability. Needs confirmation vs DSF. | **MEDIUM** | `CHEMBL5128851` (`PMID: 35580724`) vs `CHEMBL4035521` |
| **Scaffold Off-Target (`GPR35`)** | Core of nM hGPR35 agonists; species selectivity mismatch in rodent models. | **MEDIUM** | `PMID: 23713606`, `PMID: 23888932` |
| **Cardiovascular / CNS Safety Panel** | Clean `AC50 > 30 µM` across 27 targets incl. hERG (`KCNH2`), MAO-A, GPCRs, transporters. | **LOW** | `CHEMBL5291828`, `CHEMBL5291721` (`PMID: 37468498`) |
| **Regulatory / CMC (`NDEA`, Withdrawn)** | `CAMPEL 200 mg` delisted 2002 / discontinued 2007 / AMM archived 2011; diethylamine salt carries theoretical NDEA risk (`26.5 ng/day` AI). | **MEDIUM** | ANSM (`sante.fr`); `CAS 23915-80-2`; EMA/FDA NDEA AI |
| **DILI / Acyl Glucuronide** | No clinical DILI signal; theoretical C2-acyl glucuronide risk at `0.87 g/day` chronic free-acid load. | **LOW–MED** | No LiverTox entry; structural alert |

---

## 6. Final Verdict & Minimal Kill-Gate Recommendation

**Verdict: `DOWNGRADE_RISK`.** De-prioritize chromocarb (`nnmt_BROAD_01092`) from `tier_d_uncertain_resolution` relative to neutral/cell-penetrant validated NNMT inhibitors (e.g., `JBSNF-000088`, `PMID: 29483571`). Its `-9.063 kcal/mol` docking score is strongly undermined by the `pKa < 2.0` protonation penalty / `Asp197` electrostatic mismatch, cytosolic exclusion, unquantified human PK, archived clinical status, and newly identified `OATP1B1/1B3` + `CK2` flags.

**Optional low-cost kill-gate (before permanent archival):** (1) Re-dock **deprotonated** `-COO-` chromocarb with explicit pH 7.4 electrostatics; (2) run a cell-free **hNNMT enzymatic `IC50` curve** (up to `200 µM`, pH 7.4, positive control `JBSNF-000088`) using **Na+ salt** (not diethylamine). Terminate immediately if `IC50 > 20 µM`; only if `IC50 ≤ 10 µM` proceed to **OATP1B1/1B3 radiolabeled-substrate `IC50`/uptake**, **CK2 orthogonal kinase**, and **hGPR35** counter-screens.