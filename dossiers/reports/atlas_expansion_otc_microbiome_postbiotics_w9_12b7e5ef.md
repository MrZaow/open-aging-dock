<!-- task_key=atlas_expansion:otc:microbiome_postbiotics:w9 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

### Scope & Deduplication Strategy (Wave 9 — Microbiome & Postbiotics)
To avoid overlap with existing atlas entries (e.g., HAMSAB, *Clostridium butyricum* CBM 588, heat-killed *B. lactis* CECT 8145/HT-BPL1, lactotripeptides IPP/VPP, rice bran arabinoxylan MGN-3, soluble corn fiber, *Aureobasidium pullulans* beta-glucan) and common staples, Wave 9 targets 12 structurally and mechanistically distinct OTC interventions across all five sub-themes, each anchored to a live-verified human PubMed clinical trial via NCBI E-utilities (`esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi`).

### Evidence Synthesis by Sub-Theme
- **SCFA Ester (1):** **Inulin-Propionate Ester (IPE)** (PMID 30971437; companion weight-regulation RCT PMID 25500202) delivers propionate selectively to the human colon, improving HOMA2 insulin resistance and reducing systemic IL-8 vs cellulose, distinguishing it from HAMSAB and bulk inulin.
- **Precision Prebiotic Fibers (3):** **Carrot Rhamnogalacturonan-I (cRG-I)** (PMID 36296939; gut-microbiota RCT PMID 41011488) is a carrot pectic polysaccharide supporting innate antiviral interferon/NK responses. **Chitin-Glucan** (PMID 35614185; OxLDL RCT PMID 22948945) is an *Aspergillus niger* insoluble fiber improving postprandial glycemia in high-H2 responders. **Arabinoxylan-Oligosaccharides (AXOS)** (PMID 30827722; CKD uremic-solute trial PMID 27100399) is a wheat-bran oligomer boosting *Bifidobacterium* and butyrate producers, though lipid/glucose markers were unchanged in the 2020 crossover trial.
- **Postbiotics & Fermentates (3):** **Dried *Saccharomyces cerevisiae* Fermentate (EpiCor)** (PMID 20180695) lowered cold/flu incidence in nonvaccinated adults. **Heat-Killed *Lactococcus lactis* Plasma (JCM 5805)** (PMID 30071871; mild COVID-19 RCT PMID 41138036) directly activates plasmacytoid dendritic cells and lowered cumulative URTI and fatigue days. **Heat-Treated *Lactiplantibacillus plantarum* OLL2712** (PMID 38454743; earlier RCT PMID 32023901) preserved glycemic control (HbA1c) in prediabetic adults relative to conventional yogurt.
- **Specific Probiotic Strains (4):** ***L. plantarum* TWK10** (PMID 34361902) improved muscle strength, gait speed, and balance in frail older adults (18 weeks). ***B. animalis* subsp. *lactis* GCL2505** (PMID 27867803) reduced CT-measured visceral fat area. ***Limosilactobacillus reuteri* NCIMB 30242** (PMID 22990854) uses bile salt hydrolase activity to lower LDL-C, apoB-100, hs-CRP, and plant sterol absorption. ***B. bifidum* BGN4 + *B. longum* BORI** (PMID 32300799; IPA metabolomics follow-up PMID 37150125) enhanced mental flexibility, stress scores, and serum BDNF in adults ≥65 years.
- **Fermented-Food Metabolite (1):** **Ginsenoside Compound K (CK-30)** (PMID 33884767) is a fermentation-derived monoglycosylated ginsenoside delivering >100-fold higher plasma exposure than unfermented red ginseng extract.

### Key Evidence Limitations
Several trials are small/exploratory (IPE n=12, Chitin-Glucan n=15, TWK10 n=42 completers), CK-30 evidence cited is a human pharmacokinetic crossover rather than an aging efficacy endpoint, and AXOS/Chitin-Glucan showed selective rather than universal cardiometabolic changes. Follow-on evidence audits should prioritize independent replication, dose standardization, and safety in older multimorbid adults.

