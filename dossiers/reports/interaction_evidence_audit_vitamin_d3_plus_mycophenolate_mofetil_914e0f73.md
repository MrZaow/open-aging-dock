<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_mycophenolate_mofetil | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Vitamin D3 (Cholecalciferol) + Mycophenolate Mofetil (MMF)

### Verdict: CAUTION (Severity 2 / 4)
Vitamin D3 (cholecalciferol) and mycophenolate mofetil (MMF; active moiety mycophenolic acid, MPA) are routinely co-prescribed in solid-organ transplantation and autoimmune disease (e.g., lupus nephritis) without a contraindication. Classification as **CAUTION (severity 2)** rather than **NEUTRAL** or **SYNERGY** reflects MMF's narrow therapeutic index, a mechanistic human pharmacokinetic (PK) signal with **active** vitamin D (`1α,25-(OH)2D3`), a renal subgroup signal at higher cholecalciferol intake, and the lack of proven human immunosuppressive synergy.

### 1. Pharmacokinetic Assessment
- **No CYP3A4 mediation:** Unlike tacrolimus or sirolimus, MPA clearance is CYP3A4-independent. In the Karolinska TDM cohort (PMID 21349923), MPA exhibited no seasonal UV/vitamin D-correlated drift, confirming absence of CYP3A4-driven interaction.
- **Extrahepatic UGT1A8 / UGT1A10 induction by active 1,25-(OH)2D3:** Wang et al. (PMID 27496319, *Transl Res* 2016) validated three vitamin D response elements (VDREs) in the `UGT1A` locus, confirmed VDR–UGT1A8/UGT1A10 correlation in human colorectal mucosa (`n = 73`), and reported in **10 renal transplant recipients** that `1α,25-dihydroxyvitamin D3` reduced both MPA `AUC0–12` and `Cmax` by **~40%** while elevating total MPA clearance by **>70%**. Critically, that study used **active hormonal vitamin D3**, not native OTC cholecalciferol, and requires larger replication.
- **Real-world calcium/vitamin D co-administration:** Aftret et al. (PMID 42963953, *Br J Clin Pharmacol* 2026) performed paired 12-hour VAMS PK profiles in **25 stable kidney transplant recipients** on MMF, tacrolimus, and prednisolone with versus without concomitant calcium/vitamin D supplementation. MPA `AUC0–12` ratio was **0.94 (90% CI 0.83–1.07)** and `Cmax` ratio was **0.79 (90% CI 0.65–0.97)**, indicating no clinically relevant `AUC` interaction for native supplement co-dosing (though OTC products containing magnesium/aluminum antacids or phosphate binders such as sevelamer remain distinct absorption hazards).
- **Observational discrepancy in pediatric SLE:** In 184 children with SLE across 518 TDM visits (PMID 34142344, *Rheumatol Ther* 2021), normal 25(OH)D levels tracked **higher** MPA `AUC0–24h` (`98.71` vs `84.05 mg·h/L`, `P = 0.004`), with confounding by glucocorticoid dose, season, and exogenous D3 supplementation—highlighting that baseline vitamin D status cannot substitute for PK monitoring.

### 2. Pharmacodynamic & Clinical Trial Evidence
- **Preclinical synergy does not equal human RCT benefit:** Gregori et al. (PMID 11489974, *J Immunol* 2001) demonstrated that short-course active `1α,25-(OH)2D3` + MMF induced tolerogenic dendritic cells and `CD4+CD25+` regulatory T cells mediating islet allograft tolerance in mice. Human trials have **not** replicated extraskeletal or graft-survival synergy with cholecalciferol:
  - **VITALE RCT** (PMID 36695682, `NCT01431430`, `n = 536` stable renal transplant recipients): high-dose (100,000 IU) vs low-dose (12,000 IU) cholecalciferol reduced symptomatic fractures (`1%` vs `4%`, OR `0.24`, 95% CI `0.07–0.86`, `P = 0.03`) with similar adverse events, but showed **no benefit** on the extraskeletal composite (diabetes, MACE, cancer, death: `15%` vs `16%`, HR `0.94`, `P = 0.78`).
  - **Incident KTR RCT** (PMID 33565715, `n = 193` randomized, `180` completed): daily `4,000 IU` cholecalciferol vs placebo did not alter 12-month eGFR change (`−0.7 mL/min/1.73 m²`, 95% CI `−3.3 to 2.0`, `P = 0.63`), IFTA, hypercalcemia, or hospitalized infections. However, subgroup analysis flagged a **detrimental eGFR effect** in patients with baseline `eGFR <45 mL/min/1.73 m²` (`−4.3 mL/min/1.73 m²`, 95% CI `−7.3 to −1.3`, `P_interaction < 0.05`).
  - **CANDLE-KIT RCT** (PMID 33884674, `n = 153`, terminated early): `1,000 IU/day` cholecalciferol vs control showed no difference in 2-year eGFR decline or renal composite outcomes.

