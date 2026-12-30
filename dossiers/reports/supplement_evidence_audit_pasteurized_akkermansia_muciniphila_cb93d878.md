<!-- task_key=supplement_evidence_audit:pasteurized_akkermansia_muciniphila | type=supplement_evidence_audit | verdict=TIER_2 | by=@MrZaow (gemini-pro) -->

## Verdict: TIER_2 (Promising, Conditional Human Evidence)

Pasteurized *Akkermansia muciniphila* is a heat-inactivated gut postbiotic (typically strain **MucT**, <10 CFU/g viable) positioned for cardiometabolic health, weight-loss maintenance, and healthy aging. Across **4 double-blind, placebo-controlled human RCTs (n = 364: 32 Depommier completers + 90 + 142 + 100)**, it demonstrates genuine clinical signals and strong regulatory safety, but falls short of Tier 1 because the largest metabolic syndrome trial missed its intention-to-treat (ITT) primary endpoint, follow-up does not exceed 24 weeks, no RCT meta-analysis exists, and hard cardiovascular or longevity outcomes remain untested.

### 1. Human Clinical Evidence (RCTs & Reviews)
- **Mount et al., *Nat Med* 2026 (PMID `42120725`, NCT05417360, n = 90):** Overweight/obese adults completed an 8-week low-energy diet (≥8% weight loss) followed by 24 weeks of ad libitum healthy eating with daily pasteurized MucT or placebo. The primary endpoint was met: MucT reduced weight regain (**1.2 ± 0.7 kg vs 3.2 ± 0.4 kg**, P = 0.012) and preserved greater net weight loss from baseline (**3.1 ± 0.7 kg** difference, P = 0.009). Baseline *Akkermansia* spp. abundance tracked cardiometabolic response. No treatment-related serious adverse events occurred.
- **Suenaert et al., *Gut Microbes* 2026 (PMID `42343233`, NCT05114018, n = 142):** Multicenter (Ireland/Germany) 4-month DB-RCT administering **30 billion (3×10^10) cells/day** pasteurized MucT in adults with metabolic syndrome. Crucially, the **ITT primary endpoint (whole-body insulin sensitivity via Matsuda index) did NOT differ from placebo**. Exploratory 3-month analyses suggested HOMA-based hepatic insulin sensitivity gains in prediabetic (+12%, p = 0.05) and ≥63 y (p = 0.05) subgroups, higher post-OGTT GLP-1 excursion (p < 0.01), and—specifically in low baseline *Akkermansia* carriers—improved Matsuda/HOMA-S, GLP-1 (p < 0.05), and reduced trunk fat (p < 0.05).
- **Depommier et al., *Nat Med* 2019 (PMID `31263284`, NCT02637115, 40 enrolled / 32 completed):** 3-month proof-of-concept RCT of **10^10 cells/day** live or pasteurized *A. muciniphila*. Pasteurized cells improved insulin sensitivity (**+28.62 ± 7.02%**, P = 0.002), insulinemia (**−34.08 ± 7.12%**, P = 0.006), and total cholesterol (**−8.68 ± 2.38%**, P = 0.02), with non-significant trends for body weight (−2.27 kg, P = 0.091) and reduced blood markers of liver dysfunction and inflammation.
- **Kang et al., *Nutrients* 2024 (PMID `39683431`, n = 100, age ≥60 y):** 12-week DB-RCT of **1.0×10^10 cells/day** pasteurized strain **HB05 (HB05P)** improved left leg extensor peak torque (p = 0.0103), peak torque/body weight (p = 0.0052), and serum follistatin (p = 0.0063), without notable safety issues. Results are strain-specific and await independent replication.
- **Excluded Pre-fetched Hits:** Protocol `41163054` (no outcomes yet) and veterinary/animal studies (`42600415` dogs, `39357628` zebrafish, `42577769`/`42552662`/`42184754`/`39770686` mice) were excluded from human efficacy grading. No human RCT meta-analysis was found.

