<!-- task_key=deep_red_team:nlrp3_BROAD_02316:r3 | type=deep_red_team | verdict=PATENT_BLOCK | by=@MrZaow (gemini-pro) -->

# Tier 6 Deep Red-Team Audit — ITI-214 / Lenrispodun (`nlrp3_BROAD_02316`, r3)

**Verdict: `PATENT_BLOCK`** *(concurrent `DOWNGRADE_RISK` pharmacology/PK/selectivity flags)*

- **Identity:** Lenrispodun / ITI-214 (`CHEMBL3769414`, Ph2); phosphate `CHEMBL3770459` (Ph1); CAS `1160521-50-5`; InChIKey `BBIPVJCGIASXJB-PKTZIBPZSA-N`; exact SMILES match (`C29H26FN7O`, MW `507.57`). Owned by **Intra-Cellular Therapies / Johnson & Johnson** (acquired Apr 2025).
- **Target & In Silico:** NLRP3 (`CHEMBL1741208`), NACHT/MCC950 pocket (`ALA227/228, PHE410, ILE411, LEU413, ARG578, GLN624, GLU629, MET661, ASP662`; PDB `7PZC`/`7ALV`). Dock `-10.89 kcal/mol`, MD `STABLE_BINDER` (`1.192 A`, `-50.14 kcal/mol`), max Tanimoto `0.1863`, QED `0.3823`.
- **Pre-fetch Erratum:** PubChem returned HTTP 429 (pre-fetch & follow-up); prior claim *"0/17 PubChem promiscuity"* could **not** be re-verified. Notably, **ChEMBL `CHEMBL3769414` has 17 rows**, including **2 off-target hits**: PDE4A `Ki=62 nM` and GSK3β DSF `ΔTm=+2.76 °C` (`+3.99 °C` phosphate).

## 1. Executive Decision

1. **Primary `PATENT_BLOCK`:** Active verbatim composition-of-matter claims cover ITI-214 free base (**`US8273751B2`**, adj. exp **`2029-01-23`**; **`EP2240490B1`**, exp **`2028-12-06`**), layered with active salt/crystal patents through **`2033–2042`** (incl. **`US12435093B2`**, issued **`2025-10-07`**, exp **`2042-10-10`**) and PDE1i inflammation patent **`US12364695B2`** (exp **`2041-10-27`**). Commercial NLRP3/aging repurposing requires a **J&J license**; NDA approval from completed Ph2 PD trial `NCT05766813` would add up to 5 yr PTE + NCE exclusivity.
2. **Secondary `DOWNGRADE_RISK`:** Zero direct NLRP3 bioactivity (`0/2,478` ChEMBL `CHEMBL1741208` hits across **52 analogs `>=0.50` Tanimoto**; 7 EuropePMC mentions are review/background only). Primary PDE1 potency (`Ki=0.033–0.058 nM`) causes **18.5% (5/27) hypotension/orthostasis** in HFrEF (`PMID:34461742`) and confounds anti-inflammatory aging readouts via cAMP/cGMP→SIRT1/CREB (`PMID:31770590`, `PMID:34312235`, `PMID:34099502`).

## 2. Patent / FTO Audit (Google Patents Verified)

