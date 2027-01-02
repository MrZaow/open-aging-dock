<!-- task_key=atlas_expansion:rx:cardiovascular_metabolic:w6 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

### Wave 6 Expansion Strategy (`rx` — `cardiovascular_metabolic`)

With 220 existing slugs in `generics_atlas`, core renin-angiotensin blockers, mainstream statins, SGLT2 inhibitors, GLP-1 receptor agonists, metformin, and common beta-blockers/thiazides are already well represented (as illustrated by `existing_sample` entries including perindopril, ramipril, irbesartan, olmesartan, carvedilol, metoprolol succinate CR/XL, nifedipine GITS, pitavastatin, and liraglutide). Wave 6 targets **12 genuinely novel, off-patent Rx generics** spanning mechanistically distinct niches across antihypertensive, vascular, lipid, endothelial, and glycemic biology. All 12 PMIDs were verified live via NCBI PubMed E-utilities (`esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi`).

### Mechanistic Coverage & Evidence Snapshot

| Candidate | Class / Distinct Mechanism | Landmark Study (PMID) | Key Human Finding |
| :--- | :--- | :--- | :--- |
| Zofenopril | Sulfhydryl ACE inhibitor | Pooled SMILE RCTs (27798417) | Reduced 1-year death/CV hospitalization post-AMI vs placebo (HR 0.63 CV+, 0.45 CV-) and vs other ACEi in CV+ (HR 0.79). |
| Eprosartan | ARB (MOSES) | MOSES RCT (15879332) | Lower composite mortality + CV/cerebrovascular events vs nitrendipine (IDR 0.79) at equivalent BP control. |
| Nitrendipine | 2nd-gen DHP CCB | Syst-Eur RCT (9802273) | Halved incident dementia in older adults with isolated systolic HTN (7.7 to 3.8 per 1,000 person-years, P=0.05). |
| Lacidipine | Lipophilic 3rd-gen DHP CCB | ELSA RCT (12417537) | Slowed 4-year carotid IMT progression by 40% vs atenolol in completers (P=0.0073) despite smaller 24-h BP fall. |
| Cilnidipine | Dual L/N-type CCB | Multicenter RCT (22763473) | Lowered urinary albumin, 8-OHdG, and L-FABP vs amlodipine over 6 months independently of SBP change. |
| Moxonidine | Central I1-imidazoline agonist | Clamp RCT (10489096) | Increased clamp insulin sensitivity (M +10%, M/I +11%; +21% in insulin-resistant subgroup) in obese hypertensives. |
| Celiprolol | Vasodilatory β1-blocker/β2-agonist | 18-mo RCT (10218722) | Only beta-blocker tested to lower TC, LDL-C, and TG while raising HDL-C in hypercholesterolemic HTN. |
| Colesevelam | 2nd-gen bile acid sequestrant | Cochrane MA (23235674) | Add-on therapy lowered HbA1c (-0.5%), fasting glucose (-15 mg/dL), and LDL-C (-13 mg/dL) in T2D. |
| Sulodexide | Oral glycosaminoglycan mixture | 8-RCT MA (26184982) | Lowered SBP/DBP (-2.2/-1.7 mmHg overall; -10.2/-5.4 mmHg in HTN), correlating with albuminuria reduction. |
| Acipimox | Antilipolytic NAD+ precursor | Crossover RCT (25352640) | Boosted human muscle ex vivo mitochondrial respiration and mitonuclear protein imbalance despite rebound NEFA. |
| Voglibose | α-Glucosidase inhibitor | Double-blind RCT (19395079) | Reduced T2D progression in Japanese IGT (HR 0.595) and increased reversion to normoglycemia (P<0.0001). |
| Nateglinide | Rapid-acting meglitinide | NAVIGATOR RCT (20228402) | Null for T2D prevention (HR 1.07) and core/extended CV composites (HR 0.94/0.93) over 5 years; higher hypoglycemia. |

### Clinical & Safety Nuances

- **Balanced evidence curation**: Including Nateglinide (NAVIGATOR, 20228402) documents an informative large-scale null result alongside positive outcome trials (SMILE, MOSES, Syst-Eur, ELSA).
- **Mechanistic trade-offs**: Acipimox (25352640) directly activates human skeletal muscle mitochondrial pathways, yet triggers a rebound NEFA surge that acutely worsens insulin sensitivity; complementary crossover work (30726969) also reports acute GLP-1 elevation after acipimox. For colesevelam (23235674), the Cochrane review notes unclear/high risk of bias and absent long-term cardiovascular endpoint data.
- **Regional off-patent status**: Several candidates are widely off-patent in the EU and/or Japan/Asia rather than the US (e.g., zofenopril, lacidipine, cilnidipine, moxonidine, celiprolol, sulodexide, acipimox, voglibose). Regional approval flags should be preserved during atlas curation.
- **Verified reserve pool**: Ciprofibrate (9294990), manidipine (23240643), and probucol (32336696; null 3-year carotid IMT vs statin alone, discontinued in the US) were also PubMed-verified and held in reserve to avoid overlapping mechanisms in this wave.