### 2. Oral Bioavailability, Mechanism & Hepatic First-Pass
Pasteurized *A. muciniphila* acts as a non-viable luminal postbiotic, so **classical oral bioavailability, plasma Cmax, and hepatic CYP450 first-pass metabolism do not apply**. Plovier et al. (*Nat Med* 2017, PMID `27892954`) showed that pasteurization preserves the outer-membrane protein **Amuc_1100**, which engages epithelial and immune **TLR2** receptors locally to strengthen gut tight junctions and limit lipopolysaccharide (LPS) translocation toward the portal vein (gut–liver axis). Overall gut microbiome structure remains largely unaltered in humans.

### 3. Regulatory Limits, LiverTox & Safety
- **EFSA Upper Intake Limits:** Novel Food opinion 2021 (PMID `34484452`, Reg. EU 2022/168) cleared pasteurized *A. muciniphila* up to **3.4×10^10 cells/day** in adults (UF = 200 on 90-day rat NOAEL; viable cells <10 CFU/g). Extension opinion 2025 (PMID `41018002`) cleared **2.1×10^10 cells/day** (12–<14 y) and **3.0×10^10 cells/day** (14–<18 y), but explicitly concluded **safety in pregnant and lactating women is NOT established**. No NIH ODS UL applies.
- **Toxicology & Hepatotoxicity:** Strain YGMCC2645 toxicology (PMID `41539619`) showed no AMR/virulence genes, acute rat LD50 >10.0 g/kg BW, negative genotoxicity, and no 90-day or teratogenic toxicity. No NIH LiverTox monograph exists and no hepatotoxicity signal appeared in human trials.
- **Drug Interactions & Gaps:** Formal CYP450/DDI studies are absent. Given potential GLP-1/insulin-sensitivity modulation and limited data in severely immunocompromised hosts, clinical monitoring is prudent alongside metformin, GLP-1 receptor agonists, or immunosuppression.

