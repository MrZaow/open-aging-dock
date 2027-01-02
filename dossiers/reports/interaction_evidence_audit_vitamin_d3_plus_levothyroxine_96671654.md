<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_levothyroxine | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

### Executive Pharmacology Assessment

**Pair:** Vitamin D3 (cholecalciferol, OTC) + Levothyroxine (L-T4, Rx)  
**Classification:** `NEUTRAL` (Severity **1/4** — no direct adverse drug-drug interaction; formulation caveat applies)

Pure cholecalciferol does not chemically chelate levothyroxine in the gastrointestinal lumen and has no established direct pharmacokinetic interaction with L-T4 absorption, deiodination, or clearance. However, two clinically important caveats prevent labeling the combination as unqualified synergy: (1) real-world OTC vitamin D3 products are frequently co-formulated with calcium salts that markedly impair L-T4 bioavailability, and (2) hard-endpoint randomized evidence has not confirmed prevention of hypothyroidism.

### Pharmacokinetic Mechanisms (Pure D3 vs Co-Formulations)

- **Pure cholecalciferol + L-T4:** No direct binding or chelation occurs. Vitamin D3 is hydroxylated hepatically (CYP2R1/CYP27A1) and renally (CYP27B1) and catabolized via CYP24A1/CYP3A4, whereas L-T4 undergoes enteric absorption (acid-dependent), peripheral deiodination, glucuronidation, and sulfation. In a 12-month community-pharmacy prospective cohort (n=210, PMID 41304971), oral vitamin D supplementation improved serum 25(OH)D in levothyroxine users (overall mean 21.3 ± 8.2 to 32.1 ± 12.6 ng/mL, p<0.001), unlike corticosteroids, NSAIDs, or vitamin K antagonists.
- **Calcium co-formulation trap (critical indirect PK risk):** Calcium carbonate, citrate, and acetate directly bind L-T4 in the GI tract. In a prospective cohort of 20 stably treated hypothyroid patients (Singh et al. 2000, JAMA, PMID 10838651), 1,200 mg/day elemental calcium as carbonate coadministered with L-T4 for 3 months reduced mean FT4 (17 to 15 pmol/L, p<0.001) and total T4 (118 to 111 nmol/L, p=0.03), while raising mean TSH from 1.6 to 2.7 mIU/L (p=0.008); 20% developed TSH above normal (peak 7.8 mIU/L). In a single-dose PK study in 8 healthy adults (Zamfirescu & Carlson 2011, Thyroid, PMID 21595516), 500 mg elemental calcium as carbonate, citrate, or acetate each lowered L-T4 absorption by approximately 20–25%.

### Pharmacodynamic & Clinical Evidence

- **Large-scale hard-endpoint RCT (null):** In the D-Health Trial (Waterhouse et al. 2023, Thyroid, PMID 37698908; 17,851 adults aged ≥60 yr analyzed; 60,000 IU/month vitamin D3 vs placebo; median 4.1 yr follow-up), vitamin D3 did **not** significantly reduce incident hypothyroidism defined by first levothyroxine prescription (138/8,939 [1.5%] vs 155/8,912 [1.7%]; HR 0.89, 95% CI 0.71–1.12). Stratified findings showed HR 0.78 (95% CI 0.58–1.06) in women and 1.06 (0.74–1.50) in men (p-interaction 0.20).
- **Hashimoto's thyroiditis RCTs & meta-analyses (mixed surrogate signal):**
  - Tang et al. 2023 (*Medicine*, PMID 38206745; 12 RCTs, n=862): reduced TPO-Ab (SMD −1.084, 95% CI −1.624 to −0.545) and TG-Ab (SMD −0.996, 95% CI −1.579 to −0.413), increased FT3 (SMD +0.549, 0.077 to 1.020) and FT4 (SMD +0.734, 0.184 to 1.285), and lowered TSH (SMD −0.167; note PubMed abstract prints an apparent sign typo in its upper CI bound). Calcitriol outperformed native D2/D3 on TPO-Ab, and durations >12 weeks yielded stronger effects.
  - Zhang et al. 2021 (*J Int Med Res*, PMID 34871506; 8 RCTs, n=652): high heterogeneity; TG-Ab fell (SMD −1.12, 95% CI −1.96 to −0.28) and TPO-Ab fell in >3-month (SMD −1.66, −2.91 to −0.41) and vitamin D3 (SMD −1.48, −2.53 to −0.42) subgroups, whereas ≤3 months was ineffective.
  - Smaller individual RCTs in HT show modest or nonspecific results: Chahardoli et al. 2019 (PMID 31071734; n=42, 50,000 IU/wk × 3 mo) reported lower anti-Tg and TSH vs baseline but non-significant anti-TPO vs placebo (p=0.08) and unchanged T3/T4. Robat-Jazi et al. 2022 (PMID 36243929; n=40 women on L-T4, 50,000 IU/wk × 3 mo) saw IP10, IFN-γ, and TNF-α decline in both vitamin D and placebo arms.

