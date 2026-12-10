"""Unit tests for per-replicate explicit-water GPU MD checkpointing & aggregation."""

from __future__ import annotations

import sys
import tempfile
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR / "tools"))

from md_checkpoint import (  # noqa: E402
    _aggregate_replicate_records,
    _checkpoint_path,
    _load_md_checkpoint,
    _save_md_checkpoint_atomic,
)


def _sample_record(rep_idx: int) -> dict:
    base = 1.2 + 0.15 * rep_idx
    rmsds = [round(base + 0.05 * i, 3) for i in range(10)]
    return {
        "rep_rmsds": rmsds,
        "rep_mean_A": round(sum(rmsds) / len(rmsds), 3),
        "rep_final_A": rmsds[-1],
        "rep_max_A": max(rmsds),
        "rep_tail_A": sum(rmsds[8:]) / 2.0,
        "contact_counts": [7, 8, 9, 8, 7, 6, 8, 9, 8, 7],
        "hbond_res_hits": {
            "ARG201_A": 7 + rep_idx,
            "GLU305_A": 5,
            "HIS110_A": 2,
        },
        "frames_with_hbond": 8,
        "total_frames": 10,
        "mmgbsa_de_kcal": [-28.5 - rep_idx, -29.1, -27.4, -30.0, -26.8],
        "elapsed_s": 120.5 + 10.0 * rep_idx,
    }


def test_checkpoint_roundtrip_and_invalidation() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        ckpt_dir = Path(tmp)
        path = _checkpoint_path(ckpt_dir, "nlrp3_NLRP3_W3_12", 2000.0, 3)
        assert path.name == "nlrp3_NLRP3_W3_12_2000ps_3reps.json"
        meta = {
            "sub_id": "nlrp3_NLRP3_W3_12",
            "conformation": "7ALV",
            "prod_ps": 2000.0,
            "replicates": 3,
            "seed_base": 101,
            "temp_k": 310.0,
            "total_atoms": 78420,
            "compute_mmgbsa": True,
        }
        assert _load_md_checkpoint(path, meta) == {}

        rec0 = _sample_record(0)
        rec1 = _sample_record(1)
        _save_md_checkpoint_atomic(path, meta, {"0": rec0, "1": rec1})
        loaded = _load_md_checkpoint(path, meta)
        assert list(loaded.keys()) == ["0", "1"]
        assert loaded["0"] == rec0
        assert loaded["1"] == rec1
        assert not path.with_suffix(".json.tmp").exists()

        # Any metadata mismatch invalidates the checkpoint
        for field, bad_val in (
            ("seed_base", 999),
            ("total_atoms", 78421),
            ("conformation", "8EJ4"),
            ("prod_ps", 5000.0),
            ("compute_mmgbsa", False),
        ):
            bad_meta = {**meta, field: bad_val}
            assert _load_md_checkpoint(path, bad_meta) == {}, f"Expected mismatch on {field}"

        # Corrupt JSON fails safely
        path.write_text("{corrupt", encoding="utf-8")
        assert _load_md_checkpoint(path, meta) == {}


def test_resumed_vs_uninterrupted_aggregation_parity() -> None:
    recs_uninterrupted = [_sample_record(0), _sample_record(1), _sample_record(2)]
    agg_uninterrupted = _aggregate_replicate_records(recs_uninterrupted, n_reps=3, prod_ps=2000.0)

    with tempfile.TemporaryDirectory() as tmp:
        ckpt_dir = Path(tmp)
        path = _checkpoint_path(ckpt_dir, "cd38_CD38_W3_02", 2000.0, 3)
        meta = {
            "sub_id": "cd38_CD38_W3_02",
            "conformation": "4XJT",
            "prod_ps": 2000.0,
            "replicates": 3,
            "seed_base": 101,
            "temp_k": 310.0,
            "total_atoms": 42100,
            "compute_mmgbsa": True,
        }
        _save_md_checkpoint_atomic(path, meta, {"0": recs_uninterrupted[0], "1": recs_uninterrupted[1]})
        restored = _load_md_checkpoint(path, meta)
        resumed_records = [restored["0"], restored["1"], _sample_record(2)]
        agg_resumed = _aggregate_replicate_records(resumed_records, n_reps=3, prod_ps=2000.0)

    for key in (
        "all_rmsd_series",
        "rep_means_A",
        "rmsd_mean",
        "rmsd_std",
        "rmsd_last1ns",
        "rmsd_final",
        "rmsd_max",
        "persist_pct",
        "contacts_mean",
        "verdict",
        "hbond_occupancy_pct",
        "top_hbonds",
        "mmgbsa_kcal_mean",
        "mmgbsa_kcal_std",
        "total_prod_ps",
        "ns_per_day",
        "eta_5ns_hours",
    ):
        assert agg_resumed[key] == agg_uninterrupted[key], f"Mismatch on {key}: {agg_resumed[key]} != {agg_uninterrupted[key]}"
    assert agg_resumed["verdict"] == "STABLE_EXPLICIT"


def test_single_rep_and_no_mmgbsa_edge_cases() -> None:
    rec = _sample_record(0)
    rec["mmgbsa_de_kcal"] = []
    rec["contact_counts"] = [1, 2, 1, 2, 1]
    rec["rep_rmsds"] = [3.4, 3.6, 3.8, 3.5, 3.7]
    rec["rep_mean_A"] = 3.6
    agg = _aggregate_replicate_records([rec], n_reps=1, prod_ps=5000.0)
    assert agg["verdict"] == "MARGINAL_EXPLICIT"
    assert agg["mmgbsa_kcal_mean"] is None
    assert agg["mmgbsa_kcal_std"] is None
    assert agg["rmsd_std"] > 0.0


if __name__ == "__main__":
    test_checkpoint_roundtrip_and_invalidation()
    test_resumed_vs_uninterrupted_aggregation_parity()
    test_single_rep_and_no_mmgbsa_edge_cases()
    print("ALL MD CHECKPOINT TESTS PASSED")