### 3. Clinical Safety Framing (Physician/Pharmacist Discussion Only)
Because MMF is a narrow-therapeutic-index prescription immunosuppressant, patients should **not** initiate, escalate, or discontinue vitamin D3—and particularly must never substitute active prescription analogs (calcitriol/alfacalcidol)—without consulting their transplant team, prescribing physician, or pharmacist. Key discussion points for the care team include checking OTC co-ingredients (calcium, magnesium, antacids), reviewing renal function (`eGFR <45 mL/min/1.73 m²`), tracking 25(OH)D and serum calcium, and evaluating whether MPA therapeutic drug monitoring is warranted after major vitamin D regimen shifts.

```json
{
  "id": "vitamin_d3_plus_mycophenolate_mofetil",
  "pair_a": "Vitamin D3",
  "pair_b": "Mycophenolate mofetil",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Vitamine D3 (cholécalciférol) + Mycophénolate mofétil",
  "name_en": "Vitamin D3 (cholecalciferol) + Mycophenolate mofetil",
  "subtitle_fr": "Co-prescription courante mais signal PK avec la vitamine D active (UGT1A8/1A10) et vigilance rénale/MPA",
  "subtitle_en": "Commonly co-prescribed, yet active vitamin D alters MPA PK (UGT1A8/1A10) with renal & TDM caveats",
  "verdict_fr": "Prudence modérée (niveau 2/4) : aucun blocage formel ni interaction CYP3A4 directe avec le cholécalciférol OTC, souvent prescrit chez les greffés ou patients lupiques sous mycophénolate mofétil (MMF). Toutefois, la marge thérapeutique étroite du MMF justifie un suivi médical : la forme active (1α,25-(OH)2D3) a abaissé l'exposition à l'acide mycophénolique (MPA) d'environ 40 % dans une petite étude humaine (n=10), et une forte dose de D3 (4 000 UI/j) a montré un signal défavorable sur le DFG lorsque le DFG initial était <45 mL/min/1,73 m². Toute supplémentation doit être discutée avec le médecin ou le pharmacien.",
  "verdict_en": "Moderate caution (severity 2/4): no contraindication or direct CYP3A4 interaction exists between OTC cholecalciferol and mycophenolate mofetil (MMF), which are routinely co-prescribed in transplant and lupus care. However, MMF's narrow therapeutic index warrants medical oversight: active 1α,25-(OH)2D3 lowered mycophenolic acid (MPA) exposure by ~40% in a small human PK study (n=10), and 4,000 IU/day cholecalciferol showed a detrimental eGFR subgroup signal when baseline eGFR was <45 mL/min/1.73 m². Any supplementation requires physician or pharmacist review.",
  "mechanism_fr": "Le MMF (prodrogue du MPA) n'est pas métabolisé par le CYP3A4 (confirmé par l'absence de variation saisonnière liée aux UV/vitamine D, à l'inverse du tacrolimus/sirolimus). Il est glucuronoconjugué par UGT1A9/UGT2B7 (foie) et UGT1A8/UGT1A10 (intestin). Or le récepteur VDR activé par la 1α,25-(OH)2D3 se lie à trois éléments VDRE du locus UGT1A, induisant UGT1A8 et UGT1A10 intestinaux et accélérant la clairance du MPA (effet non prouvé à doses usuelles de cholécalciférol). En pharmacodynamie, des modèles murins montrent une synergie tolérogène (Treg CD4+CD25+) non démontrée chez l'humain. Enfin, certaines formules D3 OTC contiennent du calcium ou sont prises avec des antiacides.",
  "mechanism_en": "MMF (prodrug of MPA) bypasses CYP3A4 metabolism—consistent with absent UV/vitamin D-linked seasonal drift unlike tacrolimus or sirolimus. Instead, MPA undergoes glucuronidation via hepatic UGT1A9/UGT2B7 and intestinal UGT1A8/UGT1A10. Active 1α,25-(OH)2D3 binds VDR across three validated VDRE enhancers in the UGT1A locus, inducing intestinal UGT1A8/UGT1A10 expression and accelerating MPA clearance; whether native OTC cholecalciferol triggers this in vivo remains unproven. Preclinically, active D3 plus MMF induces tolerogenic dendritic cells and CD4+CD25+ Tregs, without proven human synergy. Also check OTC products co-formulated with calcium.",
  "clinical_evidence_fr": "PK humaine : chez 10 greffés rénaux (Wang 2016), la 1α,25-(OH)2D3 a réduit l'ASC0–12 et la Cmax du MPA d'environ 40 % et accru sa clairance totale de >70 %. À l'inverse, chez 25 greffés rénaux (Aftret 2026), la prise concomitante calcium/vitamine D n'a pas altéré de façon cliniquement pertinente l'ASC0–12 du MPA (ratio 0,94 ; IC90 % 0,83–1,07 ; Cmax 0,79). Chez 184 enfants lupiques (Ye 2021), une 25(OH)D normale s'associait à une ASC0–24h plus élevée (98,71 vs 84,05 mg·h/L, p=0,004), observation sujette aux biais. Essais randomisés : VITALE (n=536) a réduit les fractures (1 % vs 4 %, OR 0,24) sans réduire le critère extrasquelettique (HR 0,94) ; deux ECR (n=193 et n=153) n'ont pas amélioré le DFG global, avec un recul de -4,3 mL/min si DFG <45 à 4 000 UI/j.",
  "clinical_evidence_en": "Human PK: in 10 kidney transplant recipients (Wang 2016), active 1α,25-(OH)2D3 lowered MPA AUC0–12 and Cmax by ~40% while raising total clearance >70%. Conversely, in 25 stable recipients (Aftret 2026), concomitant calcium/vitamin D produced no clinically relevant MPA AUC0–12 shift (ratio 0.94, 90% CI 0.83–1.07; Cmax 0.79). In 184 children with SLE (Ye 2021), normal 25(OH)D correlated with higher MPA AUC0–24h (98.71 vs 84.05 mg·h/L, p=0.004), though retrospective and confounded. RCTs: VITALE (n=536) cut symptomatic fractures (1% vs 4%, OR 0.24) without extraskeletal benefit (HR 0.94); two RCTs (n=193, n=153) showed null overall eGFR effects, with −4.3 mL/min/1.73 m² in eGFR <45 on 4,000 IU/d.",
  "guidance_fr": "Ne jamais débuter, arrêter ni modifier une supplémentation en vitamine D3 (et surtout aucun dérivé actif type calcitriol/alfacalcidol) sans avis du médecin transplanteur, du spécialiste ou du pharmacien. Vérifier l'étiquette OTC pour repérer un éventuel ajout de calcium ou de magnésium (les antiacides Mg/Al et le sévélamer diminuent l'absorption du MMF). Discuter avec l'équipe soignante d'un suivi biologique adapté : 25(OH)D, calcémie, créatinine/DFG (vigilance si DFG <45 mL/min/1,73 m²) et éventuel dosage thérapeutique du MPA lors de tout changement significatif de traitement vitamine D. Aucun conseil posologique individuel ne peut être donné ici.",
  "guidance_en": "Discuss any vitamin D3 supplement—and especially active prescription analogs such as calcitriol or alfacalcidol—with the transplant specialist, prescribing physician, or pharmacist before starting or changing it. Check OTC labels for added calcium or magnesium, since Mg/Al antacids and sevelamer impair MMF absorption. Ask the care team whether periodic monitoring of 25(OH)D, serum calcium, eGFR (extra caution if baseline eGFR <45 mL/min/1.73 m²), or MPA therapeutic drug monitoring is appropriate after substantial vitamin D regimen changes. This summary is informational only and not personal dosing advice.",
  "pmids": [
    "27496319",
    "42963953",
    "34142344",
    "21349923",
    "36695682",
    "33565715",
    "33884674",
    "11489974"
  ],
  "refs": [
    {
      "label": "Wang et al. 2016 (Transl Res) — Active 1,25(OH)2D3 lowers MPA AUC ~40% via UGT1A8/1A10",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27496319/"
    },
    {
      "label": "Aftret et al. 2026 (Br J Clin Pharmacol) — Calcium/vitamin D + MMF PK study (n=25)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42963953/"
    },
    {
      "label": "Ye et al. 2021 (Rheumatol Ther) — 25(OH)D & MPA AUC0-24h in pediatric SLE (n=184)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34142344/"
    },
    {
      "label": "VITALE RCT 2023 (Am J Transplant) — High vs low vitamin D3 in renal transplant (n=536)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36695682/"
    },
    {
      "label": "Am J Transplant 2021 — 4,000 IU/d cholecalciferol RCT in incident KTRs (n=193)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33565715/"
    },
    {
      "label": "Gregori et al. 2001 (J Immunol) — Murine 1,25(OH)2D3 + MMF Treg tolerance",
      "url": "https://pubmed.ncbi.nlm.nih.gov/11489974/"
    }
  ]
}
```