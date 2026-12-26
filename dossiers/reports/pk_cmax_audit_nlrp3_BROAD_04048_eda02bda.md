<!-- task_key=pk_cmax_audit:nlrp3_BROAD_04048 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-flash) -->

# Tier 10 PK & Cmax Audit: SN-38 (`BROAD_04048`) -> NLRP3

**Candidate ID:** `nlrp3_BROAD_04048` | **PubChem CID:** `104842` | **CAS:** `86639-52-3` (alt: `113015-38-6`, `110714-48-2`)  
**MW:** `392.4 g/mol` | **XLogP:** `1.4` | **Docking / MD:** `-9.303 kcal/mol` (`STABLE_BINDER`)  
**Verdict:** `PK_SAFETY_BLOCK`

---

## 1. Dosing Regimen & Oral Bioavailability (`%F`)
- **Direct Oral Administration:** Unmodified SN-38 (7-ethyl-10-hydroxycamptothecin) is **not orally bioavailable** (`%F` negligible / no approved oral SN-38 formulation) due to extremely poor aqueous solubility and unfavorable physicochemical properties. Oral prodrug/lipid formulations (e.g., SN-38 esters) remain investigational.
- **Clinical Route & Regimen:** SN-38 is generated *in vivo* via carboxylesterase conversion of **irinotecan (CPT-11; FDA-labeled Camptosar)** given as a **90-minute IV infusion** in oncology regimens (typically `125 mg/m²` weekly × 4 q6w, or `340–350 mg/m²` q3w). SN-38 systemic AUC represents only ~**2–8%** of parent irinotecan AUC.

---

## 2. Human Clinical Pharmacokinetics & BBB Penetration
From the FDA Camptosar (irinotecan) Prescribing Information and clinical PK literature (`MW = 392.4 g/mol`):

| Parameter | `125 mg/m²` IV Irinotecan ($n=64$) | `340 mg/m²` IV Irinotecan ($n=6$) | Source / Notes |
| :--- | :--- | :--- | :--- |
| **Total SN-38 $C_{\max}$** | `26.3 ± 11.9 ng/mL` (**67.0 nM**) | `56.0 ± 28.2 ng/mL` (**142.7 nM**) | FDA label; observed ≤1 h post-90-min infusion |
| **Plasma Protein Binding ($f_u$)** | ~95% bound (**$f_u \approx 0.05$**) | ~95% bound (**$f_u \approx 0.05$**) | Primarily albumin-bound (FDA label) |
| **Unbound SN-38 $C_{\max,u}$** | **3.35 nM** (`0.00335 µM`) | **7.14 nM** (`0.00714 µM`) | $C_{\max,\text{total}} \times 0.05$ |
| **Terminal Half-Life ($t_{1/2}$)** | 10–20 h | 10–20 h | Prolonged low-nM terminal disposition |
| **BBB Penetration** | **Very limited** | **Very limited** | Active efflux by **ABCB1 (P-gp)** and **ABCG2 (BCRP)** |

---

## 3. Target Exposure Comparison & ClinicalTrials.gov Check
- **Exposure vs. Target Potency:** Even after high-dose IV oncology infusions (`125–340 mg/m²`), unbound plasma SN-38 $C_{\max,u}$ reaches only **3.4–7.1 nM** transiently, with minimal CNS exposure across an intact BBB due to ABCB1/ABCG2 efflux.
- **Mechanistic Conflict & Safety Block:** SN-38 is a potent **Topoisomerase I poison** (100–1000× more cytotoxic than irinotecan) that causes DNA-damage-induced cellular senescence, severe/dose-limiting neutropenia, and life-threatening delayed diarrhea. Furthermore, PubMed evidence (`PMID: 31813002`, `PMID: 30053408`, `PMID: 41932664`) demonstrates that irinotecan/SN-38 **activates** the NLRP3 inflammasome and drives intestinal barrier inflammation rather than safely suppressing NLRP3 in vivo.
- **ClinicalTrials.gov Audit:** The 5 sampled trials (`NCT01277406`, `NCT00969033`, `NCT05025033`, `NCT03977233`, `NCT05954078`) exclusively evaluate irinotecan/FOLFIRINOX in **colorectal or pancreatic oncology**; none investigate non-oncology aging, geroscience, or NLRP3-targeted chronic anti-inflammatory indications.

---

## 4. Conclusion
Although SN-38 scored favorably in *in silico* docking (`-9.303 kcal/mol`, `STABLE_BINDER`), it fails clinical translatability for chronic NLRP3 modulation due to: (1) lack of viable oral bioavailability, (2) severe cytotoxic Topoisomerase I liability (neutropenia, GI toxicity, senescence induction), (3) low single-digit nanomolar unbound plasma $C_{\max}$ (`3.4–7.1 nM`) with poor BBB penetration, and (4) empirical *in vivo* induction of NLRP3-mediated intestinal toxicity. **Verdict: `PK_SAFETY_BLOCK`.**