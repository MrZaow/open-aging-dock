<!-- task_key=supplement_evidence_audit:tart_cherry_extract | type=supplement_evidence_audit | verdict=TIER_2 | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Tart Cherry Extract (*Prunus cerasus* L.) — **TIER_2**

### 1. Verdict & Grading Rationale
Tart cherry earns **TIER_2 (moderate/mixed human evidence; category: `inflammation`)**. RCT meta-analyses support a **modest serum CRP reduction** (GRADE moderate certainty) and **small-to-moderate exercise recovery gains**, plus **modest, heterogeneous serum urate lowering**. It does **not** reach Tier 1 because: (a) blood pressure, heart rate, hs-CRP, and IL-6 are null in the largest GRADE meta-analysis; (b) most pooled trials used **juice/concentrate**, whereas dry powder extracts have only tiny pilot RCTs (`n = 10` and `n = 13`); (c) no EFSA health claim is authorized; and (d) **no hard aging or longevity endpoints** (mortality, frailty, CVD events) exist.

### 2. Human Clinical Evidence vs. Preclinical Hype
| Domain | Human Evidence (Live-Verified PubMed) | Appraisal |
| :--- | :--- | :--- |
| **Exercise recovery** | Hill et al., 2021 (`33440334`, 14 studies): soreness ES `-0.44` (`-0.87, -0.02`), strength ES `-0.78` (`-1.11, -0.46`), power ES `-0.53` (`-0.77, -0.29`; jump `-0.82`), CRP `-0.46`, IL-6 `-0.35`; CK & TNF-α null. | Mostly juice/concentrate; useful for acute heavy blocks. |
| **Inflammation & BP** | Norouzzadeh et al., 2023 (`37809623`, 21 RCTs, GRADE): CRP WMD `-0.39 mg/L` (`-0.74, -0.05`, moderate certainty; `-0.19 mg/L` per +30 mL); TNF-α `-0.14 pg/mL` (very low). **BP, HR, hs-CRP, IL-6 null** (`P > 0.05`). | Modest CRP drop; no proven BP benefit. |
| **Serum uric acid** | Zhang et al., 2026 (`42242852`, 4 RCTs, 8 comparisons, `n = 392`): SMD `-0.22` (`-0.43, -0.01`), substantial heterogeneity. | Small, inconsistent pooled effect. |
| **Dry extract RCTs** | Hooper et al., 2021 (`34126996`, `n = 13`, 500 mg/d × 7 d): lower protein carbonyls, IP CK, 1 h CK-MB; preserved 24 h handgrip (`+1.7` vs `-2.0 kg`; note 3 h CK delta favored placebo). Jäger et al., 2026 (`41247121`, `n = 10`, 500 mg/d × 4 wk): day-28 CRP `-23.0%` (`-1.36 mg/L`) & urate `-37.4%` (`-2.62 mg/dL`, `p < 0.001`). | Tiny crossover pilots; Jäger 2026 is an outlier vs meta-analyses and needs replication. |
| **Sleep** | Pigeon et al., 2010 (`20438325`, `n = 15`): WASO reduced vs placebo; TST/efficiency/latency null. Losso et al., 2018 (`28901958`, `n = 8` completers, 2 × 240 mL/d juice): PSG TST `+84 min` (`P = 0.0182`), lower kynurenine/tryptophan & PGE2. | Tiny juice pilots; extract capsules unvalidated for sleep. |

*Preclinical separation:* Molecular docking on gout pathways (`42242852`), Caco-2 IDO inhibition by procyanidin B-2 (`28901958`), and vascular smooth muscle migration (`26163338`) are mechanistic leads, not proven human outcomes.

