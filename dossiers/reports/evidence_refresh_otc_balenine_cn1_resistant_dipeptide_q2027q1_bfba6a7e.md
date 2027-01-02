<!-- task_key=evidence_refresh:otc:balenine_cn1_resistant_dipeptide:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 3)

Live NCBI PubMed (`esearch.fcgi`, `esummary.fcgi`, `efetch.fcgi`), Europe PMC, and ClinicalTrials.gov checks conducted on 2027-01-02 identified **no new 2024–2026 PubMed-indexed human RCTs, meta-analyses, or FDA/EFSA safety alerts** specifically evaluating purified balenine (ophidine). The existing Tier 3 classification remains appropriate.

### 1. Status of Current Evidence Base (`current_pmids`)
- **Human PK & Acute Efficacy (unchanged):** Only two PubMed-indexed human interventional studies exist, both from 2023. `37081019` (de Jager et al., *Sci Rep* 2023; n=6, 1–4–10 mg/kg) confirmed superior systemic stability over carnosine/anserine (half-life 34.9 ± 14.6 min; 29.1× carnosine, 16.3× anserine; Cmax 28 µM at 10 mg/kg), though CN1 activity remained negatively correlated with half-life (ρ = -0.829, p = 0.0583), Cmax (r = -0.938, p = 0.0372), and iAUC (r = -0.825, p = 0.0433). `36623508` (de Jager et al., *Int J Sport Nutr Exerc Metab* 2023; n=20, 10 mg/kg) showed null acute effects on peak power (p = 0.3553), peak torque (p = 0.3169), 4-km TT (p = 0.8566), 20-km TT (p = 0.2660), acid-base markers, and mental performance.
- **Recent Preclinical & Review Coverage (already indexed):** `40077698` (*Nutrients* 2025 narrative review), `39496731` (*Sci Rep* 2024 methylglyoxal barrier protection), `39684544` (*Int J Mol Sci* 2024 *C. elegans* whale meat extract), and `41999927` (*Biochim Biophys Acta Gen Subj* 2026 intranasal balenine in MPTP mouse Parkinson's model) are already captured alongside `35621964` (*Mar Drugs* 2022) and `11281261` (2000).
- **Non-PubMed / Registry Check:** ClinicalTrials.gov v2 returned no active or newly posted trials specifically testing purified balenine or ophidine (matches were carnosine, chicken extract, or pes anserine studies). Web search noted one older 2023 non-PubMed trial on balenine-containing whale meat extract in adults aged 60–79 (Hirabayashi et al., *Biomedical Journal of Scientific & Technical Research*, 2023); as a pre-2024 non-PubMed paper it does not justify upgrading Tier 3.

### 2. Newly Verified PMIDs Added (`new_pmids`)
- **`42341666`** (Hosokawa et al., *Food Chem*, 2026 Sep 15; DOI: 10.1016/j.foodchem.2026.150103): Heating model systems and foods at 120 °C for 4 h converts balenine into **acryloyl-Nτ-methyl-histidine**, detected in processed meats and commercial IDP-containing supplements. Notably, acrylamide was **not** detected below 150 °C, arguing against IDPs acting as acrylamide precursors under typical cooking conditions, though thermal degradation merits consideration for supplement stability and bioavailability.
- **`40523653`** (*Obes Rev*, 2025 Nov; DOI: 10.1111/obr.13965): Systematic scoping review of histidine-containing dipeptides (HCDs) in obesity and cardiometabolic health (10,973 articles screened; 121 included; literature through Dec 2023). Confirms evidence is predominantly preclinical and carnosine-focused, with limited human RCTs.
- **`40408835`** (Ozaki et al., *J Chromatogr B*, 2025 Aug 1; DOI: 10.1016/j.jchromb.2025.124660): Establishes rapid (<10 min) underivatized PBr-column LC-MS quantification for carnosine, anserine, and **balenine** (recoveries 100.0%–113.5%; matrix effects 95.5%–109.6%), relevant for QC and standardization.
- **`41901174`** (Shiotani et al., *Nutrients*, 2026 Mar 21; DOI: 10.3390/nu18060999): Class-level CN1 translational study administering chicken-derived anserine/carnosine (1000 mg/kg, *not* purified balenine) to golden hamsters (>10× human plasma CN1 activity). Reinforces why non-CN1 rodent models cannot directly predict human oral IDP exposure.

*(Additional verified CN1 class reviews not added due to the 4-PMID cap: `38893364`, *Molecules* 2024; `42074485`, *Genes (Basel)* 2026.)*

### 3. Safety & Regulatory Watch
No FDA, EFSA, or clinical acute toxicity alerts were identified for balenine. Regulatory classification depends on source/novel-food status in individual jurisdictions. Heat-denatured acryloyl-histidine derivatives (`42341666`) warrant routine manufacturing QC monitoring rather than a tier downgrade.

### 4. Next Watch Trigger
Re-evaluate Tier 3 only upon publication of a peer-reviewed, placebo-controlled **chronic** human RCT testing purified balenine (cognitive, sarcopenia/muscle recovery, or glycation endpoints) or new regulatory/toxicology rulings on acryloyl-Nτ-methyl-histidine.

```json
{
  "new_pmids": [
    "42341666",
    "40523653",
    "40408835",
    "41901174"
  ]
}
```