<!-- task_key=red_team_audit:15pgdh_CHEMBL18864 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

# Red-Team Audit: `15pgdh_CHEMBL18864`

**Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15pgdh`)  
**Candidate:** `CHEMBL18864` (PubChem CID `9948371`; InChIKey `ASTFJODCVHJWJI-UHFFFAOYSA-N`; `2-[3-(1H-tetrazol-5-yl)-phenoxymethyl]-quinoline`)  
**Prior Verdict:** `PROMISING_NOVEL` (`-10.027 kcal/mol`, `STABLE_BINDER`, RMSD `1.23 Å` at `NAD301_A`)  
**Audit Verdict:** `DOWNGRADE_RISK`

---

## 1. Critique of `prior_verdict` & `prior_reason`

The prior rationale classifies `CHEMBL18864` as a "clean" hit with *"safe CysLT1 (Ki 115 nM)"*. This mischaracterizes the compound's primary pharmacology and overlooks cofactor-site competition:

- **Known 1990 Leukotriene Receptor Antagonist (Not a Clean Scaffold):** `CHEMBL18864` (and its matched sibling `CHEMBL19136`, CysLT1 `Ki = 275 nM`, CysLT `IC50 = 1000 nM`) was explicitly developed and published in *J Med Chem* (1990) as a high-affinity **CysLT1 (LTD4) receptor antagonist** (PMID `2157009`, `CHEMBL1124743`; PMID `2104935`, `CHEMBL1124940`). At `[3H]LTD4` binding (`CHEMBL666681`), `CHEMBL18864` has **`Ki = 115.0 nM`** (`pChEMBL = 6.94`) and functional spasmogenic inhibition **`IC50 = 200.0 nM`** in guinea pig parenchymal strips (`CHEMBL685586`). Calling a 115 nM GPCR antagonist liability "safe" when 15-PGDH activity is **completely untested** (`0` biochemical or cellular records) reverses the burden of proof.
- **`NAD301_A` Cofactor-Site Competition:** Docking/MD places `CHEMBL18864` at `NAD301_A` (the NAD+ cofactor pocket). Because intracellular NAD+ is present at high micromolar to millimolar levels, a reversible competitive cofactor-site binder faces steep Cheng-Prusoff potency attenuation in cells. In contrast, validated sub-nanomolar 15-PGDH inhibitors (e.g., PMID `36774348`) exploit a dynamic induced-fit lid closure regulated by hinge residues `F185` and `Y217`. Without sub-nanomolar intrinsic affinity or non-competitive/induced-fit kinetics, cellular 15-PGDH IC50 is likely to be orders of magnitude weaker than `115 nM`, making **CysLT1 antagonism the dominant in vivo pharmacology**.

---

## 2. PubMed Novelty & Target Precedent

- **Direct Novelty:** `pubmed_novelty` is empty, and EuropePMC returns `0` hits for InChIKey `ASTFJODCVHJWJI` and systematic name `"2-((3-(1H-tetrazol-5-yl)phenoxy)methyl)quinoline"`. No experimental 15-PGDH data exist for `CHEMBL18864`.
- **Scaffold Precedent:** The 2-quinolinylmethoxy-phenyl-tetrazole chemotype is classic 1990 LTRA chemistry (`CHEMBL1124743`, `CHEMBL1124940`) with PubChem patent links, rather than novel chemical matter.

---

## 3. PK Realism: Oral %F & Unbound Plasma $C_{\max}$ vs $\text{IC}_{50}$

Although physicochemical descriptors satisfy Lipinski Ro5 (`MW 303.32`, `XLogP 2.9` / `ALogP 2.99`, `PSA 76.58 Å²`, `HBD 1`, `HBA 5`, `4` rotatable bonds, `QED 0.63`), **historical in vivo guinea pig PD data show poor oral potency**:
- Oral leukotriene-mediated anaphylaxis (`CHEMBL685482`, PMID `2157009`): **`ED50 = 145.0 mg/kg`**.
- Intragastric LTD4-induced bronchoconstriction (PMID `2104935`): **`89.0%` inhibition at `25 mg/kg`** (`CHEMBL680118`), dropping sharply to **`13.0%` inhibition at `3 mg/kg`** (`CHEMBL680120`; intraduodenal `25 mg/kg` gave `90.0%` inhibition, `CHEMBL685121`).
- Requiring `25–145 mg/kg` PO to engage a `115 nM` receptor indicates low free-drug oral exposure—consistent with high plasma protein binding (acidic tetrazole + `4` aromatic rings) and likely first-pass clearance (tetrazole glucuronidation / 2-quinoline metabolism). Achieving unbound plasma $C_{\max}$ above a NAD+-competed 15-PGDH cellular $\text{IC}_{50}$ is therefore unrealistic without optimization.

---

## 4. Chronic vs. Pulse Regimen Safety

- **On-Target 15-PGDH Liability (Chronic Use):** 15-PGDH is an established tumor suppressor in colorectal, breast, and lung epithelia; sustained systemic elevation of PGE2 via chronic 15-PGDH blockade carries **pro-tumorigenic risk** in premalignant/inflamed mucosa. Translation of 15-PGDH inhibitors (e.g., SW033291 tool studies) favors **acute or pulsed dosing** for tissue regeneration rather than chronic daily administration.
- **Off-Target & Unscreened Risks:**
  - **CysLT1 Potency (`115 nM`):** Unintended leukotriene blockade at any active exposure (note also conflicting biology, e.g., montelukast reducing colon cancer stemness in PMID `30144515`).
  - **SDR / NAD(P)+ Dehydrogenase Selectivity:** Binding `NAD301_A` risks cross-reactivity across conserved Rossmann-fold dehydrogenases.
  - **hERG, DILI & BBB:** `0` clinical trials (`max_phase: None`) and `0` safety/ADME records (`pubmed_pk_safety: []`). The anionic tetrazole at physiological pH (`PSA 76.58 Å²`) likely limits passive BBB penetration, though OATP/organic-anion transport, hERG blockade (lipophilic 4-ring quinoline core), aldehyde oxidase metabolism, and DILI remain completely uncharacterized.

---

## 5. CAS & Vendor Access

- **No Verified CAS or Catalog Vendor:** `pubchem_cas` is empty (`[]`), and PubChem's `Chemical Vendors` record returns **404 Not Found**, contradicting `"phase": "Catalog"`. Procurement requires custom synthesis (e.g., alkylation + `NaN3`/`NH4Cl` cyclization of `3-(2-quinolylmethyloxy)benzonitrile` in DMF), making additional GPU MD compute unjustifiable prior to wet-lab triage.

---

## Recommendation

**Do not allocate additional GPU MD compute.** Downgrade `CHEMBL18864` (`DOWNGRADE_RISK`). Only revisit if custom-synthesized material demonstrates **sub-10 nM biochemical/cellular 15-PGDH inhibition in the presence of physiological NAD+**, >100-fold selectivity over **CysLT1** and an **SDR dehydrogenase panel**, plus acceptable **hERG / hepatocyte stability / unbound oral PK**.