### 3. Oral Bioavailability & First-Pass Metabolism
Intact anthocyanins show very low human systemic exposure: Kay (2006, `19079881`) reported `Cmax` `1.4–592 nmol/L` at `0.5–4 h`, intact urinary recovery `0.03–4%`, `t1/2` `1.5–3 h`, and heavy phase II **glucuronidation, sulfation, and methylation** (68–80% excreted as metabolites). In gout patients given 60–120 mL concentrate, **cyanidin-3-glucosylrutinoside (C3GR)** showed dose-dependent plasma exposure modeled via popPK/IDR (Brunetti et al., 2023; `36843307`). After 30–60 mL concentrate in healthy men, **protocatechuic acid (PCA)** and **vanillic acid (VA)** peaked at `1–2 h` with traces at `8 h` (Keane et al., 2016; `26163338`), indicating catabolites likely drive systemic activity.

### 4. Safety, Regulatory Status, Adulteration & Interactions
- **EFSA / NIH Limits:** No Tolerable Upper Intake Level (UL) is established by EFSA or NIH. EFSA rejected Article 13(1) health claims for *Prunus cerasus* (EFSA J. 2010;8(2):1489 antioxidants; 1493 joint health).
- **Hepatotoxicity:** Not listed in NIH/NIDDK LiverTox as a recognized cause of clinically apparent DILI.
- **Form & Quality:** Juices/concentrates add sugars, calories, and polyols (mild GI upset); dry extracts avoid sugar load. Commercial extracts vary widely in anthocyanin content and face economic adulteration risks (e.g., *Aronia melanocarpa*, *Morus nigra*) bypassing pH-differential assays — prefer **HPLC-verified extracts** with batch CoAs.
- **Interactions & Training Context:** Dietary vitamin K is minimal and rarely alters warfarin INR; concentrated flavonoid extracts warrant INR monitoring with anticoagulants and awareness of theoretical mild CYP1A2/2C9/3A4 modulation with narrow-therapeutic-index drugs. Chronic high-dose antioxidant dosing may theoretically blunt hormetic training adaptations.

