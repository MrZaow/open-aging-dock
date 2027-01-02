<!-- task_key=evidence_refresh:otc:bifidobacterium_breve_mcc1274:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Evidence Refresh Summary (2024–2026 Watch)

- **Scope & Sources:** Because the pre-fetched PubMed call returned HTTP 429 and web search was rate-limited (HTTP 429), surveillance was run via Europe PMC (`2024–2027` title/abstract and full-text trial/safety queries, plus a dedicated `2026-04-01` to `2027-01-31` window), ClinicalTrials.gov API v2, and OpenFDA Food Enforcement API. All cited PMIDs (existing and new) were verified live via NCBI PubMed `esummary.fcgi`.
- **Verdict Rationale (Tier 2 — CONFIRMED):** No new standalone human cognitive RCT of *Bifidobacterium breve* MCC1274 (also designated strain A1) was published between 2024 and early January 2027, and no non-Japanese replication cohort has emerged. The only 2024–2026 RCT directly involving MCC1274 is the already-tracked combination trial with *B. longum* BB536 on abdominal fat/body composition (`38542727`, n=100, 16 weeks). Other 2024–2026 *B. breve* RCTs retrieved in screening evaluated distinct strains (e.g., M-16V, 207-1, B-3, AMT32) and cannot be extrapolated to MCC1274.

### Newly Verified Strain-Specific PMIDs (`new_pmids`)

1. **Hamzeh O et al. (`42921916`, *J Alzheimers Dis*, Dec 2026; 114(4):1556–1574; epub Oct 22, 2026):** Narrative review of *B. breve* in AD and cognitive aging (literature searched through April 2026). Identified 13 preclinical studies and 5 human publications representing 4 independent cohorts, confirming human evidence remains restricted to MCC1274 (A1) in predominantly Japanese adults with memory complaints or suspected MCI.
2. **Ejima R et al. (`43051776`, *Food Res Int*, Dec 31, 2026; 246:121075; epub Nov 1, 2026):** Secondary analysis of paired fecal samples from 96 healthy adults before/after intake of MCC1274 **with lactulose** (prebiotic co-ingestion, not a cognitive endpoint trial). Found increases in t9,t11-CLA and t10,c12-CLA positively correlated with fecal MCC1274 counts, supported by strain-specific `bbi`-mediated linoleic acid isomerase activity in vitro.
3. **Abdelhamid M et al. (`39940416`, *Nutrients*, Jan 31, 2025; 17(3)):** Strain-specific review synthesizing MCC1274 MCI/schizophrenia human findings with murine amyloid-β, tau phosphorylation, microglial, and synaptic data.
4. **Abdelhamid M et al. (`38398861`, *Nutrients*, Feb 15, 2024; 16(4)):** Preclinical study in 17-month-old `App(NL-G-F)` mice with established Aβ saturation; MCC1274 improved memory via amyloid-cascade-independent signaling (reduced p-ERK, p-JNK, HSP90; attenuated tau hyperphosphorylation; increased synaptic density).

### Additional Context & Class-Level Syntheses

- **Other MCC1274 mechanistic work verified on PubMed:** `43151355` (Sakurai T et al., *Int J Tryptophan Res* 2026, in vitro IpyA-mediated tryptophan rewiring) and `39273208` (Ishii T et al., *Int J Mol Sci* 2024, mouse PTZ-kindling seizure model).
- **Probiotic class-level systematic reviews/meta-analyses:** `42819170` (*Front Nutr* 2026; 24 trials, n=1,809, MMSE *g*=1.02 [0.36–1.68], *I*²=90.84%, RBANS NS), `42806137` (*Age Ageing* 2026; 14 studies, subgroup MD=1.28 [0.15–2.40]), `41291638` (*BMC Complement Med Ther* 2025; 34 RCTs, n=2,390, adverse events RR=0.91 [0.65–1.27], very low certainty), and `41501074` (*NPJ Biofilms Microbiomes* 2026; 19 neuroimaging/EEG RCTs, n=762). Because PMC full-text XML downloads timed out, MCC1274-specific inclusion in these pooled estimates was not assumed.

### Safety & Trial Registry Check

- **Europe PMC (2024–2027):** No bacteremia, sepsis, endocarditis, or serious adverse-event case reports tied to MCC1274/A1.
- **OpenFDA Food Enforcement:** No recall records for `MCC1274` (HTTP 404); two unrelated 2021 recalls matched `Bifidobacterium breve` (Livia One topical/liquid products contaminated with *Pseudomonas aeruginosa*).
- **ClinicalTrials.gov v2:** 0 registered studies matching `MCC1274` or `Bifidobacterium breve A1` (note: Japanese trials are typically registered on UMIN/jRCT, not directly queried here).

```json
{
  "new_pmids": [
    "42921916",
    "43051776",
    "39940416",
    "38398861"
  ]
}
```