<!-- task_key=atlas_expansion:otc:amino_peptides_mitochondrial:w2 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

## Expansion Summary (`amino_peptides_mitochondrial`, Wave 2)

This wave expands the OpenAgingLab OTC backlog with **12 novel candidates** balanced across all four theme pillars: **3 amino-acid derivatives**, **4 bioactive peptides**, **3 mitochondrial/bioenergetic cofactors**, and **2 organic acids / ketone-acid esters**. All 12 primary PMIDs were live-verified via NCBI E-utilities (`esummary.fcgi` and `efetch.fcgi`), confirming human MeSH indexing (`Humans=True`) and `Randomized Controlled Trial` or `Meta-Analysis` publication types.

### Portfolio Breakdown & Screening Guardrails

| Pillar | Candidate | Primary PMID | Design & Year | Primary Signal |
| :--- | :--- | :--- | :--- | :--- |
| Amino-acid derivative | Gamma-Glutamylcysteine (GGC) | 28131081 | RCT pilot (2017) | Direct GCL-bypassing GSH precursor; raises lymphocyte GSH |
| Amino-acid derivative | L-Ornithine L-Aspartate (LOLA) | 29762873 | Cochrane MA (2018) | Ammonia-lowering salt; possible HE benefit (very low certainty) |
| Amino-acid derivative | Sarcosine (N-Methylglycine) | 32122256 | MA of DB-RCTs (2020) | GlyT1/NMDA modulator; improves schizophrenia symptom scores |
| Bioactive peptide | Anserine (Beta-Alanyl-1-Methyl-L-Histidine) | 33472172 | RCT (2021) | HClO-scavenging dipeptide; attenuated MMSE decline in MCI |
| Bioactive peptide | Alpha-S1-Casein Hydrolysate (Lactium) | 39541860 | DB-RCT (2024) | Casein decapeptide; improved GSDS and PSG sleep latency |
| Bioactive peptide | Vicia Faba Peptide Network (PeptiStrong) | 37277162 | RCT (2023) | Higher remobilization myofibrillar MPS vs milk protein |
| Bioactive peptide | Silk Fibroin Enzymatic Hydrolysate | 29462997 | DB-RCT (2018) | Dose-dependent Rey-Kim memory gains (400–600 mg/day) |
| Mitochondrial cofactor | Disodium Adenosine 5'-Triphosphate (Oral ATP) | 28080323 | DB-RCT (2017) | Blunted post-exercise ATP drop & preserved sprint excitability |
| Mitochondrial cofactor | Stabilized Oral NADH | 15134388 | DB-RCT (2004) | Reduced coenzyme; preserved MDRS total score in probable AD |
| Mitochondrial cofactor | Fursultiamine (TTFD) | 27707509 | Crossover PK RCT (2016) | Lipophilic B1 cofactor; >300% plasma AUC vs thiamine nitrate |
| Organic acid / ester | Ketone Monoester (Beta-Hydroxybutyrate) | 34605026 | Crossover RCT (2021) | 14-day dosing raised carotid/vertebral flow and DSST score |
| Organic acid | Ferulic Acid | 29865227 | DB-RCT (2018) | Improved LDL-C, TG, MDA, oxLDL, hs-CRP, and TNF-alpha |

### De-duplication & Evidence Caveats

- **No overlap with `existing_sample` or core staples:** Excluded Oxaloacetate, Pantethine, Propionyl-L-Carnitine (and GPLC), Zinc L-Carnosine, Lactotripeptides (IPP/VPP), Tributyrin, S-Equol, Creatine, CoQ10/Ubiquinol, NR/NMN, ALA, Ca-AKG, GlyNAC, and likely wave-1/core entries (e.g., MitoQ, TUDCA). Free Ferulic Acid is chemically distinct from sterol-bound Gamma-Oryzanol esters.
- **Additional live-verified follow-on PMIDs for downstream monograph curation:** `38403493` (LOLA 2024 MHE meta-analysis: 6 RCTs, n=292; MHE reversal RR 2.264, OHE prevention RR 0.220), `39180989` (sarcosine 2024 MDD add-on RCT: n=60; MADRS delta −4.6 vs placebo, p=0.003), `36839344` (NPN_1 2023 DOMS RCT: 2.4 g/day, n=30; myostatin reduction p=0.006), `30971437` (inulin-propionate ester 2019 *Gut* crossover RCT improving HOMA2-IR), and `42402345` (propionic acid 2026 *Brain* Phase 2b RCT in MS lowering sNfL).
- **Methodological cautions:** Several candidates rely on small pilot trials (GGC n=9–14, ketone monoester n=14, NADH n=26, anserine n=30 analyzed). LOLA's Cochrane review graded evidence certainty as very low, with low-risk-of-bias subsets crossing unity. Fursultiamine PK (`27707509`) tested multivitamin matrices and showed summed total thiamine exposure within conventional bioequivalence limits vs benfotiamine. Sarcosine cognitive effects (`32122256`) were positive in direction but statistically nonsignificant (p=0.10).
- **Verification note:** All candidate PMIDs were checked directly against NCBI E-utilities; preliminary search-engine PMID mismatches were discarded prior to finalizing this slate.

