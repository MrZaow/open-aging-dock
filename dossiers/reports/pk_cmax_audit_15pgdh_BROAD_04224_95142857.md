<!-- task_key=pk_cmax_audit:15pgdh_BROAD_04224 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-pro) -->

# Clinical PK & Target-Engagement Audit: Talniflumate (`15pgdh_BROAD_04224`)

**Verdict: `PK_LOW_EXPOSURE`** *(compounded by prodrug hydrolysis, COX-1/2 PGE₂ antagonism, UGT1A9 DDI liability, and elderly NSAID toxicity)*

## 1. Executive Summary & Identity

**Talniflumate** (`BROAD_04224`; `CHEMBL1081506`; DrugBank `DB09295`; PubChem `CID:48229`; CAS `66898-62-2`; MW `414.34`; ALogP `4.87`; TPSA `77.52 Å²`; HBD `1`, HBA `6`) is a phthalidyl ester prodrug of the fenamate NSAID **niflumic acid** (`CHEMBL63323`; `DB04552`; MW `282.22`; ALogP `3.54`; TPSA `62.22 Å²`; HBD `2`, HBA `3`). Its consensus docking score of **-10.115 kcal/mol** against human **15-PGDH (`HPGD`; `UniProt:P15428`; `CHEMBL1293255`)** applies to the *intact ester prodrug* rather than its circulating metabolite.

Talniflumate fails translational PK reachability across three axes:
1. **Prodrug collapse:** Oral talniflumate is rapidly hydrolyzed by esterases to niflumic acid—the sole analyte measured in human bioequivalence and food-effect PK trials (`PMID:27879193`, `PMID:18607579`, `PMID:19010744`). Intact parent exposure is negligible.
2. **Ultra-low unbound `Cmax`:** Standard `370 mg` fasted talniflumate (`252.0 mg` NFA eq) yields total niflumic acid `Cmax = 286.8 ng/mL` (`1.02 µM`; `PMID:27879193`). At high albumin binding (`>98–99%`, `fu = 0.01–0.02`), `Cmax,u` is **`10.2–20.3 nM`** (rising to **`41.1–82.1 nM`** at `740 mg` with a high-fat meal, `PMID:18607579`)—**706–5,707× below** the reported `58 µM` human 15-PGDH IC₅₀ (BRENDA citing `PMID:12468268`).
3. **Escalation blockers:** Direct oral niflumic acid inhibits COX-1/2 (`IC50 = 1,064 / 918 nM`), suppressing **PGE₂**—directly opposing pro-regenerative 15-PGDH inhibition (`PMID:33303683`)—while potently inhibiting **UGT1A9** (`Ki = 0.10–0.40 µM`, `PMID:21245288`) and conferring chronic NSAID GI/renal/CV toxicity.

**Regulatory status & dosing:** **Not FDA- or EMA-approved** (no US DailyMed label/EPAR). Genaera/CFFT Phase 2 cystic fibrosis development (`Lomucin`/`MSI-1995`) was discontinued for **futility** in July 2007 (no safety signal). Launched in **South Korea (MFDS)** and **Argentina (ANMAT)** as `Somalgen®`/`Flumagen®` `370 mg` tablets for RA/OA/pain: standard adult dose **`370 mg PO TID` (`1,110 mg/day`)**; severe cases up to **`740 mg TID` (`2,220 mg/day`)**, recommended postprandially (`PMID:18607579`). Comparator French ANSM SmPC (RCP) exists for direct niflumic acid (`Nifluril 250 mg` capsule).

---

## 2. Human Pharmacokinetic Parameter Table