| Patent | Scope (Assignee: Intra-Cellular ± Takeda) | Status | Filed / Issued | Exp. Date | NLRP3? | FTO Impact |
| :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| `US8273750B2` | Earlier PDE1i core (no 6-FP group) | Expired | 2006-06-06 / 2012-09-25 | 2026-06-06 | No | Cleared |
| `WO2009075784A1` | Parent PCT (`PCT/US2008/013411`, prio 2007-12-06) | Ceased | 2008-12-06 / 2009-06-18 | N/A | No | Parent of CoM |
| **`US8273751B2`** | **Claim 1: verbatim ITI-214 free base** (`US20100273754A1`) | **Active** | 2008-12-06 / 2012-09-25 | **2029-01-23** | No | **BLOCK (US CoM)** |
| **`EP2240490B1`** | 6-FP fused core (EU CoM) | **Active** | 2008-12-06 / 2013-09-04 | **2028-12-06** | No | **BLOCK (EU CoM)** |
| `US8829008B2` | Method: PD, CIAS, cognitive impairment | **Active** | 2012-06-01 / 2014-09-09 | 2028-12-06 | No | Blocks CNS/PD |
| **`US9469647B2`** | Acid addition salts (fumarate, HCl, etc.) | **Active** | 2013-06-21 / 2016-10-18 | **2033-06-21** | No | **BLOCK (salts)** |
| **`EP2863918B1`** | Salt crystals of PDE1i (EU) | **Active** | 2013-06-21 / 2019-12-25 | **2033-06-21** | No | **BLOCK (EU salts)** |
| **`US9630971B2`** | Free base crystals (`WO2014205354A2`) | **Active** | 2014-06-20 / 2017-04-25 | **2034-06-20** | No | **BLOCK (crystal)** |
| `US10285992B2` | PDE1i + NEP inhibitor CV/HF combos | **Active** | 2015-08-06 / 2019-05-14 | 2035-08-06 | No | Blocks HF combo |
| **`US12364695B2`** | Post-coronavirus inflammatory disease (PDE1i) | **Active** | 2021-06-02 / 2025-07-22 | **2041-10-27** | No | Inflam. overlap |
| **`US12435093B2`** | **Free base crystals of Compound A** | **Active** | 2021-05-06 / 2025-10-07 | **2042-10-10** | No | **BLOCK (2025 crystal)** |

*No inspected family claims NLRP3/inflammasome, yet a new method-of-use filing confers zero FTO while CoM and polymorph claims run to 2029–2042.*

## 3. ChEMBL Close-Analog SAR (`>=0.70` Tanimoto) & Off-Target Flags

31 analogs at `>=0.70` Tanimoto (295 records, chiefly `CHEMBL3769405` = `PMID:26789933`); **0/2,478 NLRP3 hits** at `>=0.50` (52 analogs).

| ChEMBL ID | Sim% | Diff vs ITI-214 | PDE1 Ki (nM)* | PDE4A Ki (nM) | Ratio | HLM CL (mL/min/kg) | Flag |
| :--- | :---: | :--- | :---: | :---: | :---: | :---: | :--- |
| **`CHEMBL3769414`** | 100 | Free base `(6aR,9aS)` | 0.15 | **62** | 413× | **107** | GSK3β `+2.76 °C` |
| **`CHEMBL3770459`** | 100 | Phosphate (Ph1) | 0.058 | 160 | 2,759× | **78** | GSK3β `+3.99 °C`; BRPF1 `-3.07 °C` |
| **`CHEMBL3770759`** | 100 | **`(6aS,9aR)` enantiomer** | **5.4** | 8,400 | 1,556× | 51 | **PDE1-weak control probe** |
| `CHEMBL3769961` | 77.6 | 4-F-pyrid-2-yl | 0.062 | 330 | 5,323× | 218 | Extreme HLM CL |
| `CHEMBL3769620` | 78.7 | 5-F-pyrid-2-yl | 0.074 | 500 | 6,757× | 125 | High HLM CL |
| `CHEMBL3769932` | 73.1 | 3-F-pyrid-2-yl | 0.073 | 200 | 2,740× | **276** | Severe HLM CL |
| `CHEMBL3769817` | 79.5 | Des-fluoro pyridine | 0.085 | 240 | 2,824× | 189 | 6-F reduces CL |
| `CHEMBL3770585` | 70.7 | `SO2Me` for 6-FP | 0.49 | **65** | 133× | — | No 2-FP; lower sel. |
| `CHEMBL3770947` | 88.9 | 4-pyridyl for PhNH | 31 | 370 | **12×** | — | Sel. collapse |
| `CHEMBL3771357` | 73.3 | `NMe2` for PhNH | 120 | 1,100 | **9.2×** | — | Weak & unselective |
| `CHEMBL3769461` | 73.0 | `CF3` for 6-FP | 0.88 | 930 | 1,057× | 139 | No 2-FP alert |

