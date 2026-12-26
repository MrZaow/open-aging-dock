<!-- task_key=pk_cmax_audit:nlrp3_BROAD_00307 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-pro) -->

# Tier 10 Clinical PK & Free-Exposure Audit — `nlrp3_BROAD_00307` (Amcinonide)

**Verdict: `PK_SAFETY_BLOCK`**  
*(On-label topical dosing is also `PK_LOW_EXPOSURE` systemically; systemic repurposing to engage NLRP3 is hard-blocked by NR3C1-mediated toxicity, inverted selectivity, absent oral formulation/PK data, and paradoxical NLRP3 priming.)*

## 1. Compound & Target Identity

| Field | Verified Value | Source |
| :--- | :--- | :--- |
| **Candidate / Name** | `nlrp3_BROAD_00307` / `BROAD_00307` — amcinonide (Cyclocort) | Task JSON |
| **IDs** | `CHEMBL1200732` · `DB00288` · UNII `423W026MA9` · CAS `51022-69-6` · PubChem `443958` · RxCUI `17652`/`197328` · ATC `D07AC11` | ChEMBL, OpenFDA, RxNav, Wiki/DB |
| **Structure / Key** | `C28H35FO7` · InChIKey `ILKJAFIWWBXGDU-MOGDOJJUSA-N` (16α,17α-cyclopentylidenedioxy 9α-fluoro GC 21-acetate) | ChEMBL |
| **Properties** | MW `502.58 Da` · ALogP `3.52` · PSA `99.13 Å²` · HBD `1` · HBA `7` · RTB `3` · **Ro5 viol: 1** (MW>500) · QED `0.59` | ChEMBL `CHEMBL1200732` |
| **Approval / Route** | FDA `1979`; `oral: false`, `parenteral: false`, **`topical: true` only** | ChEMBL, Drugs@FDA |
| **Primary MoA** | `NR3C1` (`CHEMBL2034`, GR) **agonist**, **`AC50 = 16.0 nM`** (`pChEMBL 7.80`, human cell-free binding) | ChEMBL / `PMID:37468498` |
| **Transporter Hits** | OATP1B3 `56.58%` inh.; OATP1B1 `35.76%` inh. | ChEMBL / `PMID:23571415` |
| **Target** | Human NLRP3 (`UniProt: Q96P20`, EC `3.6.4.-`; `CHEMBL1741208`, `CHEMBL6195683`) | UniProt, ChEMBL |
| **NLRP3 Evidence** | Consensus `−9.597 kcal/mol`; MD `null`; **`0` ChEMBL bioactivities** vs `NT-0796` (`CHEMBL5409389`, `IC50=0.32 nM`), `CHEMBL5419955` (`0.07 nM`), MCC950 (`PMID:25686105`) | Task JSON, ChEMBL |

*Promiscuity note:* Amcinonide frequently scores as a nonspecific docking/repurposing hit (ZIKV NS5 `PMID:37188743`, ANXA1 `PMID:39640883`, SARS-CoV-2 3CLpro replicon `PMID:40263343`, CRC radioresistance `PMID:42934868`).

## 2. Regulatory Status & Dosing Reality

Drugs@FDA lists **8 applications** — **zero oral, IV, IM, inhaled, or intranasal products**:
- **Discontinued brand (Astellas, Cyclocort; FR not safety/efficacy):** `NDA018116` (0.025%/0.1% cream), `NDA018498` (0.1% ointment), `NDA019729` (0.1% lotion); review `PMID:6990221`.
- **Active Rx generics (`0.1%` = `1 mg/g`):** `ANDA076096` (Genus ointment, NDC `73308-407`, DailyMed `83da75e7-e182-4a6c-ac0f-50d99971ebde`), `ANDA076229` (Taro cream; NDC `74157-006`, `e7dc754e-eeff-4c30-a52a-629c72ad2415`), `ANDA076329` (Solubiomix lotion); Sun SPL `ac5c3e79-52f7-434e-92ae-24bd32b45edc`.
- **Labeled Regimen:** Thin film **topically 2–3×/day** (`1–5 mg/day` typical external; potent TCS class cap `≤30–50 g/wk`, `PMID:40641358`). **No oral human dose or food-effect data exist.** In rats, PO amcinonide is **18× less active** (`ED50=1.85 mg/kg`, carrageenan edema) and **10× less active** (`4.2 mg/kg`, granuloma) than triamcinolone acetonide despite higher cutaneous vasoconstrictor potency (`PMID:7206733`), indicating poor oral systemic exposure/high first-pass hydrolysis.

