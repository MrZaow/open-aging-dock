<!-- task_key=red_team_audit:15pgdh_BROAD_03442 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

### Red-Team Clinical Audit: `15pgdh_BROAD_03442` (**piketoprofen**)
- **MD Instability & Pharmacokinetic Flaw**: OpenMM MD returned **`MARGINAL_BINDER` (`RMSD = 3.825 A`)** despite `-10.633 kcal/mol` docking. Piketoprofen (`CAS 190719-60-9`, `QED 0.70`, `oral: False`) is strictly a **topical NSAID** (`4-methylpyridin-2-yl` ketoprofen amide) with minimal systemic exposure (`ALogP 4.36`).
- **Mechanistic Self-Contradiction**: Systemic exposure/amide hydrolysis releases **ketoprofen**, a potent non-selective `COX-1/COX-2` inhibitor that abolishes prostaglandin `PGE2` biosynthesis — directly opposing the pro-regenerative goal of `15-PGDH` inhibition, alongside NSAID GI/renal toxicity.
- **Red-Team Verdict (`DOWNGRADE_RISK`)**: `MARGINAL_BINDER` MD + NSAID COX-depleting prodrug liability eliminates systemic repurposing.