| Parameter | Oral Talniflumate (Analyte = Niflumic Acid) | Direct Oral Niflumic Acid (`Nifluril` / Lit.) | Source / Caveat |
| :--- | :--- | :--- | :--- |
| **MW & Dose Eq.** | `414.34`; `370 mg` = `252.0 mg` NFA eq; `740 mg` = `504.0 mg` eq | `282.22 g/mol` | `CHEMBL1081506`, `CHEMBL63323` |
| **Adult Regimen** | `370 mg PO TID` (`1,110 mg/d`); max `740 mg TID` | `250 mg PO` capsule | MFDS (`Somalgen®`), ANSM RCP |
| **Bioavailability (`%F`)** | **No IV data.** Indirect `AUC_obs × CL / Dose_eq` (`CL = 2.7 L/h`): **`~1.2%` fasted** (`370 mg`); **`~3.1%` est. high-fat fed** (`740 mg`, assuming fasted `AUC` ≈ `370 mg` plateau) | Relative oral availability **est. `~100%`** (capsule vs suspension; no IV arm) | `PMID:27879193`, `PMID:18607579`, `PMID:6852999`, `PMID:21327911` |
| **Parent Prodrug in Plasma** | Rapid esterase hydrolysis; routine PK quantifies NFA (`1–1,000 ng/mL` range; HPLC LLOQ `100 ng/mL` parent) | N/A | `PMID:19359802`, `PMID:19010744`, `PMID:15470687` |
| **Food & pH Effect** | **`740 mg`:** low-fat meal `Cmax` **`4.0×`**, `AUCinf` **`4×`**; high-fat meal `Cmax` **`5.2×`**, `AUCinf` **`5×`**. `1 g Mg(OH)₂`: `Cmax` **`2.0×`**, `AUCinf` **`1.9×`**, rate **`2.8×`**. Dissolution without surfactant = **`0%`** (pH 1.2–6.8); +2% Tween 80 = `54%` (pH 4), `15%` (pH 1.2), `0.5%` (pH 6). | Food/antacids delay absorption and reduce `Cmax` | `PMID:18607579`, `PMID:21327911`, ANSM RCP |
| **`Cmax,total` (`370 mg` fasted)** | **`286.8 ± 193 µg/L`** (`Somalgen®`), **`290.7 ± 199 µg/L`** (`Flumagen®`) = **`1.02–1.03 µM`** | Therapeutic ref: `2–35 mg/L` (`7.1–124 µM`) | `PMID:27879193`; Schulz/TIAFT ref |
| **`Cmax,total` (`740 mg` fasted/fed)** | Fasted **`224 ± 193 ng/mL`** (`0.79 µM`, `Tmax ~2.7 h`); low-fat **`886 ± 417 ng/mL`** (`3.14 µM`, `1.8 h`); high-fat **`1,159 ± 508 ng/mL`** (`4.11 µM`, `2.2 h`) | — | `PMID:18607579` |
| **`AUClast` (`370 mg` fasted)** | **`1,151 ± 577 µg·h/L`** (`Somalgen®`), **`1,154 ± 643 µg·h/L`** (`Flumagen®`; 0–15 h) | Theoretical `250 mg / CL` = `92,593 µg·h/L` | `PMID:27879193`, `PMID:6852999` |
| **`t1/2` / `Vd` / `CL`** | NFA `t1/2` **`~4.3–5.0 h`** (Korean BE summaries); apparent `Vd/F`, `CL/F` inflated by low `%F` | `t1/2` **`~2 h`** (Houin) / **`4–6 h`** (RCP); `Vd` **`0.12 L/kg`** (`8.4 L`/70 kg); `CL` **`45 mL/min`** (`2.7 L/h`) | `PMID:6852999` (`0.693×8.4/2.7 = 2.16 h`), ANSM RCP, MFDS |
| **Protein Binding (`fu`)** | **`>98–99%`** HSA Site I (subdomains Ia/Ib, 1:3; **`fu = 0.01–0.02`**). Label floor: `>90%` (`fu ≤ 0.10`). | Same (`>90%` RCP / `DB04552`; `>99%` HSA lit.) | `PMID:17377783`, ANSM RCP, `DB04552` |
| **Metabolism & Transporters** | Esterase cleavage → NFA; `CYP2C9` `rs17847036` & `ABCA4` `rs11165069` tied to `Cmax`; `SLC1A6` `rs12461006` tied to `AUCinf`. | Inactive `4-OH`/`5-OH-NFA`; `UGT1A8` substrate; **`UGT1A9` `Ki = 0.10–0.40 µM`**; `UGT1A1` `Ki = 14–18 µM` (`IC50 = 13–53 µM`); `UGT2B15` `Ki = 62 µM`; `OATP1B1` (`79.6%`) & `OATP1B3` (`83.7%`) inh.; `CYP1A2` `5.0 µM`, `CYP3A4` `7.9 µM`, `CYP2C9` `31.6 µM`. | `PMID:32095470`, `PMID:21245288`, ANSM RCP, `CHEMBL63323` |
| **BBB / Tissue** | **No human CSF or `Kp,uu,brain` data.** Parent ester cleaved pre-systemically. | Qualitative modest BBB crossing (lipophilic fenamate); synovial fluid penetration; breast milk **`~1%`**. | ANSM RCP; class PK |