*\*Bovine brain PDE1 (`CHEMBL612545`). Recombinant hPDE1A/1B/1C `Ki = 0.033 / 0.38 / 0.035 nM` (`PMID:27342643`, `PMC4980415`); PDE2A/3B/5A/7B/8A/9A/10A/11A `Ki = 18,000 / 3,100 / 630 / 360 / 3,000 / 17,000 / 1,800 / 1,300 nM` (`CHEMBL3770459`); nearest PDE off-target PDE4D `Ki ≈ 33 nM` (~1,000×).*

- **GSK3β (`CHEMBL262`) DSF Hit:** Reproducible thermal stabilization in two EUbOPEN screens (`CHEMBL5065589`, M26–R383, ~`20 µM`): `+2.76 °C` (`CHEMBL5724796`, 2024) and `+3.99 °C` (`CHEMBL5308504`, 2023; `BRPF1/CHEMBL3132741` `-3.07 °C`). Biochemical GSK3β `IC50` is mandatory because GSK3β modulates NF-κB/CREB/tau/inflammasome priming. HDAC6 (`CHEMBL1865`) is inactive (`-2.8%/-4.7%`, `CHEMBL4808148`).
- **70-Target Panel (`PMC4980415`, `10 µM` = `303,030×` PDE1A Ki):** 4 hits >50%: Na⁺ site 2 (`88.4%`), L-type Ca²⁺ DHP (`73.3%`), NK3 (`64.7%`), DAT (`58.7%`); **hERG (`I_Kr`) = `35.1%` at `10 µM`**.
- **Alerts & Assay Risk:** ChEMBL flags **Dundee Alert 57** & **MLSMR Alert 1063** (`2-halopyridine`: potential SNAr/GSH-trapping/defluorination) plus aniline-like `3-PhNH` (CYP bioactivation check). **2 Ro5 violations** (`MW 507.57`, `ALogP 5.06`), **`LogD7.4 4.41`**, PBS sol. **`22 µM` (`11.2 µg/mL`)**, **GSK 4/400 fail** (TPSA `78.65`, HBA `7`, HBD `1`, 4 ArRings) → colloidal aggregation & fluorescence-quenching risk `>=10 µM` (need detergent + DLS).

## 4. Clinical PK, `Cmax,u` Math & Safety Matrix

**Clinical Trials (all `hasResults=False`):** `NCT01900522` (Ph1 schizophrenia, Takeda, `TERMINATED` — business decision, no safety concern); `NCT03257046` (Ph1/2 PD, n=40, 1–90 mg QD×7d, completed 2018-09-28); `NCT03489772` (Ph1 fMRI, n=26, 1/10 mg SD, `PMID:35488084`: IFG `d=0.63` @ 1 mg vs `0.07` @ 10 mg, TEAEs 2/2/3 vs PBO); `NCT03387215` (Ph1/2 HFrEF, n=36, 10/30/90 mg SD [75–150 mg arm], `PMID:34461742`/`PMC8458252`: **`Tmax=0.75–1.1 h`**, **`t1/2≈22 h`** [2–3% left Day 5; `0.5^(120/22)=2.28%`], **`1.88×` QD accumulation**, SBP `-3 to -8 mmHg`, HR `+5 to +9 bpm`, CO `+31%` @ 30 mg, SVR `-564 dynes·s/cm^5`, **5/27 [18.5%] hypotension/orthostasis**, **no QTc prolongation** [10/30/90 mg: `+1±9 / -4±18 / -4±24 ms`]); `NCT05766813` (Ph2 PD, n=79, 30 mg QD, completed `2025-11-04`, no public readout).

**Preclinical PK (`CHEMBL3769405`):** Rat 9.75 mg/kg PO: `Cmax=252 ng/mL (496.5 nM)`, `t1/2=1.5 h`, `AUC=802 ng·h/mL`, `F=28%`, `CL_iv=55 mL/min/kg`, `Vss=6.83 L/kg` (HED `~110 mg/70 kg`). Mouse 10 mg/kg PO: plasma `Cmax=965.4 nM (490 ng/mL)`, brain `Cmax=762.5 nM (387 ng/mL)`, `AUC_b/p=0.71` (`588/826`). *Aging mouse:* `Ercc1^Δ/-` study (`PMID:34099502`) used `100 mg/kg/d` PO (HED **`~569 mg/d`**, **6–19× clinical**).