### Clinical Safety & Physician-Discussion Framing

Levothyroxine is a narrow-therapeutic-index prescription hormone. Do not alter L-T4 dosing or initiate high-dose cholecalciferol without discussing with a physician or pharmacist. Key discussion points: inspect supplement labels for hidden calcium, iron, or magnesium (separate divalent-cation products from L-T4 by at least 4 hours, consistent with standard L-T4 labeling), maintain consistent empty-stomach administration of L-T4, and consider routine TSH reassessment if correcting significant vitamin D deficiency or using prolonged high-dose regimens.

```json
{
  "id": "vitamin_d3_plus_levothyroxine",
  "pair_a": "Vitamin D3",
  "pair_b": "Levothyroxine",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Lévothyroxine",
  "name_en": "Vitamin D3 + Levothyroxine",
  "subtitle_fr": "Aucune interaction directe établie avec la D3 pure, mais séparation ≥4 h impérative si calcium associé",
  "subtitle_en": "No established direct interaction for pure D3; ≥4 h spacing required if co-formulated with calcium",
  "verdict_fr": "Association classée NEUTRE (sévérité 1/4) pour la vitamine D3 pure (cholécalciférol) : aucune interaction pharmacocinétique directe défavorable n'est établie avec la lévothyroxine, et les données humaines ne confirment pas non plus une synergie clinique démontrée sur la prévention de l'hypothyroïdie (essai D-Health neutre). Deux précautions pratiques s'imposent toutefois à discuter avec un médecin ou pharmacien : vérifier l'absence de calcium (ou fer/magnésium) dans les compléments combinés de vitamine D3, car ces minéraux réduisent nettement l'absorption de la lévothyroxine, et planifier un suivi habituel de la TSH lors de la correction d'une carence marquée ou d'une supplémentation prolongée à forte dose.",
  "verdict_en": "Classified as NEUTRAL (severity 1/4) for pure vitamin D3 (cholecalciferol): no direct adverse pharmacokinetic interaction with levothyroxine is established, yet human clinical evidence does not confirm definitive synergy for preventing hypothyroidism (null D-Health trial). Two practical caveats merit physician or pharmacist discussion: verify supplement labels to ensure vitamin D3 is not combined with calcium (or iron/magnesium), as those minerals substantially impair levothyroxine absorption, and consider routine TSH monitoring when correcting marked vitamin D deficiency or initiating prolonged high-dose supplementation.",
  "mechanism_fr": "La vitamine D3 pure ne chélate pas la lévothyroxine dans la lumière digestive et n'entraîne pas d'interaction documentée sur les transporteurs ni les enzymes clés de la L-T4 (désiodases, glucuronidation, sulfatation). Dans une cohorte prospective de 210 adultes, les utilisateurs de lévothyroxine ont bien amélioré leur statut en 25(OH)D sous supplémentation, contrairement aux utilisateurs de corticoïdes, d'AINS ou d'anti-vitamines K. Le principal mécanisme d'interaction reste indirect : de nombreux produits OTC associent cholécalciférol et sels de calcium (carbonate, citrate), qui fixent la lévothyroxine dans l'intestin et diminuent son absorption de 20 à 25 %. Sur le plan pharmacodynamique, la vitamine D module les récepteurs VDR et l'immunité dans la thyroïdite de Hashimoto, sans preuve qu'elle potentialise directement l'action pharmacologique de la L-T4.",
  "mechanism_en": "Pure vitamin D3 does not chelate levothyroxine in the gastrointestinal lumen and has no established interaction with L-T4 deiodinases, glucuronidation, or sulfation pathways. In a 12-month prospective cohort of 210 adults, levothyroxine users achieved improved serum 25(OH)D with supplementation, unlike corticosteroid, NSAID, or vitamin K antagonist users. The primary interaction risk is indirect via formulation: many OTC vitamin D3 tablets are bundled with calcium carbonate or citrate, which bind L-T4 intraluminally and cut absorption by ~20–25%. Pharmacodynamically, vitamin D exerts VDR-mediated immunomodulatory effects relevant to Hashimoto's autoimmunity, without established direct potentiation of L-T4 receptor pharmacology.",
  "clinical_evidence_fr": "Dans l'essai randomisé D-Health (n=17 851 adultes ≥60 ans, 60 000 UI/mois de D3 pendant 4,1 ans médian), la vitamine D3 n'a pas réduit significativement l'incidence d'hypothyroïdie définie par l'initiation de lévothyroxine (1,5 % vs 1,7 % ; HR 0,89, IC95 % 0,71–1,12 ; femmes HR 0,78, IC95 % 0,58–1,06). Dans la thyroïdite de Hashimoto, deux méta-analyses d'essais de petite taille (862 et 652 patients) rapportent une baisse des anticorps anti-TPO et anti-TG surtout après plus de 12 semaines, avec forte hétérogénéité ; chez des femmes sous L-T4 (n=40), les cytokines inflammatoires ont toutefois diminué autant sous placebo que sous D3. Enfin, le calcium co-administré avec la L-T4 (1 200 mg/j) a fait passer la TSH moyenne de 1,6 à 2,7 mUI/L, avec TSH > normale chez 20 % des patients (max 7,8 mUI/L), et trois sels de calcium (500 mg) ont réduit l'absorption de L-T4 de 20–25 %.",
  "clinical_evidence_en": "In the randomized D-Health Trial (n=17,851 adults ≥60 yr, 60,000 IU/month vitamin D3, median 4.1 yr), supplementation did not significantly reduce incident hypothyroidism defined by first levothyroxine prescription (1.5% vs 1.7%; HR 0.89, 95% CI 0.71–1.12; women HR 0.78, 95% CI 0.58–1.06). In Hashimoto's thyroiditis, two meta-analyses of small RCTs (n=862 and n=652) report lower TPO-Ab and TG-Ab—chiefly beyond 12 weeks—with substantial heterogeneity; yet in 40 women already on L-T4, inflammatory cytokines declined in both vitamin D and placebo arms. By contrast, coadministered calcium carbonate (1,200 mg/day elemental Ca) raised mean TSH from 1.6 to 2.7 mIU/L (20% above normal; peak 7.8 mIU/L), and carbonate, citrate, and acetate (500 mg) each cut L-T4 absorption by ~20–25%.",
  "guidance_fr": "La lévothyroxine est un médicament de prescription à marge thérapeutique étroite : ne modifiez jamais votre posologie et ne débutez pas une forte dose de vitamine D3 sans en discuter avec votre médecin ou pharmacien. Points pratiques à aborder en consultation : vérifier systématiquement l'étiquette du complément pour écarter tout ajout de calcium, fer, magnésium ou multivitamines (en cas de présence, espacer la prise d'au moins 4 heures de la lévothyroxine, conformément aux recommandations usuelles). Maintenir une prise régulière de la lévothyroxine à jeun selon la prescription. Si une carence sévère en vitamine D est corrigée ou si un schéma à forte dose est instauré, le médecin pourra envisager un contrôle ultérieur de la TSH pour vérifier la stabilité de l'équilibre thyroïdien.",
  "guidance_en": "Levothyroxine is a narrow-therapeutic-index prescription hormone: never adjust your dose or start high-dose vitamin D3 without discussing it with your physician or pharmacist. Key points to review together include checking the supplement label for hidden calcium, iron, magnesium, or multivitamin minerals; if present, standard labeling advises separating them from levothyroxine by at least 4 hours. Keep levothyroxine timing consistent on an empty stomach as prescribed. When correcting pronounced vitamin D deficiency or starting a high-dose regimen, your clinician may consider routine follow-up TSH testing to confirm that thyroid replacement remains appropriately balanced.",
  "pmids": [
    "38206745",
    "34871506",
    "37698908",
    "36243929",
    "31071734",
    "41304971",
    "10838651",
    "21595516"
  ],
  "refs": [
    {
      "label": "Tang et al. 2023, Medicine: Vitamin D supplementation in Hashimoto's thyroiditis meta-analysis",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38206745/"
    },
    {
      "label": "Zhang et al. 2021, J Int Med Res: Vitamin D and thyroid autoimmunity markers meta-analysis",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34871506/"
    },
    {
      "label": "Waterhouse et al. 2023, Thyroid: D-Health RCT on vitamin D3 and incident hypothyroidism",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37698908/"
    },
    {
      "label": "Robat-Jazi et al. 2022, Iran J Allergy Asthma Immunol: Vitamin D3 RCT in L-T4-treated HT",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36243929/"
    },
    {
      "label": "Singh et al. 2000, JAMA: Calcium carbonate reduces levothyroxine absorption",
      "url": "https://pubmed.ncbi.nlm.nih.gov/10838651/"
    },
    {
      "label": "Zamfirescu & Carlson 2011, Thyroid: Calcium carbonate, citrate, acetate and L-T4 absorption",
      "url": "https://pubmed.ncbi.nlm.nih.gov/21595516/"
    }
  ]
}
```