<!-- task_key=deep_red_team:ephx2_CHEMBL6068043:r2 | type=deep_red_team | verdict=PATENT_BLOCK | by=@MrZaow (gemini-flash) -->

## Tier 6 Deep Red-Team Review: BALINATUNFIB (`CHEMBL6068043`) vs. sEH / EPHX2 (`CHEMBL2409`)

**Final Verdict:** `PATENT_BLOCK` (with severe mechanistic/selectivity downgrade risks)  
**Target:** Soluble epoxide hydrolase (`sEH` / `EPHX2`, `CHEMBL2409`)  
**Candidate:** Balinatunfib (`SAR441566`, `CHEMBL6068043`, PubChem CID `132042903`, CAS `2248726-53-4`)  
**In Silico Consensus:** `-11.402 kcal/mol` (`STABLE_BINDER`)

---

### 1. Patent / Freedom-to-Operate (FTO) & Prior-Art Audit
- **Blocking Composition-of-Matter IP:** Balinatunfib (`SAR441566`, CAS `2248726-53-4`) is a proprietary clinical small molecule co-developed by **UCB Biopharma SPRL and Sanofi**. Its fused pentacyclic `(7R,14R)`-methanobenzo[f]benzo[4,5]imidazo[1,2-a][1,4]diazocin-5(14H)-one core and composition of matter are claimed in **`WO2016050975A1`**, reinforced by follow-up/process filings **`WO2017167995A1`** and **`WO2018197503A1`**.
- **FTO Consequence:** Direct repurposing, formulation, or commercial development of Balinatunfib as an EPHX2/sEH modulator is **blocked by active patent protection** without a license from Sanofi/UCB. Any pursuit of this hit requires **scaffold-hopping** away from the bridged pentacyclic benzimidazole-diazocinone core (noting that synthetic interest remains active, e.g., `PMID:42917099`, 2026).
- **Lab & OTC Access:** Confirmed CAS `2248726-53-4`. **Not available OTC** and **not a cheap generic**. Available only as a proprietary investigational clinical asset (`max_phase: 2.0` in ChEMBL) or restricted research chemical from specialty vendors.

---

### 2. PubMed Novelty & Primary-Target Confounding (EPHX2 vs. TNF-α/TNFR1)
- **PubMed / Literature Novelty for EPHX2:** **0 publications** link Balinatunfib (`SAR441566`) to `EPHX2` or soluble epoxide hydrolase (`sEH`) in the pre-fetched PubMed search and our EuropePMC/web checks. The `-11.402 kcal/mol` consensus affinity and `STABLE_BINDER` MD classification are unverified computational predictions.
- **Confirmed Primary Pharmacology (Major Off-Target Liability):** Balinatunfib is a first-in-class, oral **allosteric inhibitor of soluble TNF-α (sTNF-α)** that stabilizes an asymmetric, non-signaling trimer conformation, selectively blocking **TNFR1** signaling while sparing **TNFR2** (`PMID:40159671`, `PMID:40537931`, `PMID:41671079`).
- **Counter-Screen Implication:** Even if Balinatunfib binds EPHX2 in vitro, systemic exposure in humans will engage **sTNF-α/TNFR1**, confounding any aging/sEH phenotype with potent anti-TNF immunomodulation and carrying infection-risk liabilities inherent to TNFR1 pathway blockade.

---

### 3. ChEMBL Potency & Close-Analog Selectivity (`>= 0.70` Tanimoto)
- **EPHX2 Bioactivity:** `0` nM activity records in ChEMBL against `CHEMBL2409` (`chembl_total_nM_records: 0`), and `mechanism.json` for `CHEMBL6068043` is unpopulated.
- **Close-Analog Search (`>= 0.70` Tanimoto):** Querying ChEMBL at a `70%` similarity cutoff against the canonical SMILES returned **`count = 1`** (`CHEMBL6068043` itself only). No close structural analogs with measured EPHX2 potency or off-target selectivity panels exist in public ChEMBL data, leaving SAR selectivity completely unmapped.

---

