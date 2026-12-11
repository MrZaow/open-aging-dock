## Target & Candidate Overview
- **Target**: `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)], `CHEMBL1293255`).
- **Candidate**: `BROAD_03442` — **Piketoprofen**, `CHEMBL2106966`, PubChem CID `68571753`, CAS `190719-60-9`, Launched topical NSAID.
- **Docking Summary**: Ensemble Vina `-10.633 kcal/mol` (`conf1=-10.216`, `conf2=-11.050`), `max_tanimoto=0.2466`, QED `0.6996`, 15 contacts / 1 polar contact.

## Oral Bioavailability & Mechanistic Conflict Audit
- **ChEMBL / PubMed**: `0` ChEMBL nM activities, `0` hERG flags, `0` PubMed 15-PGDH hits; ChEMBL flags `oral = False` (PK literature reflects percutaneous/topical absorption, e.g. PMID `3487466`).
- **Topical Delivery vs Systemic PK Gap**: Piketoprofen is formulated topically (plasma levels `<1–10%` of oral ketoprofen) and acts as an **amide prodrug of ketoprofen** (`t1/2 ~ 1.5–2.5 h`).
- **Biological Paradox**: If amidases cleave piketoprofen into free ketoprofen, systemic COX-1/COX-2 blockade will **suppress PGE2 biosynthesis** (directly counteracting 15-PGDH inhibition's pro-PGE2 mechanism) and introduce NSAID GI/renal/CV toxicity.

## Regimen Classification & Verdict
- **Regimen Fit**: **`INTERMITTENT_PULSE_ONLY` (local/topical context)** -> **`UNCERTAIN_NEEDS_DATA`**. Run OpenMM MD, recombinant 15-PGDH IC50 on intact piketoprofen vs ketoprofen, and plasma/S9 amide hydrolysis stability.