## 3. Clinical PK Parameter Table

Direct human systemic PK is **not reported (NR)** in FDA labels, DrugBank, or PubMed. Structural-analog benchmarks: **triamcinolone acetonide** (`TA`, `CHEMBL1504`, `MW 434.50`, `ALogP 2.42`, `PMID:7608322` & FDA `ZILRETTA`), **budesonide** (FDA `UCERIS`), and **clobetasol propionate** (`CP`, `CHEMBL1159650`, `PMID:40641358`).

| Parameter | Amcinonide (Direct Human Data / Estimate) | Analog Benchmark (Verified) |
| :--- | :--- | :--- |
| **Route / Dose** | Topical `0.1%`, 2–3×/d; no oral/IV NDA | TA `5 mg PO`, `2 mg IV/inh` (`PMID:7608322`); `40 mg IR IA` (`ZILRETTA`) |
| **Oral `%F`** | **NR** (no human PO study; weak rat PO potency `PMID:7206733`) | TA: **`23%` PO**, **`22%` inh** (`PMID:7608322`) |
| **Skin Absorption** | **NR %**; routine cream/ointment gave no HPA/cortisol shift (`n=13`); `50–90%` BSA occlusion 48 h lowered urinary 17-OH steroids (`PMID:7250468`) | CP PBPK (12 studies): scales w/ BSA & barrier loss; `t1/2` 20.8 h topical vs 5.2 h IV (`PMID:40641358`) |
| **Food Effect** | **N/A** (topical; no oral label) | NR |
| **PPB / `fu`** | **NR** (`ALogP 3.52` implies higher binding than TA) | Budesonide (`UCERIS`): **`85–90%` bound (`fu=0.10–0.15`)** |
| **`Cmax,total`** | **NR**; est. routine topical `≤0.1 ng/mL` (`≤0.20 nM`), occluded/breached `~0.6–2.0 ng/mL` (`1.19–3.98 nM`) | TA `5 mg PO`: **`10.5 ng/mL` (`24.17 nM`)**, `Tmax 1 h`; TA `2 mg inh`: `2.0 ng/mL`; TA `40 mg IR IA`: `21.06 ng/mL` (`48.47 nM`, `ZILRETTA`) |
| **`Cmax,u`** | Est. routine topical **`0.02–0.03 nM`**; breach **`0.40–0.60 nM`**; hyp. `5 mg PO` **`2.09–3.13 nM`** (`fu=0.10–0.15`) | TA `5 mg PO` (`fu=0.10–0.15` proxy): `2.42–3.62 nM`; TA `40 mg IR IA`: `4.85–7.27 nM` |
| **AUC / `Cav,ss`** | **NR**; TA-scaled hyp. `5 mg PO`: `AUC0–∞ 31.08 ng·h/mL` (`61.84 nM·h`); `Cav,ss,u (QD, fu=0.10) ≈ 0.26 nM` | TA `40 mg IR IA`: `AUC0–24h 297.5`, `AUC0–∞ 1,567.6 ng·h/mL` (`ZILRETTA`) |
| **`CL` / `Vd`** | **NR** (hepatic + renal/biliary per FDA label) | TA IV: `CL 37 L/h`, `Vd 103 L` (`PMID:7608322`); CP: `CL 27 L/h`, `Vss 2.34 L/kg` (`PMID:40641358`); Budesonide `Vss 2.2–3.9 L/kg` |
| **`t1/2`** | **NR** (exp. ~2–5 h IV intrinsic; prolonged skin flip-flop) | TA IV: **`2.0 h`** (`PMID:7608322`); TA IA depot: `146.9 h` (`ZILRETTA`); CP topical **`20.8 h`** vs IV `5.2 h` |
| **Metabolism / DDI** | 21-acetate hydrolysis + hepatic oxidation (**CYP3A4 class**); renal/biliary excretion; OATP1B3/1B1 inh. (`PMID:23571415`) | Budesonide (`UCERIS`): CYP3A4 → 6β/16α-OH (`<1/100` potency). Ritonavir + topical/IA TA → **Cushing's** (`PMID:33678012`, `PMID:33244500`) |
| **BBB / CNS** | **NR.** `PSA 99.13 Å²` (>90) & `MW 502.58` predict low passive entry; GCs modulate/interact w/ BBB P-gp (`ABCB1`)/BCRP (`ABCG2`, `PMID:42173696`) | Pediatric intracranial HTN warning reflects systemic HPA/endocrine effect |

