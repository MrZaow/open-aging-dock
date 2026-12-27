<!-- task_key=pk_cmax_audit:ephx2_CHEMBL6068020 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-pro) -->

# Clinical Pharmacokinetics & Repurposing Audit: Linustedastat (OG-6219 / FOR-6219) for Soluble Epoxide Hydrolase (sEH / EPHX2)

**Verdict: `PK_SAFETY_BLOCK`** *(also fails pure exposure thresholds: `PK_LOW_EXPOSURE` across 100 nM–10 uM)*

## 1. Executive Summary & Candidate Context

| Attribute | Verified Value | Source |
| :--- | :--- | :--- |
| **INN / Dev Codes** | Linustedastat / `OG-6219`, `FOR-6219` | ChEMBL `CHEMBL6068020`; PubChem `CID 171390018` |
| **Identifiers** | CAS `2254299-48-2` · UNII `PP3PLL7GZY` · DrugBank `DB21729` · KEGG `D13078` · NCIt `C206932` | PubChem PUG-View; KEGG |
| **InChIKey / Formula / MW** | `RMMVCLGAUPAFAI-MLXDORPZSA-N` · `C26H29F2N3O2` · **453.53 g/mol** (exact 453.2228 Da) | ChEMBL; PubChem |
| **Physicochemical Profile** | XLogP3 `4.7` (PubChem) / ALogP `5.69` (ChEMBL, 1 Ro5 viol.) · TPSA `74.6 Å²` · HBD `2` · HBA `4` (ChEMBL) / `6` (PubChem) · RotB `4` · QED `0.46` | ChEMBL; PubChem |
| **Canonical Target** | `HSD17B1` (17β-hydroxysteroid dehydrogenase type 1; E1 → E2) — **NOT `EPHX2`** | KEGG `D13078`; `PMID:42733850` |
| **Docking Target** | Soluble epoxide hydrolase (`EPHX2` / sEH; UniProt `P34913`; `CHEMBL2409`), consensus `-11.177 kcal/mol` (`STABLE_BINDER`) | Task dossier; ChEMBL |
| **Verified sEH/EPHX2 Data** | **0** ChEMBL bioactivities; **0** EuropePMC publications linking linustedastat/OG-6219/FOR-6219 to `EPHX2`/sEH | ChEMBL; EuropePMC |
| **Clinical Status** | **Discontinued** after Phase 2a/b ELENA (`NCT05560646`) failed primary endpoint (July 2, 2025) | Organon FY2025 Form 10-K (filed 2026-02-24) |

**Regulatory label status:** No FDA, EMA, or DailyMed prescribing label exists because linustedastat is an unapproved, discontinued investigational drug (originally Forendo Pharma; acquired by Organon in December 2021). All clinical PK, ADME, and safety data below derive from primary public records: ClinicalTrials.gov `NCT05560646` (results posted 2026-05-08), its Study Protocol `Prot_000.pdf` (OG-6219-P001-06, dated 2024-02-16; numeric preclinical/PPB/hERG values redacted as CCI), the peer-reviewed ELENA report (`PMID:42733850` / `PMC13571635` / `doi:10.2147/ijwh.s622776`, including Revised Supplementary Material), Phase 1 registry records (`NCT03709420`, `NCT04686669`), and Organon SEC filings.

---

## 2. Human Dosing, Formulation, Bioavailability & ADME

- **Clinical dosing regimens (oral, investigational):**
  - `NCT03709420` (Phase 1, `n=87`, UK, 2018–2020, no posted results): SAD `2, 10, 25, 50, 100, 175 mg` (postmenopausal women); MAD `50 mg QD`, `75 mg BID`, `150 mg BID` (postmenopausal); Part III `10, 25, 75, 150 mg BID × 14 days` (premenopausal).
  - `NCT04686669` (Phase 1 relative BA/food effect, `n=12`, postmenopausal women, UK, 2020–2021, no posted results): single `150 mg` dose (`3×50 mg`) soft gelatin capsule (fasted) vs tablet (fasted) vs tablet (high-fat fed).
  - `NCT05560646` / ELENA (Phase 2a/b, `N=354` randomized / `353` treated, 11 countries, 2022–2025): **`50, 100, or 150 mg` IR oral tablets BID** × 3 menstrual cycles (~12 weeks), dosed **without regard to food**.
