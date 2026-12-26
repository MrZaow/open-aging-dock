# Tier 1 Primary Audit: SN-38 (`BROAD_04048`) vs. NLRP3 (`CHEMBL1741208`)

## 1. Verdict & Regimen Classification
- **Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Classification:** `REJECTED_CLINICAL_SAFETY` (cytotoxic/genotoxic Topoisomerase I poison with FDA Boxed Warnings; strictly contraindicated for chronic daily or intermittent pulse anti-aging/NLRP3 repurposing).

## 2. Computational & Structural Summary
- **Target:** NACHT, LRR and PYD domains-containing protein 3 (NLRP3, `CHEMBL1741208`, UniProt `Q96P20`).
- **Ligand:** SN-38 (7-ethyl-10-hydroxycamptothecin; `CHEMBL837`, PubChem `CID 104842`, CAS `86639-52-3`, MW `392.41`, XLogP `1.4`, QED `0.508`, max Tanimoto `0.1667`).
- **Docking & MD:** Consensus score `-9.303 kcal/mol` (`conf1`: `-9.858 kcal/mol`, `conf2`: `-8.747 kcal/mol`), `9` contacts (`2` polar) engaging `ALA227_A, ALA228_A, ARG578_A, ASP662_A, ILE411_A, MET661_A, PHE575_A, PHE579_A, PRO352_A, THR439_A`. MD classifies the pose as `STABLE_BINDER` (mean RMSD `0.953 Å`, interaction energy `-34.55 kcal/mol`).

## 3. PubMed Novelty & Biological Paradox
- **No evidence of NLRP3 inhibition:** PubMed queries yield no studies establishing SN-38 as an NLRP3 inhibitor.
- **Paradoxical NLRP3 activation in vivo:** Rather than suppressing NLRP3, irinotecan (CPT-11, the clinical prodrug of SN-38) **triggers** ROS-dependent inflammasome activation and IL-1β/IL-18-mediated intestinal mucositis (`PMID:24952429`). Subsequent studies specifically test NLRP3-suppressing adjuncts such as ganciclovir (`PMID:31813002`), darunavir (`PMID:30053408`), and Xiao Chai Hu Tang (`PMID:41932664`) to *mitigate* irinotecan/SN-38-induced intestinal inflammation.

## 4. Target Pharmacology & Off-Target Liability
- **Primary Pharmacology (`CHEMBL837`):** SN-38 is the active metabolite of irinotecan and the cytotoxic payload of antibody-drug conjugates (e.g., sacituzumab govitecan). It stabilizes the DNA Topoisomerase I cleavable complex, causing lethal double-strand DNA breaks during replication.
- **Potency Mismatch:** Enzymatic DNA synthesis inhibition occurs at `IC50 ~77 nM` (`0.077 µM`), and ChEMBL cellular cytotoxicity assays show low-nanomolar `IC50` values across tumor lines: `MKN-45` (`IC50 = 8.0 nM`), `L1210` (`IC50 = 8.9 nM`), `SK-OV-3` (`IC50 = 11.0 nM`), `WiDr` (`IC50 = 14.0 nM`), and `A549` (`IC50 = 16.0 nM`). Thus, lethal Topoisomerase I poisoning occurs at ~10-fold lower concentrations than the nominal predicted NLRP3 affinity (~150 nM from `-9.303 kcal/mol`).

## 5. Oral Bioavailability, Human PK & Dose Realism
- **Oral Delivery (`oral: False` in ChEMBL):** Unformulated SN-38 has negligible oral bioavailability due to extreme aqueous insolubility and rapid first-pass hepatic/intestinal glucuronidation via **UGT1A1** to inactive **SN-38G**. Clinically, it is administered intravenously as irinotecan (only 2–8% enzymatic conversion to SN-38), nanoliposomal irinotecan, or ADCs.
- **Unbound Plasma `Cmax` vs. Predicted Affinity:** Standard IV irinotecan regimens yield total SN-38 plasma `Cmax` of `0.04–0.1 µM` (`15–40 ng/mL`) with `t1/2` of `6–30 h`. Because SN-38 is **94–99% plasma protein bound** (primarily to human serum albumin), **unbound plasma `Cmax` is only `~0.4–6 nM`**—far below predicted NLRP3 binding (~150 nM) while already saturating cytotoxic Topoisomerase I liability.

## 6. Clinical Safety & Commercial Availability
- **FDA Boxed Warnings:** Irinotecan/SN-38 carries boxed warnings for **severe/fatal diarrhea** (early cholinergic and late >24 h secretory/mucositis diarrhea exacerbated by gut bacterial β-glucuronidase reactivation of biliary SN-38G) and **life-threatening myelosuppression / neutropenia**, with markedly elevated toxicity in *UGT1A1\*28* homozygotes.
- **Lab & OTC Access:** Verified CAS `86639-52-3` (also `113015-38-6`, `110714-48-2`). Available strictly as a research reagent from chemical vendors (TargetMol, Selleckchem, MedChemExpress) and clinically as prescription IV oncology formulations; **not OTC** and **not an oral generic**.