*Analog descriptors:* `CHEMBL1504` (TA, MW `434.50`, ALogP `2.42`, PSA `93.06`), `CHEMBL1501` (fluocinonide, `494.53`, `2.94`, `99.13`), `CHEMBL1200845` (halcinonide, `454.97`, `3.89`, `72.83`), `CHEMBL384467` (dexamethasone, `oral: true`, `392.47`, `1.90`, `94.83`). Amcinonide is the largest analog (1 Ro5 violation), favoring dermal retention over systemic/CNS exposure.

## 4. Free-Exposure Math (`Cmax,u` vs NLRP3 `IC50`)

`Cmax,total (nM) = [Cmax,total (ng/mL) / 502.58] × 1000`; `Cmax,u = Cmax,total × fu`. Baseline `fu = 0.10–0.15` (`UCERIS`); sensitivity `0.05`–`0.30`.

| Scenario | `Cmax,tot` (`ng/mL` / `nM`) | `fu` | `Cmax,u` (`nM` / `µM`) | `/100 nM` | `/1 µM` | `/10 µM` | `/NR3C1 (16 nM)` |
| :--- | :--- | :---: | :--- | :---: | :---: | :---: | :---: |
| Routine topical `0.1%` | `0.10` / `0.20` | `0.10` | `0.020` / `0.00002` | `0.00020` | `0.000020` | `0.000002` | `0.0012×` |
| Routine topical `0.1%` | `0.10` / `0.20` | `0.15` | `0.030` / `0.00003` | `0.00030` | `0.000030` | `0.000003` | `0.0019×` |
| Occluded/extensive | `0.60` / `1.19` | `0.10` | `0.119` / `0.00012` | `0.00119` | `0.000119` | `0.000012` | `0.0075×` |
| Extreme barrier breach | `2.00` / `3.98` | `0.10` | `0.398` / `0.00040` | `0.00398` | `0.000398` | `0.000040` | `0.0249×` |
| Hyp. `5 mg PO` (TA eq.) | `10.5` / `20.89` | `0.05` | `1.04` / `0.00104` | `0.0104` | `0.00104` | `0.000104` | `0.065×` |
| **Hyp. `5 mg PO` (base)** | **`10.5` / `20.89`** | **`0.10`** | **`2.09` / `0.00209`** | **`0.0209`** | **`0.00209`** | **`0.000209`** | **`0.131×`** |
| **Hyp. `5 mg PO` (base)** | **`10.5` / `20.89`** | **`0.15`** | **`3.13` / `0.00313`** | **`0.0313`** | **`0.00313`** | **`0.000313`** | **`0.196×`** |
| Hyp. `5 mg PO` (low PPB) | `10.5` / `20.89` | `0.30` | `6.27` / `0.00627` | `0.0627` | `0.00627` | `0.000627` | `0.392×` |