- **Absolute oral bioavailability (`%F`):** **Not publicly reported** (no human IV microdose/absolute BA study identified). Note ChEMBL `oral: False` is an annotation gap, as all human trials used oral formulations.
- **Relative bioavailability & food effect (`Prot_000.pdf`, p. 48):** Relative BA of the Phase 2 IR **tablet vs liquid/capsule** formulation showed **similar `AUC`** (`GMR ≈ 1`), with lower **`Cmax` (`GMR = 0.70`)**. No meaningful difference was observed between **fed (high-fat) and fasted** tablet dosing, so Phase 2 imposed no food restriction.
- **Metabolism, CYP/UGT & transporters (`Prot_000.pdf`, pp. 33, 35, 39–40; `PMID:42733850`):**
  - **Primary metabolic enzyme:** **`CYP3A4`** metabolizes **both** parent `OG-6219` and primary active metabolite **`FOR-1011`**.
  - **CYP inhibition / induction:** **No** reversible or time-dependent inhibition of CYP enzymes in vitro for either compound, but **both induce `CYP3A4` concentration-dependently** (consistent with reversible liver-weight increases in rat and cynomolgus monkey toxicology studies). Sensitive CYP3A4 substrates and moderate/strong CYP3A4 inhibitors/inducers were prohibited in `NCT05560646`.
  - **Transporters:** Both `OG-6219` and `FOR-1011` inhibit **`P-gp` and/or `BCRP`** in vitro; sensitive P-gp/BCRP substrates required ≥4 h separation.
  - **UGT / renal / biliary mass balance:** Not publicly disclosed.
  - **Key metabolites:**
    - **`FOR-1011`** (primary active metabolite): low-nM human `HSD17B1` potency comparable to parent (additive inhibition), **identified only in first-in-human studies** (human-dominant/disproportionate metabolite risk). Accumulates substantially (`Rac,AUC = 1.98–5.85×`) and reaches steady-state plasma levels exceeding parent at 100–150 mg BID. Putative in vivo conversion of the 17-oxime (`OG-6219`) to `FOR-1011` is proposed by Organon to release **hydroxylamine (`NH2OH`)** (`PMID:42733850`).
    - **`FOR-6287`** (secondary metabolite): less potent than `OG-6219` on `HSD17B1`; present in tox species.
- **Plasma protein binding (`fu`):** Exact numeric `fu` is **redacted as CCI** in `Prot_000.pdf` (pp. 35, 39), which explicitly states: *"Both compounds [`OG-6219` and `FOR-1011`] are however **highly bound to plasma proteins**, resulting in low free concentrations in vivo."* Given `XLogP3 = 4.7` / `ALogP = 5.69` on a neutral fluorinated steroidal scaffold, `fu` is conservatively evaluated across `0.005–0.02` (98–99.5% bound), with `0.05` (95% bound) as an upper-bound sensitivity check.

---

## 3. Clinical Pharmacokinetic Parameter Table (`NCT05560646`)

Molar conversion uses ChEMBL `MW = 453.53 g/mol` (`1 ng/mL = 2.2049 nM`). Intensive NCA subset sizes were small (`n=4` at 50 mg, `n=2` at 100 mg, `n=0` at 150 mg), so sparse population samples (`n=84–86` per arm at 1.5 h postdose and predose trough) provide essential corroboration.