```json
{
  "target": "otc",
  "candidates": [
    {
      "name": "Gamma-Glutamylcysteine (GGC)",
      "pmid": "28131081",
      "rationale": "Direct dipeptide glutathione precursor bypassing rate-limiting glutamate cysteine ligase; in a randomized human pilot crossover study (Redox Biol 2017), a single 2 g oral dose raised lymphocyte GSH by 53±47% within 90 min (n=14, p<0.01)"
    },
    {
      "name": "L-Ornithine L-Aspartate (LOLA)",
      "pmid": "29762873",
      "rationale": "Ammonia-lowering amino-acid derivative salt evaluated across 36 RCTs (29 with data, n=1,891) in a 2018 Cochrane systematic review and meta-analysis, suggesting possible benefits on hepatic encephalopathy (RR 0.70, 95% CI 0.59–0.83) and"
    },
    {
      "name": "Sarcosine (N-Methylglycine)",
      "pmid": "32122256",
      "rationale": "Endogenous glycine derivative acting as a GlyT1 inhibitor and NMDA receptor modulator; a 2020 meta-analysis of 7 double-blind RCTs (n=326) found significant improvement in overall schizophrenia clinical symptoms (SMD=0.51, p<0.01), while"
    },
    {
      "name": "Anserine (Beta-Alanyl-1-Methyl-L-Histidine)",
      "pmid": "33472172",
      "rationale": "Methylated carnosine dipeptide and HClO scavenger distinct from L-carnosine and zinc L-carnosine; in a 12-week RCT in older adults with MCI (500 mg/day, n=36 enrolled / 30 analyzed), MMSE change improved vs placebo (+1.9±2.0 vs 0±2.8,"
    },
    {
      "name": "Alpha-S1-Casein Hydrolysate (Lactium)",
      "pmid": "39541860",
      "rationale": "Bioactive dairy decapeptide distinct from antihypertensive lactotripeptides (IPP/VPP); in a 4-week double-blind RCT in chronic insomnia (600 mg/day for 2 weeks then 300 mg/day, n=36), supplementation reduced GSDS scores (p=0.045) and"
    },
    {
      "name": "Vicia Faba Peptide Network (PeptiStrong)",
      "pmid": "37277162",
      "rationale": "AI-identified fava bean bioactive peptide hydrolysate (NPN_1); in a randomized trial of 30 young men undergoing 7-day immobilization and 14-day remobilization (10 g twice daily vs milk protein), quadriceps CSA changes did not differ, but"
    },
    {
      "name": "Silk Fibroin Enzymatic Hydrolysate",
      "pmid": "29462997",
      "rationale": "Enzymatically hydrolyzed silk fibroin peptide complex; in a 3-week double-blind placebo-controlled trial in healthy adults (mean age ~55 y; 0, 280, 400, or 600 mg/day), supplementation yielded dose-dependent gains in Rey-Kim Memory"
    },
    {
      "name": "Disodium Adenosine 5'-Triphosphate (Oral ATP)",
      "pmid": "28080323",
      "rationale": "Bioenergetic nucleotide cofactor administered orally at 400 mg/day for 2 weeks in a double-blind RCT (n=42 healthy men), preventing post-exercise ATP/ADP/AMP drops (p<0.05), preserving muscle excitability in late sprint bouts, and"
    },
    {
      "name": "Stabilized Oral NADH",
      "pmid": "15134388",
      "rationale": "Reduced nicotinamide adenine dinucleotide mitochondrial coenzyme distinct from NR/NMN precursors; in a 6-month matched-pairs double-blind RCT in probable Alzheimer's disease (10 mg/day, n=26), treated subjects showed higher total MDRS"
    },
    {
      "name": "Fursultiamine (TTFD)",
      "pmid": "27707509",
      "rationale": "Lipophilic disulfide derivative of thiamine supporting mitochondrial pyruvate and alpha-ketoglutarate dehydrogenase cofactors; in two randomized single-dose crossover PK trials (n=24/study, healthy men, multivitamin formulations), plasma"
    },
    {
      "name": "Ketone Monoester (Beta-Hydroxybutyrate)",
      "pmid": "34605026",
      "rationale": "Oral beta-hydroxybutyrate organic-acid ester providing an alternative mitochondrial fuel; in a 14-day double-blind crossover RCT in adults with obesity (n=14, mean age 56±12 y, 12 g thrice daily), supplementation increased common carotid"
    },
    {
      "name": "Ferulic Acid",
      "pmid": "29865227",
      "rationale": "Free hydroxycinnamic phenolic organic acid distinct from sterol-bound gamma-oryzanol esters; in a 6-week double-blind RCT in hyperlipidemic adults (1,000 mg/day, n=48), ferulic acid lowered LDL-C (−9.3%), triglycerides (−12.1%), MDA"
    }
  ]
}
```