```json
{
  "target": "rx",
  "candidates": [
    {
      "name": "Zofenopril",
      "pmid": "27798417",
      "rationale": "Sulfhydryl-containing, off-patent ACE inhibitor (EU). In a pooled individual-patient analysis of four double-blind SMILE RCTs (n=3,630 post-AMI patients), zofenopril reduced 1-year death or CV hospitalization vs placebo in both CV+ (HR"
    },
    {
      "name": "Eprosartan",
      "pmid": "15879332",
      "rationale": "Off-patent angiotensin II type 1 receptor blocker distinct from core ARBs. In the MOSES multicenter RCT (n=1,405 high-risk hypertensive stroke survivors, mean 2.5-year follow-up), eprosartan achieved comparable BP control to nitrendipine"
    },
    {
      "name": "Nitrendipine",
      "pmid": "9802273",
      "rationale": "Off-patent dihydropyridine calcium channel blocker extensively studied in geriatric isolated systolic hypertension. In the double-blind placebo-controlled Syst-Eur RCT (n=2,418 adults aged ≥60 y, median 2.0-year follow-up),"
    },
    {
      "name": "Lacidipine",
      "pmid": "12417537",
      "rationale": "Long-acting, lipophilic third-generation dihydropyridine CCB with antioxidant properties (off-patent in EU/global markets). In the 4-year double-blind ELSA RCT (n=2,334 hypertensive patients), lacidipine slowed carotid intima-media"
    },
    {
      "name": "Cilnidipine",
      "pmid": "22763473",
      "rationale": "Off-patent dual L/N-type CCB (Japan/Asia/India) that attenuates renal sympathetic nerve activity. In a 6-month multicenter RCT of 35 hypertensive patients on RAS inhibitors, cilnidipine lowered urinary albumin, 8-OHdG, and L-FABP to"
    },
    {
      "name": "Moxonidine",
      "pmid": "10489096",
      "rationale": "Centrally acting imidazoline I1-receptor agonist (off-patent in EU/Canada/Australia) targeting sympathetic overactivity in hypertension. In a double-blind, placebo-controlled RCT (n=77 obese mild hypertensives"
    },
    {
      "name": "Celiprolol",
      "pmid": "10218722",
      "rationale": "Off-patent vasodilatory β1-selective antagonist with β2-partial agonist activity (EU). In an 18-month RCT of 152 hypercholesterolemic hypertensive patients comparing propranolol, atenolol, bisoprolol, and celiprolol (400 mg/day),"
    },
    {
      "name": "Colesevelam",
      "pmid": "23235674",
      "rationale": "Off-patent second-generation bile acid sequestrant offering simultaneous lipid and glycemic modulation. A Cochrane systematic review and meta-analysis of 6 RCTs (n=1,450 T2D participants, 8–26 weeks) found add-on colesevelam reduced HbA1c"
    },
    {
      "name": "Sulodexide",
      "pmid": "26184982",
      "rationale": "Off-patent purified oral glycosaminoglycan mixture (EU) studied for endothelial glycocalyx, renal, and vascular effects. In a systematic review and meta-analysis of 8 RCTs (n=3,019 subjects"
    },
    {
      "name": "Acipimox",
      "pmid": "25352640",
      "rationale": "Off-patent nicotinic acid derivative and antilipolytic agent (EU) repurposed to probe human NAD+ and bioenergetic biology. In a multicenter randomized crossover trial of 21 T2D patients (250 mg TID for 2 weeks), acipimox increased skeletal"
    },
    {
      "name": "Voglibose",
      "pmid": "19395079",
      "rationale": "Off-patent α-glucosidase inhibitor (Japan/Asia) that blunts postprandial glucose excursions. In a multicenter, double-blind, placebo-controlled RCT of 1,780 Japanese adults with impaired glucose tolerance (0.2 mg TID, mean 48.1 weeks),"
    },
    {
      "name": "Nateglinide",
      "pmid": "20228402",
      "rationale": "Off-patent rapid-acting D-phenylalanine derivative meglitinide targeting mealtime insulin secretion. In the 2×2 factorial NAVIGATOR RCT (n=9,306 IGT patients with CVD or CV risk factors"
    }
  ]
}
```