| Parameter | 50 mg BID | 100 mg BID | 150 mg BID | Notes / Source |
| :--- | :--- | :--- | :--- | :--- |
| **Absolute `%F`** | NR | NR | NR | Tablet vs liq.: AUC ~1, Cmax GMR `0.70` (`Prot_000.pdf`) |
| **Food Effect** | None (clinically) | None (clinically) | None (clinically) | High-fat vs fasted tablet (`NCT04686669`, `Prot_000.pdf`) |
| **`Cmax`, C1D1 (NCA)** | `328.0 ± 187.8 ng/mL` (`723.2 nM`, `n=4`) | `344.5 ± 19.1 ng/mL` (`759.6 nM`, `n=2`) | ND (`n=0` NCA) | `NCT05560646` Outcome 24 |
| **`Cmax`, SS LH+7 (NCA)** | `227.0 ± 37.8 ng/mL` (`500.5 nM`, `n=4`) | `560.0 ± 76.4 ng/mL` (`1234.8 nM`, `n=2`) | ND (`n=0` NCA) | Steady state (7 d post-LH surge) |
| **Sparse 1.5 h, SS LH+7** | `220.5 ± 116.0 ng/mL` (`486.1 nM`, `n=84`) | `456.2 ± 231.5 ng/mL` (`1005.8 nM`, `n=86`) | **`727.6 ± 378.7 ng/mL` (`1604.4 nM`, `n=86`)** | Near `Tmax`; Outcome 23 (End C2: `698.5 ng/mL` at 150 mg) |
| **Trough (`C12h`), SS** | `41.5–46.2 ng/mL` (`91.4–102.0 nM`) | `96.4–154.7 ng/mL` (`212.5–341.2 nM`) | `134.7–159.4 ng/mL` (`297.0–351.5 nM`) | Predose range: LH+7, End C2, End C3 (`n=84–86`) |
| **`Tmax`, SS (median)** | `1.25 h` (`0.98–2.00`) | `2.01 h` (`1.50–2.52`) | NR (est. ~1.5–2.5 h) | Outcome 25 (C1D1: `2.0–2.49 h`) |
| **`AUCtau` (0–12 h), C1D1** | `1049.8 ± 480.1 h·ng/mL` | `1838.6 ± 339.7 h·ng/mL` | ND | Outcome 26 |
| **`AUCtau` (0–12 h), SS** | `1259.6 ± 459.8 h·ng/mL` (`2777 h·nM`) | `3554.1 ± 97.8 h·ng/mL` (`7836 h·nM`) | ND | `Rac(AUC)`: `1.20` (50 mg), `1.93` (100 mg) |
| **`CL/F` at SS (derived)** | `39.7 L/h` (`Dose/AUCtau`) | `28.1 L/h` (`Dose/AUCtau`) | ND | Derived from NCA means |
| **Est. effective `t1/2`** | `~4.4–4.6 h` (derived)* | `~4.7–6.7 h` (derived)* | `~4.6–4.8 h` (derived)* | *Monoexp. slope `C1.5h → C12h` (`Δt=10.5 h`); not NCA `t1/2` |
| **PPB (`fu`)** | Highly bound (`fu` CCI) | Highly bound (`fu` CCI) | Highly bound (`fu` CCI) | `Prot_000.pdf` pp. 35, 39; sensitivity `0.005–0.05` |
| **`FOR-1011` `Cmax`, SS** | `179.3 ± 63.6 ng/mL` (`n=4`) | `801.5 ± 276.5 ng/mL` (`n=2`) | `933.8 ± 540.3 ng/mL` (1.5 h, `n=86`) | `FOR-1011` `AUCtau` SS `Rac`: `1.98×` (50 mg), `5.85×` (100 mg) |
| **`FOR-1011` Trough, SS** | `90.6–95.4 ng/mL` | `245.4–322.0 ng/mL` | `367.9–429.4 ng/mL` | Exceeds parent trough by ~2.5–3× |

*Note on `FOR-1011`:* Exact structure/MW is not disclosed in `Prot_000.pdf`, so concentrations are reported strictly in verified `ng/mL`. Note also that high `Cmax`/sparse SDs (~50–60% CV) reflect substantial inter-individual variability typical of CYP3A4 substrates.

**BBB / CNS & tissue distribution:** No human CSF, brain PET, or preclinical `Kp,uu,brain` data are publicly reported. `Prot_000.pdf` notes distribution to **eutopic endometrium** (combined `OG-6219` + `FOR-1011` approached/exceeded ex vivo `IC90` in endometriotic tissue over 12 h; numbers redacted) and **minimal skin/eye distribution** in albino animals. Physicochemically, linustedastat is a neutral, lipophilic steroidal oxime (`TPSA 74.6 Å²`, `HBD 2`, `RotB 4`, favorable; but **`MW 453.5`, `XLogP3 4.7` / `ALogP 5.69`**, high lipophilicity). High plasma protein binding plus in vitro **P-gp/BCRP** interaction and poor aqueous/lipophilic balance strongly disfavor high free brain exposure (`Kp,uu,brain` expected low), though CNS entry cannot be quantitatively excluded without experimental `Kp,uu`. Routine C-SSRS monitoring in ELENA was FDA-requested due to chronic-pain/depression association (`Prot_000.pdf`, p. 36), not documented drug-induced CNS toxicity.

---

## 4. Free Exposure (`Cmax,u`) vs Target `IC50` (`EPHX2` / sEH)

Using `Cmax,u = Cmax,total × fu` (because exact `fu` is CCI, a high-PPB sensitivity band `fu = 0.005–0.05` is shown; `fu ≤ 0.01–0.02` is most probable for `ALogP 5.69` / protocol statement "highly bound"):