*Reconciliation note:* `PMID:19010744` optimized LC-MS over `1–1,000 ng/mL` specifically for talniflumate PK, confirming total NFA sits ~15–30× lower after talniflumate than direct NFA (`2–35 mg/L`)—consistent with poor surfactant/pH dissolution (`PMID:21327911`). Inter-study caveats preclude treating `F_implied` as a direct IV-vs-PO `%F`.

---

## 3. Free Concentration Math (`Cmax,u = Cmax,total × fu`) & Target Engagement

`Cmax,total (nM) = [Cmax (ng/mL) / 282.22] × 1,000`; `Cmax,u = Cmax,total × fu`. Primary: `fu = 0.01–0.02` (`98–99%` bound). Ceiling sensitivity: `fu = 0.10` (`>90%` RCP floor).

| Regimen | `Cmax,total` (`ng/mL` / `nM`) | `fu` | `Cmax,u` (`nM`) | vs `100 nM` | vs `1 µM` | vs `10 µM` | vs `58 µM` (15-PGDH*) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Talni `370 mg` fasted** | `286.8` / `1,016` | `0.01` | **`10.2`** | `0.102×` | `0.0102×` | `0.00102×` | `0.00018×` (`5,707×` low) |
| **Talni `370 mg` fasted** | `286.8` / `1,016` | `0.02` | **`20.3`** | `0.203×` | `0.0203×` | `0.00203×` | `0.00035×` (`2,854×` low) |
| *Ceiling (`fu` floor)* | `286.8` / `1,016` | *`0.10`* | *`101.6`* | *`1.02×`* | *`0.102×`* | *`0.0102×`* | *`0.00175×` (`571×` low)* |
| **Talni `740 mg` fasted** | `224.0` / `794` | `0.01–0.02` | **`7.9–15.9`** | `0.079–0.159×` | `0.008–0.016×` | `0.0008–0.0016×` | `0.00014–0.00027×` |
| **Talni `740 mg` low-fat** | `886.0` / `3,139` | `0.01–0.02` | **`31.4–62.8`** | `0.314–0.628×` | `0.031–0.063×` | `0.0031–0.0063×` | `0.00054–0.00108×` |
| **Talni `740 mg` high-fat** | `1,159` / `4,107` | `0.01` | **`41.1`** | `0.411×` | `0.0411×` | `0.00411×` | `0.00071×` (`1,412×` low) |
| **Talni `740 mg` high-fat** | `1,159` / `4,107` | `0.02` | **`82.1`** | `0.821×` | `0.0821×` | `0.00821×` | `0.00142×` (`706×` low) |
| *Ceiling (`fu` floor)* | `1,159` / `4,107` | *`0.10`* | *`410.7`* | *`4.11×`* | *`0.411×`* | *`0.0411×`* | *`0.00708×` (`141×` low)* |
| *Direct NFA (`35 mg/L`)* | `35,000` / `124,017` | `0.01–0.02` | `1,240–2,480` | `12.4–24.8×` | `1.24–2.48×` | `0.124–0.248×` | `0.021–0.043×` (`23–47×` low) |

