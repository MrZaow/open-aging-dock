# Primary Audit: Rubitecan (BROAD_03842) vs. ROCK2

## 1. Verdict & Regimen Classification
- **Audit Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit:** `REJECTED_CLINICAL_SAFETY` (disqualified for both chronic daily anti-aging dosing and intermittent pulse repurposing due to severe DNA-damaging cytotoxicity and lack of selectivity over Topoisomerase I inhibition).

## 2. Compound & Target Identity
- **Candidate:** Rubitecan (`CHEMBL77305`; PubChem `CID:472335`; CAS `91421-42-0`; synonyms: 9-nitrocamptothecin, 9-NC, RFS-2000, Orathecin).
- **Physicochemical Properties:** MW `393.3` g/mol, XLogP `0.8`, Rotatable Bonds `1`, QED `0.3136`.
- **Commercial / OTC Status:** Investigational/discontinued prescription oncology agent (research-grade supply only; **not OTC** and **not FDA/EMA-approved**). EuroGen Pharmaceuticals withdrew its EMA Marketing Authorisation Application for Orathecin (pancreatic cancer) in January 2006.
- **Target:** Rho-associated protein kinase 2 (ROCK2; `CHEMBL2973`; UniProt `O75116`).

## 3. Docking Profile & Target Novelty
- **In Silico Docking:** Consensus score `-9.89 kcal/mol` (`conf1 = -9.961 kcal/mol`, `conf2 = -9.82 kcal/mol`), `8` contacts, `1` polar contact (`ALA119_A, ALA231_A, ASP218_A, GLY99_A, ILE98_A, LEU221_A, MET169_A, PHE384_A, VAL106_A`), `max_tanimoto = 0.1495` vs. known ROCK2 actives. No MD simulation validation (`md_verdict = null`).
- **Novelty Check:** Zero experimental bioactivity records exist for rubitecan (`CHEMBL77305`) on ROCK2 (`CHEMBL2973`) in ChEMBL. Literature mentions are limited to broad screening catalogs (e.g., Broad Drug Repurposing Hub) or combinatorial oncology patents, with no biochemical ROCK2 `IC50`/`Ki` validation.

## 4. Pharmacology, Off-Targets & Therapeutic Window
- **Primary Mechanism & Cytotoxicity (`CHEMBL77305`):** Potent **DNA topoisomerase I inhibitor** (`CHEMBL1781`). ChEMBL cellular assays confirm sub-micromolar cytotoxicity across human lines: `Jurkat` (`IC50 = 128.0 nM`), `A-375` (`IC50 = 138.0 nM`), `HeLa` (`IC50 = 343.0 nM`), `MDA-MB-231` (`IC50 = 479.0 nM`), and non-protein target assay `CHEMBL3879801` (`IC50 = 112.0 nM`). Weak-to-moderate ABC transporter interactions are also recorded (`ABCC4`/`CHEMBL1743128` `IC50 = 5.1 uM`; `ABCC3`/`CHEMBL5918` `IC50 = 10.2 uM`; `ABCC2`/`CHEMBL5748` `IC50 = 60.5 uM`; `BSEP`/`CHEMBL6020` `IC50 = 133.0 uM`).
- **Human PK, Oral %F & Cmax vs. Affinity:** Orally dosed at `1.5 mg/m^2/day` (range `1.25–2.43 mg/m^2/day`) in Phase I/II trials (`NCT00006047`, `NCT00005875`, `NCT00005876`, `NCT00005877`, `NCT00006082`), rubitecan shows low unchanged oral %F in preclinical dogs (~1–5% parent, ~25–30% combined with active metabolite 9-aminocamptothecin, 9-AC), high interpatient variability, and a negative food effect (`PMID:15322760`, `PMID:16205924`). In humans, `1.5–2.4 mg/m^2` oral dosing produces parent `Cmax` around `90–150 ng/mL` (~`229–381 nM`), while single `0.1–1.0 mg/kg` doses reach `483–1,247 ng/mL` (~`1,228–3,171 nM`) plus `14–208 ng/mL` of active 9-AC (`PMID:7518544`), with `t1/2` of `15–18 h` (9-NC) and `18–22 h` (9-AC).
- **Window Analysis:** Systemic plasma levels required for putative nM-range target engagement directly overlap and exceed cytotoxic `IC50` values (`128–479 nM`), leaving **zero safety margin** over Topoisomerase I poisoning.

## 5. Clinical Safety Red Flags
- **Dose-Limiting Toxicities:** Severe myelosuppression (neutropenia, anemia, thrombocytopenia) and GI toxicity (diarrhea, nausea, vomiting) driven by DNA strand breakage in proliferating tissues.
- **Structural & Metabolic Liability:** Contains a C9 aryl-nitro (`-NO2`) group bioreductively converted *in vivo* to 9-AC (`PMID:7518544`), compounding genotoxicity and off-target toxicity risks. Because safer, selective ROCK2 inhibitors exist (e.g., belumosudil), repurposing a cytotoxic camptothecin derivative for geroprotection is strictly contraindicated.