**Estimated Human Unbound `Cmax,u`** *(total `Cmax` & `f_u,p` **undisclosed**; `1 ng/mL=1.970 nM`; `fu=0.01–0.10` reflects `LogD7.4=4.41`)*:

| Assumed `Cmax` | `f_u,p` | `Cmax,u` (nM) | /PDE1A (`0.033`) | /PDE4D (`33`) | /MCC950 (`8`)* | /NLRP3 (`1 µM`) | /hERG (`>10 µM`) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 100 nM | 0.01 | **1.0** | 30× | 0.03× | 0.12× | 0.001× | <0.0001× |
| 300 nM | 0.03 | **9.0** | 273× | 0.27× | 1.12× | 0.009× | <0.0009× |
| 300 nM | 0.10 | **30.0** | 909× | **0.91×** | 3.75× | 0.030× | <0.003× |
| 1,000 nM | 0.03 | **30.0** | 909× | **0.91×** | 3.75× | 0.030× | <0.003× |
| 1,000 nM | 0.10 | **100.0** | 3,030× | **3.03×** | 12.5× | 0.100× | <0.010× |

*\*Coll et al. 2015 (`PMID:25686105`) MCC950 macrophage NLRP3 `IC50=7.5–8.1 nM`. Even matching MCC950 requires `Cmax,u=10–30 nM`, pushing into PDE1 hypotension (`>=30–90 mg`, `1.88×` QD) and PDE4D/A (`33–62 nM`). At realistic `0.5–10 µM` hit affinity, direct NLRP3 occupancy is unreachable. **Chronic daily NLRP3 dosing is NOT feasible** without stripping PDE1 activity.*

## 5. Consolidated FTO & Liability Table

| Domain | Risk | Key Anchor | Required Gate |
| :--- | :---: | :--- | :--- |
| **Patent / FTO** | **CRITICAL** | `US8273751B2` (`2029`), `EP2240490B1` (`2028`), `US9469647B2`/`US9630971B2`/`US12435093B2` (`2033–2042`), J&J | License from J&J or scaffold-hop |
| **NLRP3 Potency** | **HIGH GAP** | 0 measured IC50; 0/2,478 ChEMBL hits (`>=0.50` sim); Tanimoto `0.1863` | SPR/ITC + CETSA + detergent ATPase |
| **PDE1 Confounding** | **HIGH** | PDE1A `0.033 nM`; 18.5% HFrEF hypotension; cAMP→SIRT1 (`PMID:34312235`) | Compare vs `CHEMBL3770759` & PDE1-KO |
| **PK / `Cmax,u` / DDI** | **HIGH GAP** | `Cmax`, `AUC`, `f_u,p`, CYP3A4 undisclosed; HLM CL `78–107` vs `t1/2=22 h` | Measure `f_u,p`, CYP3A4/TDI, QD PK |
| **Off-Targets** | **MODERATE** | GSK3β DSF `+2.76/+3.99 °C`; PDE4D `~33`/4A `62 nM`; Na⁺/Ca²⁺/NK3/DAT >50% @ `10 µM` | GSK3β & PDE4D IC50; Na_v/Ca_v patch |
| **QT / hERG** | **LOW–MOD** | hERG 35.1% @ `10 µM` (`PMC4980415`); null QTc SD (`PMID:34461742`) | Patch-clamp hERG; chronic ECG |
| **AMES / DILI** | **UNVERIFIED** | 2-FP alerts + PhNH; no public Ames/MNT/DILI/LFTs | Ames, MNT, GSH-trap, hepatocyte DILI |
| **Physchem / Agg.** | **MODERATE** | 2 Ro5 viol., `LogD7.4 4.41`, sol. `22 µM`, GSK 4/400 fail | 0.01% Triton X-100 + DLS control |

**Bottom Line:** Assign **`PATENT_BLOCK`**. Retain strictly as a tool compound if detergent-controlled biophysical assays plus `CHEMBL3770759` and GSK3β counter-screens demonstrate `<50 nM` direct, PDE1-independent NLRP3 binding.