**Reverse-PK Ceiling (`Cmax,u = 1× IC50`, `fu = 0.10–0.15`, linear from `5 mg PO, F=23%`):**
- **`IC50 = 100 nM`:** `Cmax,total = 667–1,000 nM` (`335–503 ng/mL`; **`160–239 mg PO`**) → **`6.25×` `NR3C1 AC50` (`16 nM`)**.
- **`IC50 = 1 µM`:** `Cmax,total = 6,667–10,000 nM` (`3,351–5,026 ng/mL`; **`1,595–2,393 mg PO`**) → **`62.5×` `NR3C1 AC50`**.
- **`IC50 = 10 µM`:** `Cmax,total = 66,667–100,000 nM` (`33.5–50.3 µg/mL`; **`16.0–23.9 g PO`**) → **`625×` `NR3C1 AC50`**.

Even at optimistic `IC50 = 100 nM` and `fu = 0.30`, `5 mg PO` is **16× short** and routine topical is **>3,000× short**; NLRP3 engagement cannot be separated from saturating GR agonism.

## 5. Safety, Paradoxical NLRP3 Biology & ClinicalTrials.gov

- **ClinicalTrials.gov (`v2`, 2026-12-26):** **`0` trials** for `amcinonide`, `Cyclocort`, or `amcinonide AND aging`. *(Comparator `NCT03382262` tested IA TA in OA, `PMID:34350546` — not amcinonide.)*
- **Gerotoxic / Endocrine Block:** Potent GCs cause **HPA suppression, adrenal insufficiency, iatrogenic Cushing's, hyperglycemia/diabetes, glucosuria, cataracts/glaucoma, osteonecrosis, and skin atrophy** (OpenFDA labels; `PMID:40754446`, `PMID:42960230`, `PMID:42326158`, `PMID:33408495`, `PMID:42941983`). IA TA `32–40 mg` suppresses HPA `30–42 d` and raises 72 h T2DM glucose `+8.2 mg/dL` (`ZILRETTA`). No breastfeeding data (`PMID:30000654`). Group B contact allergy is documented (`PMID:3160532`, `PMID:2964991`, `PMID:2144811`, `PMID:11683835`, `PMID:10894975`).
- **Paradoxical NLRP3 Priming:** GCs **induce NLRP3 mRNA/protein**, sensitizing myeloid cells to ATP and *increasing* mature IL-1β/TNF-α/IL-6 (`PMID:21940629`, Busillo 2011). A 2026 model links TCS to a steroid-primed **P2X7R–NLRP3–caspase-1–GR cleavage** loop (`PMID:42991303`), and GR suppression requires strict post-LPS timing (`PMID:41623187`). Chronic DEX triggers ER-stress/NLRP3 β-cell apoptosis (`PMID:40847887`) and hepatic insulin resistance (`PMID:42943316`). By contrast, selective MCC950 suppresses hepatic inflammaging and stroke injury in aged mice (`PMID:41761971`, `PMID:42631814`).

## 6. Verdict & Recommendation

**Verdict: `PK_SAFETY_BLOCK`.** No approved systemic route or human PK supports chronic dosing; hitting `0.1–10 µM` NLRP3 `IC50` demands `6.25×–625×` verified human `NR3C1` `AC50` (`16.0 nM`, `PMID:37468498`), producing intolerable endocrine/metabolic/bone/immune toxicity while paradoxically priming NLRP3 (`PMID:21940629`). **Drop `nlrp3_BROAD_00307`** and prioritize non-steroidal selective NLRP3 inhibitors (MCC950-class, `OLT1177`, `DFV890`, `VTX3232` [`PMID:43236409`], `NT-0796`).