```json
{
  "id": "tart_cherry_extract",
  "tier": 2,
  "category": "inflammation",
  "name_fr": "Extrait de griotte (cerise acide)",
  "name_en": "Tart Cherry Extract",
  "subtitle_fr": "Prunus cerasus (Montmorency) — Polyphénols et anthocyanes pour l'inflammation de bas grade et la récupération",
  "subtitle_en": "Prunus cerasus (Montmorency) — Polyphenols & anthocyanins for low-grade inflammation and recovery",
  "verdict_fr": "Tier 2 (preuves humaines modérées à mitigées). Des méta-analyses d'essais randomisés montrent un bénéfice modeste sur la CRP sérique (certitude GRADE modérée : −0,39 mg/L) et un effet léger à modéré sur la récupération musculaire post-effort (courbatures, force, puissance). La baisse de l'acide urique reste modeste et hétérogène, tandis que la tension artérielle, la fréquence cardiaque, la hs-CRP et l'IL-6 ne changent pas significativement. Limite majeure : la majorité des preuves reposent sur le jus concentré plutôt que sur la poudre sèche standardisée, dont les essais restent très réduits (n = 10 à 13).",
  "verdict_en": "Tier 2 (moderate/mixed human evidence). RCT meta-analyses demonstrate a modest reduction in serum CRP (GRADE moderate certainty: −0.39 mg/L) and small-to-moderate improvements in post-exercise recovery (soreness, strength, power). Serum uric acid lowering is modest and highly heterogeneous, whereas blood pressure, heart rate, hs-CRP, and IL-6 are statistically null. Key caveat: most pooled trials used juice or concentrate rather than standardized dry powder capsules, where human RCT evidence remains limited to very small pilot trials (n = 10–13). No hard aging or longevity endpoints exist.",
  "profile_fr": "La griotte (Prunus cerasus L., souvent cultivar Montmorency) est une source alimentaire riche en anthocyanes (notamment cyanidine-3-glucosylrutinoside), en procyanidines (type B2), en acides phénoliques (chlorogénique, néochlorogénique) et en traces de mélatonine. Ce profil polyphénolique cible le stress oxydatif, l'inflammation de bas grade et le catabolisme du tryptophane. Les mécanismes observés in vitro (inhibition d'IDO, modulation vasculaire par des acides phénoliques) ne doivent toutefois pas être confondus avec des bénéfices cliniques établis chez l'humain. L'extrait sec vise à fournir ces polyphénols sans l'apport sucré du jus.",
  "profile_en": "Tart cherry (Prunus cerasus L., commonly Montmorency) supplies anthocyanins (predominantly cyanidin-3-glucosylrutinoside), procyanidins (such as B2), phenolic acids (chlorogenic and neochlorogenic), and trace melatonin. Its bioactives target oxidative stress, low-grade inflammation, and tryptophan catabolism. Preclinical and in vitro findings (such as IDO inhibition, molecular docking, or vascular smooth muscle modulation) must be kept distinct from proven human clinical efficacy. Low-calorie standardized extracts aim to replicate the polyphenol exposure of cherry juice without the accompanying sugar and calorie load.",
  "dose_form_fr": "Dans les essais de récupération et d'inflammation, la dose courante est de 30 mL de concentré de griotte 1 à 2 fois/jour (relation dose-réponse de −0,19 mg/L de CRP par tranche de 30 mL) ou 2 × 240 mL de jus/jour (sommeil). Les essais sur extrait sec standardisé utilisent 500 mg/jour pendant 7 jours à 4 semaines (Hooper 2021 ; Jäger 2026). L'extrait en gélule évite les sucres et calories du jus. En raison d'une forte variabilité commerciale et d'un risque d'adultération par des pigments moins chers (aronia, mûre noire), privilégier un extrait vérifié par HPLC avec certificat d'analyse par lot.",
  "dose_form_en": "Most clinical trials use 30 mL Montmorency concentrate once or twice daily (dose-response: −0.19 mg/L CRP per additional 30 mL) or 240 mL juice twice daily (sleep pilot trials). Trials of dry powdered extract use 500 mg/day for 7 days to 4 weeks (Hooper 2021; Jäger 2026). Capsules eliminate the sugar and calorie load of juice concentrates. Given wide inter-product variability in anthocyanin content and economic adulteration risk with cheaper pigments (e.g., aronia or black mulberry) bypassing basic colorimetric tests, prefer HPLC-verified extracts with batch-specific Certificates of Analysis.",
  "safety_fr": "Tolérance globalement bonne aux doses alimentaires et en cure courte. L'EFSA n'a pas fixé de limite supérieure tolérable (UL) ni autorisé d'allégation santé pour Prunus cerasus (avis 2010 sur les antioxydants et les articulations non validés). Le NIH ne définit pas d'UL et la base LiverTox ne recense pas la griotte comme cause reconnue de toxicité hépatique médicamenteuse (DILI). Effets indésirables possibles : troubles digestifs légers liés aux sucres/polyols des jus concentrés. Précaution théorique : prudence sous warfarine/anticoagulants ou médicaments à marge thérapeutique étroite (modulation modeste possible de CYP/hémostase).",
  "safety_en": "Generally well tolerated at food and short-term supplemental doses. Neither EFSA nor NIH establishes a Tolerable Upper Intake Level (UL) for tart cherry extract. EFSA rejected Article 13(1) health claims for Prunus cerasus (2010 opinions on antioxidants and joint health). LiverTox lists no monograph implicating tart cherry in clinically apparent drug-induced liver injury (DILI). Mild GI upset can occur with high-polyol/sugar juice volumes. Theoretical cautions include high-dose flavonoid extracts alongside warfarin/anticoagulants (INR monitoring) or narrow-therapeutic-index CYP substrates, plus potential blunting of training adaptations if overdosed chronically.",
  "human_evidence_fr": "Méta-analyse récupération (Hill 2021, 14 études) : léger gain sur les courbatures (ES −0,44), gain modéré sur la force (ES −0,78) et la puissance (ES −0,53 ; saut ES −0,82), faible baisse de CRP (ES −0,46) et d'IL-6 (ES −0,35), mais CK et TNF-α nuls. Méta-analyse GRADE (Norouzzadeh 2023, 21 ECR) : baisse de CRP (−0,39 mg/L, certitude modérée) et de TNF-α (−0,14 pg/mL, très faible) ; tension, FC, hs-CRP et IL-6 nuls. Urate (Zhang 2026, 4 ECR, n=392) : baisse modeste hétérogène (SMD −0,22). Poudre 500 mg/j : signaux positifs dans Hooper 2021 (n=13) et Jäger 2026 (n=10, −23 % CRP / −37 % urate à répliquer). Sommeil : petits pilotes jus (n=8 et n=15).",
  "human_evidence_en": "Exercise recovery meta-analysis (Hill 2021, 14 studies): small soreness reduction (ES −0.44), moderate strength (ES −0.78) and power gains (ES −0.53; jump ES −0.82), small CRP (ES −0.46) and IL-6 (ES −0.35) drops; CK and TNF-α null. GRADE meta-analysis (Norouzzadeh 2023, 21 RCTs): serum CRP −0.39 mg/L (moderate certainty), TNF-α −0.14 pg/mL (very low certainty); BP, HR, hs-CRP, and IL-6 null. Uric acid (Zhang 2026, 4 RCTs, n=392): modest heterogeneous drop (SMD −0.22). Powder 500 mg/day: small RCTs Hooper 2021 (n=13) and Jäger 2026 (n=10; −23% CRP, −37% urate — outlier needing replication). Sleep: tiny juice pilots (n=8, n=15).",
  "pk_liver_fr": "Les anthocyanes natives ont une biodisponibilité systémique très faible (excrétion urinaire intacte typique ~0,03–4 %, demi-vie d'élimination ~1,5–3 h) et subissent un fort métabolisme de phase II (glucuronidation, sulfatation, méthylation). Chez l'humain atteint de goutte (Brunetti 2023), la cyanidine-3-glucosylrutinoside (C3GR) atteint la plus forte concentration plasmatique de façon dose-dépendante après 60 ou 120 mL de concentré. Chez l'homme sain (Keane 2016), les acides phénoliques issus du catabolisme — acide protocatéchique (PCA) et acide vanillique — culminent à 1–2 h post-ingestion (traces à 8 h) et portent probablement une part clé de l'activité biologique.",
  "pk_liver_en": "Parent anthocyanins exhibit very low systemic bioavailability (typical intact urinary recovery ~0.03–4%, elimination half-life ~1.5–3 h) due to poor intestinal uptake and extensive first-pass phase II conjugation (glucuronidation, sulfation, methylation). In gout patients (Brunetti 2023), cyanidin-3-glucosylrutinoside (C3GR) achieved the highest dose-dependent plasma exposure following 60–120 mL concentrate. In healthy men (Keane 2016), phenolic acid catabolites—protocatechuic acid (PCA) and vanillic acid (VA)—peaked at 1–2 h post-ingestion (traces at 8 h), supporting metabolites rather than parent pigments as key systemic mediators.",
  "pmids": [
    "33440334",
    "37809623",
    "42242852",
    "41247121",
    "34126996",
    "26163338",
    "36843307",
    "28901958"
  ],
  "refs": [
    {
      "label": "Hill et al. (2021) — Exercise Recovery Meta-Analysis (PubMed 33440334)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33440334/"
    },
    {
      "label": "Norouzzadeh et al. (2023) — BP & Inflammation GRADE Meta-Analysis (PMC10559679)",
      "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC10559679/"
    },
    {
      "label": "Zhang et al. (2026) — Serum Uric Acid Meta-Analysis (PubMed 42242852)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42242852/"
    },
    {
      "label": "Jäger et al. (2026) — Extract Powder CRP & Urate RCT (PubMed 41247121)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41247121/"
    },
    {
      "label": "Keane et al. (2016) — Human Phenolic Acid Uptake (PubMed 26163338)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26163338/"
    },
    {
      "label": "NIH/NIDDK LiverTox Database (no tart cherry hepatotoxicity monograph)",
      "url": "https://www.ncbi.nlm.nih.gov/books/NBK547852/"
    }
  ]
}
```