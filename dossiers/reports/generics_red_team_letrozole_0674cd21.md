<!-- task_key=generics_red_team:letrozole | type=generics_red_team | verdict=REJECT | by=@MrZaow (gemini-pro) -->

## Red-Team Review: `letrozole` (Proposed Tier 4, `rx: true`)

**Verdict: `REJECT` (staged copy blocked pending label-grounded revision; retain Tier 4, `rx: true`, and non-longevity framing).**

All 4 staged PMIDs verify accurately against NCBI PubMed XML (`efetch.fcgi`), and the draft respects doctor-discussion framing with no personal dosing advice. However, the staged text is **not ready to publish** because it leaves 4 user-facing `(mémoire, non vérifié)` placeholders on critical Rx safety/PK facts, omits mandatory contraindications and blood-test/DEXA monitoring, and introduces a reassurance bias by citing only NSABP B-42's neutral fracture line without BIG 1-98/MA-17 bone and lipid harms from the FDA label.

---

### 1. Verification of Staged PMIDs (NCBI PubMed `efetch.fcgi`)

| PMID | Trial / Study | Audit Result | Key Nuance Missing from Draft |
| :--- | :--- | :--- | :--- |
| `30475668` | BIG 1-98 LTFU (*J Clin Oncol* 2019) | **PASS** — 8,010 enrolled, 12.6 y median f/u, monotherapy DFS HR 0.91 (95% CI 0.81–1.01), non-significant. | Observational LTFU covered 3,833/4,433 alive/not withdrawn (86%); contralateral breast cancer benefit reversed >10 y (HR 0.62 -> 0.47 -> 1.35, interaction P=.005). |
| `37184928` | NSABP B-42 10-y (*J Natl Cancer Inst* 2023) | **PASS** — 3,966 randomized (3,923 efficacy), 10.3 y f/u, DFS HR 0.85 (0.74–0.96, P=.01), OS HR 0.97 (0.82–1.15, P=.74); fractures & arterial thrombotic events did not differ from placebo. | DFS is composite (recurrence, second primary, death). BCFI HR 0.75 (0.62–0.91), distant recurrence HR 0.72 (0.55–0.92). Neutral fracture finding contrasts with BIG 1-98 & MA-17 (below). |
| `34543613` | GIM4 (*Lancet Oncol* 2021, NCT01064635) | **PASS** — 2,056 enrolled, 2.5 mg PO qd, 5 vs 2–3 y post-tamoxifen, 11.7 y f/u, DFS HR 0.78 (0.65–0.93, p=0.0064), gr 3–4 arthralgia 3.0% (29/977) vs 2.2% (22/983), myalgia 0.9% (9/977) vs 0.7% (7/983). | **Open-label** design (subjective AE reporting risk). Serious treatment-related AEs: 8 (0.8%) vs 3 (0.3%); no toxic deaths. |
| `41428720` | PCOS Meta-Analysis (*JBRA Assist Reprod* 2026) | **PASS** — 32 RCTs (CRD420251013416), live birth RR 1.54 (1.24–1.91, I²=35%) vs clomiphene. | Also lower multiple pregnancy RR 0.42 (0.18–0.98) and similar miscarriage RR 0.97 (0.73–1.28). Ovulation induction uses short-cycle dosing, not chronic 2.5 mg/day. |

**Longevity literature check:** PubMed query (`letrozole[Title/Abstract]` AND longevity/lifespan/healthspan/`"anti-aging"`) returned 11 records (top 10 inspected: cattle ovulation, rat PCOS models, aromatase/memory review, etc.), confirming **zero human longevity trials**. Note: `category: "cells"` mislabels an endocrine aromatase inhibitor; consider a hormonal/endocrine category if supported.

---

### 2. Clinical Framing & Dosing Audit
- **PASS:** `rx: true`, explicitly rejects anti-aging positioning, clearly labels `2.5 mg/day` as trial-observed (not a recommendation), and directs readers to a physician.
- **Gap:** Should briefly note that non-oncology/male off-label use (e.g., estrogen suppression) is unstudied for longevity and carries endocrine/bone risks (0.1–5 mg/day suppresses plasma estradiol, estrone, and estrone sulfate by 75–95%, FDA label 12.2).

---

### 3. Blocking Gaps vs. FDA Femara Label (`NDA020726`, effective `2026-06-11`, openFDA)

Replace all `(mémoire, non vérifié)` tags with verified label facts before publishing:
1. **Hepatic PK & dosing (`pk_liver_fr/en`, currently blank):** Cleared via **CYP3A4** and **CYP2A6** metabolism + glucuronidation/renal excretion (>=75% glucuronide, ~6% unchanged). In vitro CYP2A6/CYP2C19 inhibitor (clinical significance unknown). Child-Pugh A/B: moderate AUC +37% (no adjustment). **Child-Pugh C (severe cirrhosis): ~2x AUC, 47% lower clearance -> 2.5 mg every other day (50% reduction).** Noncirrhotic elevated bilirubin: unstudied. Renal CrCl >=10 mL/min: no adjustment.
2. **Drug interaction:** Tamoxifen 20 mg/day reduces letrozole plasma levels by **38%** on average (cimetidine/warfarin: no clinically significant PK effect).
3. **Contraindications & reproductive toxicity (`safety_fr/en`):** Contraindicated in **pregnancy** (embryo-fetal toxicity/teratogenicity; postmarketing abortions/birth defects) and **hypersensitivity**. Add: **pregnancy test** prior to start in females of reproductive potential; **effective contraception** during treatment and >=3 weeks after last dose; **no breastfeeding** during treatment and >=3 weeks after last dose; potential **reduced fertility in females and males**.
4. **Safety reassurance bias (bone & lipids):** Pair B-42's neutral fracture result with FDA label data:
   - *Bone:* 24-mo lumbar spine BMD **-4.1%** vs +0.3% tamoxifen (P<0.0001); MA-17B 2-y hip BMD **-3.8%** vs -2.0% placebo; BIG 1-98 (96 mo) fractures **14.7% vs 11.4%**, osteoporosis **5.1% vs 2.7%**; MA-17 (62 mo) fractures **13.3% vs 7.8%**, new osteoporosis **14.5% vs 7.8%**. (See title-only verified ref PMID `43219301`, *J Bone Metab* 2026.)
   - *Lipids:* BIG 1-98 hypercholesterolemia **52.3% vs 28.6%**; >=1.5x ULN in **8.4% (155/1,843) vs 3.9% (71/1,840)**; lipid-lowering meds **29% vs 20%**. (See title-only verified ref PMID `43022534`, *Front Oncol* 2026.)
   - *Other:* Hot flashes 33.5%, arthralgia/arthritis 25.4% (gr 3–4: 3.4% vs 2.0%), fatigue, dizziness, somnolence (caution driving/machinery).
5. **Monitoring:** Explicitly list **baseline/periodic DEXA (BMD)**, **lipid panel / total cholesterol**, **pregnancy test** (if reproductive potential), and **hepatic function / bilirubin**.

---

### 4. Required Action for Resubmission
Revise FR/EN `safety`, `pk_liver`, `dose_form` (distinguish PCOS short-cycle vs chronic 2.5 mg/day), and `refs` (add FDA Femara label URL `NDA020726`), remove all `(mémoire, non vérifié)` markers, keep `tier: 4` and `rx: true`, and resubmit for Red-Team approval.