| Clinical Dose & Anchor | `Cmax,total` (nM / uM) | Assumed `fu` | `Cmax,u` (nM / uM) | `Cmax,u / 100 nM` | `Cmax,u / 1 uM` | `Cmax,u / 10 uM` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **50 mg BID SS NCA** (`227.0 ng/mL`) | `500.5 nM` (`0.501 uM`) | `0.01` | `5.01 nM` (`0.0050 uM`) | **0.050×** | **0.0050×** | **0.00050×** |
| **100 mg BID SS NCA** (`560.0 ng/mL`) | `1234.8 nM` (`1.235 uM`) | `0.005` | `6.17 nM` (`0.0062 uM`) | **0.062×** | **0.0062×** | **0.00062×** |
| **100 mg BID SS NCA** (`560.0 ng/mL`) | `1234.8 nM` (`1.235 uM`) | `0.01` | `12.35 nM` (`0.0123 uM`) | **0.123×** | **0.0123×** | **0.00123×** |
| **100 mg BID SS NCA** (`560.0 ng/mL`) | `1234.8 nM` (`1.235 uM`) | `0.02` | `24.70 nM` (`0.0247 uM`) | **0.247×** | **0.0247×** | **0.00247×** |
| **150 mg BID SS 1.5 h** (`727.6 ng/mL`) | `1604.4 nM` (`1.604 uM`) | `0.005` | `8.02 nM` (`0.0080 uM`) | **0.080×** | **0.0080×** | **0.00080×** |
| **150 mg BID SS 1.5 h** (`727.6 ng/mL`) | `1604.4 nM` (`1.604 uM`) | `0.01` | `16.04 nM` (`0.0160 uM`) | **0.160×** | **0.0160×** | **0.00160×** |
| **150 mg BID SS 1.5 h** (`727.6 ng/mL`) | `1604.4 nM` (`1.604 uM`) | `0.02` | `32.09 nM` (`0.0321 uM`) | **0.321×** | **0.0321×** | **0.00321×** |
| **150 mg BID SS 1.5 h** (`727.6 ng/mL`) | `1604.4 nM` (`1.604 uM`) | `0.05`* | `80.22 nM` (`0.0802 uM`) | **0.802×** | **0.0802×** | **0.00802×** |

*Even with a generous `fu = 0.05` (95% bound) and steady-state +1 SD (`1106.3 ng/mL = 2439.3 nM`), `Cmax,u` reaches `122.0 nM` (`1.22×` at `100 nM`, `0.12×` at `1 uM`, `0.012×` at `10 uM`). At steady-state **trough** (`150 mg BID`: `297–352 nM` total), `C12h,u` collapses to **`1.5–7.0 nM`** for `fu = 0.005–0.02` (`0.015–0.070×` of `100 nM`).* Thus, sustained `EPHX2` engagement at `IC50 ≥ 100 nM` is **not achievable** at tested clinical doses, and dose escalation is blocked by dose-dependent hematologic toxicity (Section 6).

---

## 5. ClinicalTrials.gov & Aging / Inflammation Relevance

| NCT ID | Phase / Design | Population (Age) | Enrollment / Status | Aging / Inflammation Relevance |
| :--- | :--- | :--- | :--- | :--- |
| `NCT03709420` | Ph1 SAD/MAD/FE (UK) | Post- & premenopausal women (18–65 y) | `n=87`, Completed (2020-11), no posted results | None (endometriosis PK/PD; HPG axis spared) |
| `NCT04686669` | Ph1 Rel. BA / Food Effect (UK) | Postmenopausal women (45–65 y) | `n=12`, Completed (2021-01), no posted results | None (formulation bridging) |
| `NCT05560646` (ELENA) | Ph2a/b DB-PC 50/100/150 mg BID (11 countries) | Premenopausal women w/ ERP (18–49 y) | `n=354` rand / `353` treated, Completed (2025-05), **results posted** | **Failed primary endpoint**: OPP change vs PBO `+0.34 (p=0.25)`, `+0.19 (p=0.53)`, `-0.25 (p=0.41)`. **0 longevity/aging/neuroinflammation/metabolic trials.** |

No EUCTR entries (`clinicaltrialsregister.eu`) were indexed under `FOR-6219`, `OG-6219`, or `linustedastat`. Although `EPHX2`/sEH inhibition targets inflammaging and neuroinflammation preclinically, **no clinical evidence** connects linustedastat to `EPHX2` or healthy aging.

---

## 6. Safety Liabilities & Verdict Rationale (`PK_SAFETY_BLOCK`)

Although overall TEAE rates in ELENA (`NCT05560646`, 12 weeks) appeared superficially mild (`51.1–55.1%` vs `51.1%` placebo; 1 unrelated SAE of abdominal pain at 50 mg; 0 deaths), **five disqualifying translational liabilities** strictly bar chronic/longevity repurposing and prevent dose escalation to overcome low `Cmax,u`:

1. **Dose-dependent methemoglobinemia & putative hydroxylamine toxicity (`PMID:42733850`, Supp. Table 4–5):** AESI methemoglobinemia rose from **0% (PBO, 50 mg)** to **1.1% (`1/88`, 100 mg)** and **5.6% (`5/89`, 150 mg BID)** (`6/353 = 1.7%` total; 4 MetHb >ULN, 4 SpMet >2%; **3.4% [`3/89`] discontinued at 150 mg** for methemoglobinemia; note CT.gov lab table codes `3/89` `Methaemoglobinaemia` + `1/89` `Blood methaemoglobin present`). Organon attributes this to putative **hydroxylamine (`NH2OH`)** liberated during conversion of the 17-oxime to `FOR-1011`, citing `PMID:3882333` — which documents **acute hemolysis/methemoglobinemia AND chronic non-mutagenic rodent carcinogenicity**.
2. **Dose-dependent subclinical hemolysis signal (only 12 weeks!):** Low hemoglobin/hematocrit rose `17.0%` (PBO) → `25.0%` (50 mg) → `26.1%` (100 mg) → **`34.8%` (`31/89`, 150 mg)**; low haptoglobin rose `0%` → `1.1%` → `4.5%` → **`10.1%` (`9/89`, 150 mg)**; elevated reticulocytes rose `0%` → `0%` → `0%` → **`2.2%` (`2/89`, 150 mg)**.
3. **Accumulating active human metabolite (`FOR-1011`):** `Rac,AUC = 5.85×` at 100 mg BID, steady-state levels exceed parent drug, retains potent `HSD17B1` activity (undesired anti-estrogenic intracrine effect in aging), inhibits hERG, and creates MIST/toxicology coverage concerns.
4. **Hepatic & cardiac signals:** **1 SUSAR of increased hepatic enzymes** (`PMID:42733850`), reversible liver-weight elevation in rats/monkeys (`Prot_000.pdf`), and **in vitro hERG inhibition** by both `OG-6219` and `FOR-1011` (IC50 redacted CCI; no QTcF >480 ms or ΔQTcF >60 ms in ELENA, though `1/88` at 50 mg, `1/89` at 150 mg, and `1/88` PBO discontinued for `ECG QT prolonged`).
5. **Major DDI burden & discontinued status:** Both parent and `FOR-1011` are `CYP3A4` substrates **and concentration-dependent `CYP3A4` inducers** plus `P-gp`/`BCRP` inhibitors — problematic in polymedicated older adults — with incomplete reproductive toxicology and formal program termination (Organon FY2025 10-K).

**Conclusion:** Assign **`PK_SAFETY_BLOCK`**. At maximum tested clinical exposure (`150 mg BID`), unbound `Cmax,u` (`~8–32 nM` for `fu = 0.005–0.02`) is already far below `100 nM–10 uM`, and dose escalation for chronic aging/sEH repurposing is blocked by dose-limiting methemoglobinemia, subclinical hemolysis, putative hydroxylamine carcinogenicity risk, `FOR-1011` accumulation, and DDI liabilities.

---

## 7. Verified References
- `NCT05560646` (ELENA Phase 2a/b results, posted 2026-05-08) & `Prot_000.pdf` (OG-6219-P001-06, 2024-02-16)
- `NCT03709420` (Phase 1 SAD/MAD/FE) & `NCT04686669` (Phase 1 relative BA/food effect)
- `PMID:42733850` / `PMC13571635` (`doi:10.2147/ijwh.s622776`): Arbelaez F et al., *Int J Womens Health*, 2026;18:504863 (+ Revised Supplementary Material)
- `PMID:3882333` (`doi:10.3109/10408448509023765`): Gross P & Smith RP, *CRC Crit Rev Toxicol*, 1985;14(1):87–99
- `PMID:43124150` (`doi:10.1021/acs.orglett.6c03795`): Naini SR et al., *Org Lett*, 2026 (stereoselective synthesis)
- `PMID:37188267` / `PMC10175629` (`doi:10.3389/fphar.2023.1155558`): Rižner TL & Romano A, *Front Pharmacol*, 2023
- `PMC12543845` (`doi:10.1210/jendso/bvaf149.1900`): Li Q et al., *J Endocr Soc*, 2025;9(Suppl 1)
- `doi:10.1007/s43032-023-01211-1`: Koskimies P et al., *Reprod Sci*, 2023;30(Suppl 1):206 (SRI 2023 F-042)
- Organon & Co. SEC Form 10-K FY2025 (CIK `0001821825`, accession `0001628280-26-011125`, filed 2026-02-24)
- ChEMBL `CHEMBL6068020` / `CHEMBL2409` (UniProt `P34913`); PubChem `CID 171390018`; KEGG `D13078`