```json
{
  "id": "pasteurized_akkermansia_muciniphila",
  "tier": 2,
  "category": "cardio",
  "name_fr": "Akkermansia muciniphila pasteurisée",
  "name_en": "Pasteurized Akkermansia muciniphila",
  "subtitle_fr": "Postbiotique intestinal (souche MucT / HB05) — maintien pondéral et sensibilité à l'insuline",
  "subtitle_en": "Inactivated gut postbiotic (MucT / HB05) — weight-loss maintenance and insulin sensitivity",
  "verdict_fr": "Niveau 2 (Preuves humaines prometteuses mais conditionnelles). Quatre ECR en double aveugle (n=364) montrent un bénéfice sur le maintien de la perte de poids à 24 semaines (Nat Med 2026), la sensibilité à l'insuline dans un essai pilote (Nat Med 2019) et la force musculaire chez les ≥60 ans (HB05P), mais le plus grand ECR multicentrique (n=142) a manqué son critère principal en ITT (indice de Matsuda). Sécurité réglementaire solide (EFSA jusqu'à 3,4×10¹⁰ cellules/j), sans méta-analyse ni critères cliniques durs de longévité ou cardiovasculaires.",
  "verdict_en": "Tier 2 (Promising yet conditional human evidence). Four double-blind RCTs (n=364) support reduced 24-week weight regain (Nat Med 2026), improved insulin sensitivity in a pilot study (Nat Med 2019), and leg strength in adults ≥60 y (HB05P), but the largest multicenter metabolic syndrome RCT (n=142) missed its ITT primary endpoint (Matsuda index). Regulatory safety is well established (EFSA up to 3.4×10¹⁰ cells/day), yet meta-analyses and hard long-term cardiovascular or aging endpoints are absent.",
  "profile_fr": "Postbiotique issu de la bactérie commensale Akkermansia muciniphila inactivée par la chaleur (pasteurisée, <10 UFC/g viable). La pasteurisation préserve et expose la protéine membranaire thermostable Amuc_1100, qui active localement le récepteur TLR2 de la muqueuse intestinale pour renforcer les jonctions serrées, limiter l'endotoxémie métabolique (LPS) et moduler la signalisation GLP-1 et lipidique. Les essais humains utilisent surtout la souche MucT (également évaluée par l'EFSA) et, plus récemment, la souche HB05 (HB05P).",
  "profile_en": "Heat-inactivated (pasteurized, <10 CFU/g viable) postbiotic derived from the human gut commensal Akkermansia muciniphila. Pasteurization stabilizes and exposes the outer-membrane protein Amuc_1100, which signals locally via intestinal epithelial and immune TLR2 to reinforce tight junctions, attenuate metabolic endotoxemia (LPS), and modulate GLP-1 and lipid homeostasis. Human RCTs primarily use strain MucT (the EFSA-assessed reference strain), alongside strain HB05 (HB05P) in one older-adult trial.",
  "dose_form_fr": "Forme : gélules de cellules entières pasteurisées (souche MucT en UE, autorisée par le règlement (UE) 2022/168 ; viables <10 UFC/g). Doses étudiées dans les ECR : 1×10¹⁰ cellules/j (Depommier 2019 ; HB05P Kang 2024) à 3×10¹⁰ cellules/j (30 milliards, Suenaert 2026), durant 12 à 24 semaines. Limite haute EFSA (Novel Food) : 3,4×10¹⁰ cellules/j chez l'adulte (2021) ; extension 2025 : 2,1×10¹⁰ (12–<14 ans) et 3,0×10¹⁰ cellules/j (14–<18 ans). Aucune UL NIH ODS établie.",
  "dose_form_en": "Form: oral capsules of heat-pasteurized whole cells (MucT authorized in the EU under Regulation (EU) 2022/168; viable cells <10 CFU/g). RCT doses range from 1×10¹⁰ cells/day (Depommier 2019; HB05P Kang 2024) to 3×10¹⁰ cells/day (30 billion, Suenaert 2026) over 12–24 weeks. EFSA Novel Food safe maximum: 3.4×10¹⁰ cells/day for adults (2021 opinion); 2025 extension sets 2.1×10¹⁰ (12–<14 y) and 3.0×10¹⁰ cells/day (14–<18 y). No NIH ODS Tolerable Upper Intake Level exists.",
  "safety_fr": "Tolérance favorable dans les 4 ECR humains (aucun événement indésirable grave lié au traitement). Absence de monographie LiverTox (complément/postbiotique non médicamenteux) et aucun signal d'hépatotoxicité : baisse des marqueurs hépatiques et inflammatoires dans l'essai pilote de 2019. Toxicologie préclinique rassurante (NOAEL 90 j rat, facteur d'incertitude 200 ; YGMCC2645 sans gènes de virulence/résistance, DL50 >10 g/kg). Contre-indication prudente : grossesse et allaitement (sécurité non établie selon l'EFSA 2025). Aucun essai formel d'interactions CYP450 ; suivi recommandé avec antidiabétiques (ex. metformine, agonistes GLP-1) ou immunodépression sévère.",
  "safety_en": "Well tolerated across all 4 human RCTs with no treatment-related serious adverse events. No NIH LiverTox monograph exists (non-drug postbiotic), and no hepatotoxicity signal has been reported; blood markers of liver dysfunction and inflammation decreased in the 2019 pilot trial. Toxicology is reassuring (90-day rat NOAEL with UF=200; strain YGMCC2645 lacks AMR/virulence genes, acute LD50 >10 g/kg, non-genotoxic). EFSA (2025) states safety is not established in pregnancy or lactation. Formal CYP450 DDI studies are lacking; monitor alongside glucose-lowering drugs (e.g., metformin, GLP-1 agonists) or severe immunosuppression.",
  "human_evidence_fr": "1) Depommier 2019 (Nat Med, NCT02637115, n=32 complétés, 3 mois, 10¹⁰/j) : vs placebo, sensibilité à l'insuline +28,62 % (P=0,002), insulinémie −34,08 % (P=0,006), cholestérol total −8,68 % (P=0,02) ; poids −2,27 kg (P=0,091). 2) Mount 2026 (Nat Med, NCT05417360, n=90, 8 sem. régime + 24 sem. MucT) : reprise pondérale réduite (1,2±0,7 vs 3,2±0,4 kg, P=0,012) ; perte nette supérieure de 3,1±0,7 kg (P=0,009). 3) Suenaert 2026 (Gut Microbes, NCT05114018, n=142, 4 mois, 30 milliards/j) : critère principal (Matsuda, ITT) NON significatif ; exploratoire à 3 mois : sensibilité hépatique HOMA (prédiabète/≥63 ans, p=0,05), GLP-1 (p<0,01) et Matsuda/HOMA-S + graisse tronculaire si faible Akkermansia basale (p<0,05). 4) Kang 2024 (Nutrients, n=100 ≥60 ans, HB05P) : force extenseurs jambe gauche (p=0,0103) et follistatine (p=0,0063). Aucune méta-analyse d'ECR.",
  "human_evidence_en": "1) Depommier 2019 (Nat Med, NCT02637115, n=32 completers, 3 mo, 10¹⁰/day): vs placebo, insulin sensitivity +28.62% (P=0.002), insulinemia −34.08% (P=0.006), total cholesterol −8.68% (P=0.02); weight −2.27 kg (P=0.091, NS trend). 2) Mount 2026 (Nat Med, NCT05417360, n=90, 8-wk diet + 24-wk MucT): lower weight regain (1.2±0.7 vs 3.2±0.4 kg, P=0.012); greater net weight loss (3.1±0.7 kg diff., P=0.009). 3) Suenaert 2026 (Gut Microbes, NCT05114018, n=142, 4 mo, 30B/day): ITT primary endpoint (Matsuda index) was NULL; exploratory 3-mo gains in HOMA hepatic sensitivity (prediabetes/≥63 y, p=0.05), GLP-1 (p<0.01), and Matsuda/HOMA-S plus trunk fat in low baseline Akkermansia (p<0.05). 4) Kang 2024 (Nutrients, n=100 ≥60 y, 12 wk HB05P): leg extensor peak torque (p=0.0103) and follistatin (p=0.0063) improved. No RCT meta-analysis exists.",
  "pk_liver_fr": "Contrairement aux petites molécules orales, les cellules pasteurisées d'A. muciniphila ne sont pas absorbées en tant qu'entités intactes : pas de biodisponibilité plasmatique classique, de Cmax ni de métabolisme hépatique de premier passage CYP450 applicable. L'action est locale dans le mucus intestinal (interaction Amuc_1100–TLR2) avant dégradation protéolytique et élimination fécale. En renforçant la barrière épithéliale, le postbiotique réduit le flux portal de LPS vers l'axe intestin-foie sans modifier la structure globale du microbiote. Les limites d'âge et d'exposition reposent sur la toxicologie orale de 90 jours (EFSA 2021/2025) et non sur la clairance plasmatique.",
  "pk_liver_en": "Unlike absorbed small-molecule drugs, heat-inactivated A. muciniphila cells are not systemically absorbed intact; classical oral bioavailability, plasma Cmax, and hepatic CYP450 first-pass metabolism do not apply. Bioactive fragments (notably thermostable Amuc_1100) act locally along the intestinal mucus layer via TLR2 signaling before luminal degradation and fecal excretion. By tightening the epithelial barrier, the postbiotic modulates gut–liver axis LPS translocation while leaving overall gut microbiome architecture largely unchanged. Exposure caps rely on 90-day oral toxicology (EFSA 2021/2025) rather than systemic pharmacokinetics.",
  "pmids": [
    "42120725",
    "42343233",
    "31263284",
    "39683431",
    "34484452",
    "41018002",
    "27892954",
    "41539619"
  ],
  "refs": [
    {
      "label": "Mount et al., Nat Med 2026 — Weight loss maintenance RCT (NCT05417360)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42120725/"
    },
    {
      "label": "Suenaert et al., Gut Microbes 2026 — Metabolic syndrome RCT (NCT05114018)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42343233/"
    },
    {
      "label": "Depommier et al., Nat Med 2019 — Pilot insulin sensitivity RCT (NCT02637115)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31263284/"
    },
    {
      "label": "Kang et al., Nutrients 2024 — Older-adult HB05P strength RCT",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39683431/"
    },
    {
      "label": "EFSA NDA Panel, EFSA J 2021 — Novel Food safety (3.4e10 cells/day)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34484452/"
    },
    {
      "label": "EFSA NDA Panel, EFSA J 2025 — Extension of use (adolescents / pregnancy)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41018002/"
    }
  ]
}
```