### 4. Oral Bioavailability, Clinical PK & Dose Realism
- **Physicochemical Profile:** Formula `C27H24F2N6O2`; MW `502.53` g/mol (`1` Lipinski Ro5 violation); XLogP `2.7` (PubChem) / ALogP `4.55` (ChEMBL); PSA `99.16 Å²`; HBD `1`; HBA `7`; rotatable bonds `4`; QED `0.44`.
- **Human Oral PK (`PMID:40159671`, FIH SAD/MAD in healthy volunteers):**
  - Orally bioavailable via conventional tablet without specialized delivery (no phytosome, liposomal, or sublingual formulation needed).
  - Median $t_{\max} \approx 2.5\text{–}5\text{ h}$; mean terminal $t_{1/2} \approx 22\text{–}30\text{ h}$; steady state reached in `5–6 days` (supports QD/BID dosing).
  - No clinically relevant food effect; supra-proportional $AUC$ and $C_{\max}$ increases at lower doses, flattening at $\ge 180\text{ mg}$.
- **Unbound $C_{\max}$ vs. Affinity Gap:** Exact human unbound plasma $C_{\max}$ and plasma protein binding (PPB) values were not retrieved from the public abstracts/XML (EuropePMC full-text XML timed out). Given ALogP `4.55` and MW `502.53`, significant PPB is plausible; without measured EPHX2 $IC_{50}$ and human $f_u \cdot C_{\max}$, target coverage at tolerable doses remains unproven.

---

### 5. AMES / hERG / DILI / QT Safety & Regimen Classification
- **Preclinical Tox Flags:** No AMES, hERG, or DILI assay data are available for `CHEMBL6068043` in ChEMBL. Structurally, the difluoromethoxy-aryl, benzimidazole-fused lactam, and aminocyclobutane-pyrimidine motifs warrant standard AMES, hERG, and reactive-metabolite/DILI counter-screening if analoged.
- **Clinical Safety & Trial Status:**
  - In FIH SAD/MAD (`PMID:40159671`), single oral doses up to `600 mg` and multiple daily doses up to `600 mg/day` for `14 days` were generally well-tolerated, as was a 4-week Phase 1 psoriasis study (`PMID:41671079`).
  - **Cardiac Repolarization / QT (`NCT07272629`):** Sanofi completed a dedicated Phase 1 thorough QT study comparing two Balinatunfib tablet regimens against Moxifloxacin (positive control) and placebo in healthy adults (`COMPLETED`), though detailed $\Delta\Delta\text{QTcF}$ numbers are not yet posted in the fetched trial record.
  - **Clinical Attrition:** Sanofi **terminated** the Phase 2 Crohn's disease / ulcerative colitis trial (`NCT07222189`, `TERMINATED` — *"Business decision"*) and halted standalone monotherapy advancement after missing the primary endpoint in the Phase 2 `SPECIFIC-PSO` plaque psoriasis study (`NCT06073119`).
- **Regimen & Safety Classification:** **`INTERMITTENT_PULSE_ONLY` (conditional on experimental EPHX2 validation & counter-screen; non-actionable for repurposing due to `PATENT_BLOCK`)** — not `REJECTED_CLINICAL_SAFETY` (human dosing up to `600 mg/day` × 14 days was tolerated without reported fatal/black-box toxicity), yet unsuitable for **`CHRONIC_DAILY_CANDIDATE`** for aging given systemic TNFR1 immunosuppression, unverified sEH potency, and incomplete public QT/long-term DILI data.

---

### 6. Required Experimental Next Steps (If Scaffold-Hopped)
1. **Primary Enzyme Assay:** Measure biochemical human `EPHX2` $IC_{50}$ / $K_i$ and cellular EET/DHET ratio.
2. **Primary-Target Counter-Screen:** Measure human `sTNF-α / TNFR1` trimer-destabilization/binding $IC_{50}$ alongside `EPHX2` to determine whether >100-fold selectivity over TNF-α can be engineered via scaffold hopping outside `WO2016050975A1`.
3. **Liability Panel:** Run hERG patch-clamp, AMES, hepatocyte DILI/GSH trapping, and plasma protein binding ($f_u$) before advancing any non-infringing derivative.