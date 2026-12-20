<!-- task_key=pk_cmax_audit:ephx2_BROAD_04048 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: SN-38 -> EPHX2 (`ephx2_BROAD_04048`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Bioavailability (%F), and Human Plasma Exposure
- **Clinical Delivery (OpenFDA `IRINOTECAN HYDROCHLORIDE`)**: SN-38 is not formulated as an oral drug due to poor aqueous solubility and pH-dependent lactone-to-inactive-carboxylate conversion (PMID:42341989). It is delivered clinically via **intravenous** prodrug irinotecan (`125 mg/m2` weekly x4 q6w or `180 mg/m2` q2w over 90 min, OpenFDA) or ADC payload (sacituzumab govitecan, PMID:42796271, PMID:42727200); oral `%F` is not applicable.
- **Total & Unbound Plasma Cmax (OpenFDA)**: Following 90-min IV irinotecan infusion, active metabolite SN-38 reaches **`Cmax = 26.3 ± 11.9 ng/mL` (`67.0 nM` at MW `392.41`)** at `125 mg/m2` (`t1/2 = 10.4 h`) and **`56.0 ± 28.2 ng/mL` (`142.7 nM`)** at `340 mg/m2` (`t1/2 = 21.0 h`). Because SN-38 is **`~95%` bound to human plasma proteins** (predominantly albumin, OpenFDA; `fu = 0.05`), **unbound SN-38 `Cmax` is `3.35–7.1 nM`**.
- **BBB Penetration**: Severely restricted by intact BBB efflux—dual P-gp/Bcrp inhibition increased `[3H]-SN-38` brain delivery `8.3-fold` in cerebrum and `4.2-fold` in cerebellum (PMID:32349240), motivating local CNS depot/CED strategies (PMID:42341989).

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL837`, `7-ETHYL-10-HYDROXYCAMPTOTHECIN`)**: Phase `2` (active metabolite of launched irinotecan), `MW 392.41`, `ALogP 2.35`, `PSA 101.65`, `0` Ro5 violations, `QED 0.51` (note `CHEMBL1743143` is a `582.56 Da` conjugate).
- **Potency vs. EPHX2**: Potent **DNA topoisomerase I (`TOP1`) inhibitor** with sub-nM cellular cytotoxicity (`PC-6 IC50 = 0.43 nM`, `HCT-116 IC50 = 0.55 nM`, `pChEMBL 8.40–9.37`). **Zero experimental `EPHX2` bioactivity** in ChEMBL (`491` records); docking `-11.244 kcal/mol` (`STABLE_BINDER`, RMSD `1.302 Å`).
- **Safety Blockers (OpenFDA + EPMC)**: **FDA Black Box Warning** for **life-threatening early/late diarrhea** (microbial β-glucuronidase SN-38 reactivation, PMID:42653689, PMID:42856478) and **severe myelosuppression**; heightened toxicity in `UGT1A1*28`/`*6` homozygotes (OpenFDA); CNS/PNS neurotoxicity (PMID:42478934) and tumor senescence induction (PMID:42727200).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `2,224` trials (`NCT01189643`, `NCT06514313`, `NCT00786006`), `91` aging/older oncology queries (`NCT00941655`, `NCT04095221`); zero `EPHX2` trials.
- **Conclusion**: Cytotoxic `0.43 nM` TOP1 chemotherapy with an FDA Black Box Warning, IV-only delivery, and `3.4–7.1 nM` free `Cmax` is an unequivocal `PK_SAFETY_BLOCK`.