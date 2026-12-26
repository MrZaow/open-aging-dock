<!-- task_key=pk_cmax_audit:nnmt_BROAD_01871 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Tier 10 Clinical PK Audit (`pk_cmax_audit`): Fosfosal (`nnmt_BROAD_01871`)

**Target:** Nicotinamide N-methyltransferase (NNMT)  
**Candidate:** Fosfosal (`BROAD_01871`, `CHEMBL287275`, PubChem CID `3418`, CAS `6064-83-1`)  
**SMILES:** `O=C(O)c1ccccc1OP(=O)(O)O` (MW `218.10 g/mol`, XLogP `0`, 3 rotatable bonds)  
**In Silico Profile:** Consensus `-8.501 kcal/mol` (`STABLE_BINDER`)  
**Verdict:** `PK_LOW_EXPOSURE`

---

## 1. Dosing Regimen & Prodrug Oral Bioavailability (`%F`)

Fosfosal (2-phosphonoxybenzoic acid / *o*-carboxyphenyl phosphate; marketed in Spain as **Disdolen**, 1,200 mg oral sachets) is a non-acetylated phosphate ester **prodrug of salicylic acid (SA)** (`1,200 mg` fosfosal ≈ `760 mg` SA equivalent).

- **Standard Clinical Oral Regimen:** `1,200–3,600 mg/day` in 1–3 divided doses (commonly `1,000–1,200 mg` t.i.d.; `PMID 7012470`, Disdolen prescribing info). High-dose anti-inflammatory PK studies also evaluated `2,400 mg` t.i.d. (`7,200 mg/day`; `PMID 3264273`).
- **Oral Bioavailability (`%F`) of Intact Fosfosal (`~0%`):** Fosfosal is rapidly cleaved by alkaline phosphatases (`PMID 7049787`, `PMID 6991307`). In preclinical PK (`PMID 2719746`), IV fosfosal exhibited ultra-short plasma half-lives (`2.7 min` in rats, `6.7 min` in dogs), and **after oral administration only salicylic acid was detected in plasma** (intact fosfosal undetectable). Thus, oral `%F` of intact fosfosal is effectively **`0%`**, and it lacks prostaglandin-synthesis inhibition *in vitro* prior to *in vivo* conversion (`PMID 3163974`).
- **Bioavailability of Released Salicylic Acid (`~100%`):** Oral vs. IV SA AUC ratios indicate virtually complete absorption of the salicylic acid moiety (`PMID 2719746`), with `tmax ≈ 1.41–1.55 h` in humans (`PMID 2777424`, `PMID 3264273`).

---

## 2. Human Plasma `Cmax` (Total & Unbound), `t1/2`, and BBB Penetration

| Analyte & Oral Regimen | Total `Cmax,ss` | Protein Binding / `fu` | Unbound `Cmax,ss` | `tmax` / `t1/2` | Source |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Intact Fosfosal** (any oral dose) | Undetectable (`~0 nM`) | N/A (hydrolyzed pre-/systemically) | **`~0 nM`** | IV `t1/2` 2.7–6.7 min (animal) | `PMID 2719746` |
| **Salicylic Acid** (`1,200 mg` t.i.d.) | `121.9 ± 19.5 µg/mL` (**~883 µM**) | `~80–90%` bound (`fu ≈ 0.10–0.20`) | **`~88–177 µM`** (`88,300–176,600 nM`) | `tmax 1.41 h` / `t1/2 5.59 ± 1.45 h` | `PMID 3264273`, Disdolen label |
| **Salicylic Acid** (`2,400 mg` t.i.d.) | `275.7 ± 37.0 µg/mL` (**~1,996 µM**) | Saturable (`fu ≈ 0.25–0.35` near `276 µg/mL`) | **`~500–700 µM`** (`500,000–700,000 nM`) | `tmax 1.6 h` / `t1/2 9.8 ± 2.6 h` | `PMID 3264273` |

- **Nonlinear Kinetics:** Above `~1,200 mg` t.i.d., salicylate elimination saturates (`t1/2` prolongs from `5.59 h` to `9.8 h` at `2,400 mg` t.i.d., with `Cmin,ss = 184 µg/mL` approaching the `>300 µg/mL` salicylate toxicity threshold; `PMID 3264273`).
- **BBB Penetration:** Intact fosfosal (dianionic phosphate-carboxylate, XLogP `0`) has negligible BBB exposure due to rapid hydrolysis and high polarity. Released salicylic acid (`pKa ≈ 3.0`) crosses the BBB/blood-CSF barrier in equilibrium with unbound plasma levels, modulated by pH partitioning (plasma pH `7.4` vs. CSF pH `7.3`).

---

## 3. Target Potency (NNMT), ClinicalTrials.gov, and Safety Context

- **NNMT Potency vs. Exposure Disconnect:** Neither fosfosal nor salicylic acid has any reported NNMT `IC50` or `Ki` in literature or ChEMBL (`CHEMBL287275` lists 104 screening activities with only weak `4–2,000 µM` hits on unrelated targets such as USP2 `3.98 µM`, KDM4E `14.1–28.2 µM`, and Src `2 mM`). Literature NNMT inhibitors typically require `~0.1–10 µM` potency. Crucially, the docked entity (`O=C(O)c1ccccc1OP(=O)(O)O`, `-8.501 kcal/mol`) retains the **2-phosphonoxy group**, which is stripped off *in vivo* before systemic distribution (`unbound intact Cmax ≈ 0 nM`). Thus, NNMT in liver/adipose/CNS is never exposed to intact fosfosal.
- **ClinicalTrials.gov:** `0` trials registered for fosfosal (including `0` aging/age-related trials).
- **Safety Considerations:** While better tolerated GI-wise than aspirin at `1,200–3,600 mg/day`, fosfosal carries standard salicylate/NSAID contraindications (peptic ulcer, coagulopathy, severe renal/hepatic impairment, Reye syndrome in `<16 yr`) and rare cases of **fosfosal-induced toxic hepatitis** (`PMID 8008964`, `PMID 8465053`), while `2,400 mg` t.i.d. operates near salicylism thresholds.

---

## 4. Conclusion

**Verdict: `PK_LOW_EXPOSURE`.** Oral fosfosal undergoes near-complete phosphatase hydrolysis to salicylic acid (`%F` of intact fosfosal `~0%`, unbound intact human `Cmax ≈ 0 nM`). Because the docked phosphate ester does not survive to reach systemic circulation or NNMT-expressing tissues, the candidate fails PK exposure for the docked scaffold. *(Any repurposing hypothesis based on the circulating metabolite salicylic acid would require separate docking/MD and biochemical validation of salicylic acid itself against NNMT.)*