```json
{
  "target": "otc",
  "candidates": [
    {
      "name": "Inulin-Propionate Ester (IPE)",
      "pmid": "30971437",
      "rationale": "In a randomized double-blind crossover trial in 12 adults with overweight/obesity (20 g/day for 42 days each), colonic propionate delivery via IPE improved HOMA2 insulin resistance versus cellulose (1.23 vs 1.59, p=0.001) and lowered"
    },
    {
      "name": "Carrot Rhamnogalacturonan-I (cRG-I)",
      "pmid": "36296939",
      "rationale": "In a randomized rhinovirus-16 challenge trial in healthy volunteers, this carrot-derived pectic polysaccharide prebiotic accelerated local innate immune and antiviral interferon responses, enhanced ex vivo TLR3-stimulated blood and NK-cell"
    },
    {
      "name": "Chitin-Glucan (Aspergillus niger Fiber)",
      "pmid": "35614185",
      "rationale": "In a double-blind crossover trial in 15 adults at cardiometabolic risk (4.5 g/day for 3 weeks), this insoluble fungal copolymer fiber altered gut microbiota taxa and lowered postprandial glycemia (in higher baseline H2 producers) and"
    },
    {
      "name": "Arabinoxylan-Oligosaccharides (AXOS)",
      "pmid": "30827722",
      "rationale": "In a 12-week randomized crossover trial (27 completers, 10.4 g/day wheat-bran AXOS), AXOS shifted gut beta-diversity (p<0.02), increased Bifidobacterium (p<0.01), and raised butyrate-producing taxa (p<0.05), though lipid and glucose"
    },
    {
      "name": "Dried Saccharomyces cerevisiae Fermentate (EpiCor)",
      "pmid": "20180695",
      "rationale": "In a 12-week randomized double-blind placebo-controlled trial in 116 nonvaccinated adults (500 mg/day), this yeast-based postbiotic fermentate significantly lowered cold and flu-like symptom incidence (p=0.01), with no statistically"
    },
    {
      "name": "Heat-Killed Lactococcus lactis Plasma (JCM 5805)",
      "pmid": "30071871",
      "rationale": "In a 13-day randomized placebo-controlled trial in 51 male athletes (100 billion heat-killed cells/day), LC-Plasma elevated plasmacytoid dendritic cell CD86 maturation markers (p=0.013) and reduced cumulative URTI days (p=0.028) and"
    },
    {
      "name": "Heat-Treated Lactiplantibacillus plantarum OLL2712",
      "pmid": "38454743",
      "rationale": "In a 12-week double-blind RCT in 148 adults with prediabetes (HbA1c 5.6%-6.4%), yogurt containing >5×10^9 heat-treated OLL2712 cells reduced HbA1c significantly more than conventional yogurt at weeks 12 (p=0.014) and 16 (p=0.006),"
    },
    {
      "name": "Lactiplantibacillus plantarum TWK10",
      "pmid": "34361902",
      "rationale": "In an 18-week double-blind RCT in frail older adults (55 randomized, 42 completers; 2×10^10 or 6×10^10 CFU/day), TWK10 tended to preserve muscle mass and significantly improved handgrip strength, lower-limb strength, gait speed, and"
    },
    {
      "name": "Bifidobacterium animalis subsp. lactis GCL2505",
      "pmid": "27867803",
      "rationale": "In a 12-week double-blind RCT in 137 Japanese adults (BMI 23-30 kg/m^2), daily fermented milk containing B. lactis GCL2505 increased fecal bifidobacteria and significantly reduced CT-measured abdominal visceral fat area (but not"
    },
    {
      "name": "Limosilactobacillus reuteri NCIMB 30242",
      "pmid": "22990854",
      "rationale": "In a 9-week multicenter double-blind RCT (127 completers), bile salt hydrolase-active L. reuteri NCIMB 30242 capsules lowered LDL-C by 11.64% (p<0.001), apoB-100 by 8.41%, hs-CRP by 1.05 mg/L, fibrinogen by 14.25%, and plant sterol"
    },
    {
      "name": "Bifidobacterium bifidum BGN4 and B. longum BORI",
      "pmid": "32300799",
      "rationale": "In a 12-week multicenter double-blind RCT in 63 healthy community-dwelling older adults (>=65 years), this probiotic combination reduced inflammation-associated gut bacteria, improved mental flexibility and stress scores, and increased"
    },
    {
      "name": "Ginsenoside Compound K (Fermented Red Ginseng)",
      "pmid": "33884767",
      "rationale": "In a randomized 2x2 crossover human pharmacokinetic study comparing fermented Compound K preparation CK-30 to 2.94 g red ginseng extract, CK-30 shortened median Tmax from 10.0 to 3.0 hours and boosted Compound K Cmax 118.3-fold and"
    }
  ]
}
```