*\*Empirical 15-PGDH potency:* Zero `CHEMBL1293255` entries exist for `CHEMBL1081506` or `CHEMBL63323`. BRENDA lists niflumic acid `IC50 ≈ 58 µM` (`0.058 mM`), citing Cho & Tai (2002, `PMID:12468268`; abstract notes broad NSAID inhibition without printing niflumic acid verbatim). By contrast, Clish et al. (2001, `PMID:11688989`) reported tested NSAIDs did *not* significantly inhibit recombinant 15-PGDH, while niflumic acid inhibited **PTGR1** (`PG-LXR/LTB4DH`) by `80%`. Modern `CHEMBL1293255` probes hit **`0.05–0.22 nM`** (`ACS Med Chem Lett` 2025; cf. `PMID:21072165`).

**Off-target liability vs exposure:** At `740 mg` high-fat fed (`Cmax,u = 41–82 nM`), **`Cmax,u / UGT1A9 Ki` (`100–400 nM`, `PMID:21245288`) = `0.10–0.82×`**, flagging clinical **UGT1A9 DDI risk** (propofol, acetaminophen, mycophenolic acid, ecopipam). Direct NFA (`10–35 mg/L`; `Cmax,u = 354–2,480 nM`) saturates **COX-2 (`CHEMBL230` `IC50 = 918 nM`; `AC50 = 9.4 µM`)** and **COX-1 (`CHEMBL221` `IC50 = 1,064 nM`)**, depleting PGE₂ against 15-PGDH's therapeutic axis (`PMID:33303683`). Intact talniflumate is COX-inactive (`AC50 > 30 µM`; `PDE4D AC50 = 5.2 µM`, `CHEMBL288`).

---

## 4. ClinicalTrials.gov & Translational Context

* **`NCT06777537`** *(Phase 4, `NOT_YET_RECRUITING`, n=200, Shandong Univ.)*: Neoadjuvant chemo ± talniflumate in breast cancer (5-year DFS; COX/CaCC/VEGF/GCNT3 rationale, cf. PDAC synergy `PMID:37996891`).
* **`NCT02384928`** *(Phase NA, `COMPLETED`)*: Sciatica/lumbar disc herniation; conventional NSAID comparator vs Shinbaro pharmacopuncture.
* **`NCT05761015`** *(Phase 4, `RECRUITING`)*: Intermittent NSAID use in knee/hip OA rehab (matched on niflumic acid).
* **Aging/sarcopenia gap:** **Zero** trials test talniflumate or niflumic acid for aging, longevity, frailty, or sarcopenia. Preclinical CNS claims (`PMID:36873178` ASCT2/NLRP3; `PMID:36591642` GluN1-GluN2B `61.49 nM`) lack human `Kp,uu` validation.

---

## 5. Verdict: `PK_LOW_EXPOSURE`

At clinical (`370 mg` fasted) and supratherapeutic high-fat fed (`740 mg`) oral dosing, unbound active niflumic acid `Cmax,u` (`10–82 nM`, `fu = 0.01–0.02`) stays **below `100 nM`**, misses `1 µM` by `12–98×`, `10 µM` by `122–984×`, and `58 µM` human 15-PGDH IC₅₀ by **`706–5,707×`**—disqualifying both `PK_REACHABLE_CHRONIC` and `PK_PULSE_ONLY`, while intact docked talniflumate is eliminated by esterase hydrolysis and short `t1/2` (`~2–5 h`) prevents flat exposure. `PK_SAFETY_BLOCK` is not primary because talniflumate is a marketed analgesic whose Phase 2 CF trial ended for *futility without safety stops*; however, **dose escalation is contraindicated** in aged cohorts by **COX-1/2 PGE₂ antagonism**, **UGT1A9 DDI risk**, and chronic NSAID toxicity (GI ulceration `PMID:37529187`, renal/CV events, anaphylaxis `PMID:40263639`, acyl glucuronide risk). **Recommendation:** Deprioritize `15pgdh_BROAD_04224`; prioritize COX-sparing nanomolar direct 15-PGDH scaffolds (`CHEMBL1293255` series).