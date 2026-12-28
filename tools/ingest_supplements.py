"""Deterministic, PubMed-verified ingestion for AI-audited aging supplements."""

from __future__ import annotations

import json
import re
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Callable
import urllib.error
import urllib.parse
import urllib.request

_LAST_NCBI_CALL_TS: float = 0.0

VALID_CATEGORIES = {"brain", "cardio", "cells", "inflammation", "muscle"}
REQUIRED_TEXT_FIELDS = (
    "name_fr",
    "name_en",
    "subtitle_fr",
    "subtitle_en",
    "verdict_fr",
    "verdict_en",
    "profile_fr",
    "profile_en",
    "dose_form_fr",
    "dose_form_en",
    "safety_fr",
    "safety_en",
    "human_evidence_fr",
    "human_evidence_en",
    "pk_liver_fr",
    "pk_liver_en",
)
_HEADER_RE = re.compile(r"<!--\s*(.*?)\s*-->", re.DOTALL)
_FENCED_JSON_RE = re.compile(r"```(?:json)?\s*(\{.*?\})\s*```", re.DOTALL | re.IGNORECASE)
_SLUG_RE = re.compile(r"^[a-z0-9_]{2,48}$")
_PMID_RE = re.compile(r"^\d{4,10}$")


def _slugify(val: str) -> str:
    s = re.sub(r"[^a-z0-9]+", "_", str(val or "").strip().lower()).strip("_")
    s = re.sub(r"_+", "_", s)
    return s[:48].strip("_")


def parse_report_header(report_text: str) -> dict[str, str]:
    """Parse task_key, type, verdict, and author node from saved report HTML comment."""
    m = _HEADER_RE.search(report_text or "")
    if not m:
        return {}
    meta: dict[str, str] = {}
    for part in m.group(1).split("|"):
        seg = part.strip()
        if "=" not in seg:
            continue
        k, v = seg.split("=", 1)
        meta[k.strip().lower()] = v.strip()
    by_raw = meta.get("by", "")
    author = re.sub(r"\s*\([^)]*\)\s*$", "", by_raw).strip()
    meta["author_node"] = author
    return meta


def extract_json_block(report_md: str) -> dict | None:
    """Extract the first fenced JSON object (or raw JSON object) from a report."""
    text = str(report_md or "")
    for m in _FENCED_JSON_RE.finditer(text):
        try:
            obj = json.loads(m.group(1))
            if isinstance(obj, dict):
                return obj
        except Exception:
            continue
    stripped = text.strip()
    if stripped.startswith("{"):
        try:
            obj = json.loads(stripped)
            if isinstance(obj, dict):
                return obj
        except Exception:
            return None
    return None


def verify_pmids_live(
    pmids: list[str],
    fetcher: Callable[[str], dict] | None = None,
) -> tuple[list[str], list[str]]:
    """Verify every PMID exists on NCBI PubMed E-utilities with a non-empty title."""
    cleaned: list[str] = []
    invalid: list[str] = []
    seen: set[str] = set()
    for raw in pmids or []:
        pid = str(raw).strip()
        if pid in seen:
            continue
        seen.add(pid)
        if not _PMID_RE.fullmatch(pid):
            invalid.append(pid)
        else:
            cleaned.append(pid)

    if not cleaned:
        return [], invalid

    def _default_fetch(url: str) -> dict:
        global _LAST_NCBI_CALL_TS
        last_exc: Exception | None = None
        for attempt in range(4):
            elapsed = time.monotonic() - _LAST_NCBI_CALL_TS
            if elapsed < 0.40:
                time.sleep(0.40 - elapsed)
            _LAST_NCBI_CALL_TS = time.monotonic()
            req = urllib.request.Request(
                url,
                headers={"User-Agent": "OpenAgingLab/1.0 (contact@openaginglab.org)"},
            )
            try:
                with urllib.request.urlopen(req, timeout=15) as resp:
                    return json.loads(resp.read().decode("utf-8"))
            except urllib.error.HTTPError as exc:
                last_exc = exc
                if exc.code in (429, 500, 502, 503, 504) and attempt < 3:
                    ra = (exc.headers.get("Retry-After") if exc.headers else None) or ""
                    wait_s = float(ra) if ra.strip().isdigit() else (1.0 * (2 ** attempt))
                    time.sleep(min(wait_s, 15.0))
                    continue
                raise
            except (urllib.error.URLError, TimeoutError) as exc:
                last_exc = exc
                if attempt < 3:
                    time.sleep(1.0 * (2 ** attempt))
                    continue
                raise
        raise last_exc if last_exc is not None else RuntimeError("NCBI request failed")

    fn = fetcher or _default_fetch
    valid: list[str] = []
    for i in range(0, len(cleaned), 40):
        chunk = cleaned[i : i + 40]
        url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?" + urllib.parse.urlencode(
            {"db": "pubmed", "id": ",".join(chunk), "retmode": "json"}
        )
        try:
            data = fn(url)
            res = (data or {}).get("result") or {}
        except Exception:
            # Fail closed: if verification endpoint is unreachable, reject unverified entries.
            invalid.extend(chunk)
            continue
        for pid in chunk:
            rec = res.get(pid)
            title = str(rec.get("title") or "").strip() if isinstance(rec, dict) else ""
            if title:
                valid.append(pid)
            else:
                invalid.append(pid)
    return valid, invalid


def validate_supplement_entry(
    entry: dict,
    expected_verdict: str = "",
    pmid_verifier: Callable[[list[str]], tuple[list[str], list[str]]] | None = None,
) -> tuple[dict | None, str]:
    """Validate bilingual schema, tier/verdict match, HTTPS refs, and 100% real PMIDs."""
    if not isinstance(entry, dict):
        return None, "ENTRY_NOT_OBJECT"

    raw_id = str(entry.get("id") or entry.get("name_en") or "").strip()
    slug = _slugify(raw_id)
    if not _SLUG_RE.fullmatch(slug):
        return None, "INVALID_ID"

    try:
        tier = int(entry.get("tier"))
    except Exception:
        return None, "INVALID_TIER"
    if tier not in (1, 2, 3, 4):
        return None, "INVALID_TIER"
    ev = str(expected_verdict or "").strip().upper()
    if ev in ("TIER_1", "TIER_2", "TIER_3", "TIER_4") and ev != f"TIER_{tier}":
        return None, "TIER_VERDICT_MISMATCH"

    cat = str(entry.get("category") or "").strip().lower()
    if cat not in VALID_CATEGORIES:
        return None, "INVALID_CATEGORY"

    sanitized: dict = {"id": slug, "tier": tier, "category": cat}
    for field in REQUIRED_TEXT_FIELDS:
        val = str(entry.get(field) or "").strip()
        if field.startswith("name_"):
            min_len, max_len = 2, 120
        elif field.startswith("subtitle_"):
            min_len, max_len = 4, 220
        else:
            min_len, max_len = 15, 1200
        if len(val) < min_len or len(val) > max_len:
            return None, f"INVALID_FIELD_{field.upper()}"
        sanitized[field] = val

    raw_pmids = entry.get("pmids")
    if not isinstance(raw_pmids, list) or not (1 <= len(raw_pmids) <= 8):
        return None, "PMIDS_REQUIRED"
    norm_pmids = [str(p).strip() for p in raw_pmids if str(p).strip()]
    if not norm_pmids or any(not _PMID_RE.fullmatch(p) for p in norm_pmids):
        return None, "INVALID_PMID_FORMAT"

    verifier = pmid_verifier or verify_pmids_live
    valid_pmids, invalid_pmids = verifier(norm_pmids)
    if invalid_pmids or not valid_pmids:
        return None, f"UNVERIFIED_PMIDS:{','.join(invalid_pmids[:5]) or 'NONE'}"
    sanitized["pmids"] = valid_pmids

    clean_refs: list[dict[str, str]] = []
    raw_refs = entry.get("refs") or []
    if isinstance(raw_refs, list):
        for rf in raw_refs[:6]:
            if not isinstance(rf, dict):
                continue
            label = str(rf.get("label") or "").strip()[:140]
            url = str(rf.get("url") or "").strip()
            if not label or not url.startswith("https://") or len(url) > 400 or any(ch.isspace() for ch in url):
                return None, "INVALID_REF_URL"
            clean_refs.append({"label": label, "url": url})
    sanitized["refs"] = clean_refs
    return sanitized, "OK"


def _load_json(path: Path, default):
    if not path.exists():
        return default
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return default


def _save_json(path: Path, data) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def _remove_from_backlog(backlog: list[str], entry_id: str, name_en: str) -> list[str]:
    target_slug = _slugify(entry_id)
    name_low = str(name_en or "").strip().lower()
    out: list[str] = []
    for item in backlog:
        item_str = str(item or "").strip()
        item_slug = _slugify(item_str)
        item_low = item_str.lower()
        if item_slug == target_slug:
            continue
        if name_low and (item_low == name_low or name_low.startswith(item_low) or item_low.startswith(name_low)):
            if min(len(item_low), len(name_low)) >= 4:
                continue
        out.append(item)
    return out


def ingest_supplement_reports(
    reports_dir: Path,
    atlas_path: Path,
    backlog_path: Path,
    pending_path: Path,
    processed_path: Path,
    pmid_verifier: Callable[[list[str]], tuple[list[str], list[str]]] | None = None,
    audit_types: tuple[str, ...] = ("supplement_evidence_audit", "supplement_audit"),
    redteam_types: tuple[str, ...] = ("supplement_red_team",),
    is_rx: bool = False,
) -> dict:
    """Ingest supplement/generics evidence audits and independent Red-Team reports safely."""
    stats = {
        "published": 0,
        "staged_redteam": 0,
        "promoted_redteam": 0,
        "downgraded_redteam": 0,
        "rejected_redteam": 0,
        "invalid_skipped": 0,
        "self_review_ignored": 0,
        "changed": 0,
    }
    if not reports_dir.exists():
        return stats

    atlas: list[dict] = _load_json(atlas_path, [])
    backlog: list[str] = _load_json(backlog_path, [])
    pending: list[dict] = _load_json(pending_path, [])
    processed_list: list[str] = _load_json(processed_path, [])
    processed: set[str] = set(processed_list)

    atlas_ids = {str(x.get("id") or "").strip() for x in atlas}
    pending_by_id = {str(x.get("id") or "").strip(): x for x in pending if isinstance(x, dict)}

    audit_files: list[tuple[Path, dict[str, str], str]] = []
    redteam_files: list[tuple[Path, dict[str, str], str]] = []
    for rp in sorted(reports_dir.glob("*.md")):
        if rp.stem in processed:
            continue
        text = rp.read_text(encoding="utf-8", errors="replace")
        meta = parse_report_header(text)
        ttype = meta.get("type", "").strip().lower()
        if ttype in audit_types:
            audit_files.append((rp, meta, text))
        elif ttype in redteam_types:
            redteam_files.append((rp, meta, text))

    atlas_dirty = False
    backlog_dirty = False
    pending_dirty = False
    processed_dirty = False

    # Pass 1: primary supplement evidence audits
    for rp, meta, text in audit_files:
        raw_obj = extract_json_block(text)
        if not raw_obj:
            stats["invalid_skipped"] += 1
            processed.add(rp.stem)
            processed_dirty = True
            continue
        entry, reason = validate_supplement_entry(
            raw_obj,
            expected_verdict=meta.get("verdict", ""),
            pmid_verifier=pmid_verifier,
        )
        if entry is None:
            print(f"[supp_ingest] skipped {rp.name}: {reason}")
            stats["invalid_skipped"] += 1
            processed.add(rp.stem)
            processed_dirty = True
            continue

        if is_rx:
            entry["rx"] = True

        sid = entry["id"]
        if sid in atlas_ids or sid in pending_by_id:
            processed.add(rp.stem)
            processed_dirty = True
            continue

        new_backlog = _remove_from_backlog(backlog, sid, entry["name_en"])
        if len(new_backlog) != len(backlog):
            backlog = new_backlog
            backlog_dirty = True

        if entry["tier"] in (2, 3):
            atlas.append(entry)
            atlas_ids.add(sid)
            atlas_dirty = True
            stats["published"] += 1
        else:
            staged = {
                "id": sid,
                "author_node": meta.get("author_node") or "unknown-agent",
                "report_id": rp.stem,
                "staged_at_utc": datetime.now(timezone.utc).isoformat(),
                "entry": entry,
            }
            pending.append(staged)
            pending_by_id[sid] = staged
            pending_dirty = True
            stats["staged_redteam"] += 1

        processed.add(rp.stem)
        processed_dirty = True

    # Pass 2: independent Red-Team checks on staged Tier 1 / Tier 4 entries
    for rp, meta, text in redteam_files:
        tk = meta.get("task_key", "")
        cand_id = _slugify(tk.split(":", 1)[1] if ":" in tk else "")
        if not cand_id:
            raw_obj = extract_json_block(text) or {}
            cand_id = _slugify(str(raw_obj.get("candidate_id") or raw_obj.get("id") or ""))
        staged = pending_by_id.get(cand_id)
        if not staged:
            continue

        reviewer = (meta.get("author_node") or "").strip().lower()
        author = str(staged.get("author_node") or "").strip().lower()
        if not reviewer or reviewer == author:
            stats["self_review_ignored"] += 1
            continue

        verdict = meta.get("verdict", "").strip().upper()
        entry = dict(staged.get("entry") or {})
        if verdict == "APPROVE":
            if entry["id"] not in atlas_ids:
                atlas.append(entry)
                atlas_ids.add(entry["id"])
                atlas_dirty = True
            pending = [p for p in pending if p.get("id") != cand_id]
            pending_by_id.pop(cand_id, None)
            pending_dirty = True
            stats["promoted_redteam"] += 1
        elif verdict in ("DOWNGRADE_TIER_2", "DOWNGRADE_TIER_3"):
            entry["tier"] = 2 if verdict == "DOWNGRADE_TIER_2" else 3
            if entry["id"] not in atlas_ids:
                atlas.append(entry)
                atlas_ids.add(entry["id"])
                atlas_dirty = True
            pending = [p for p in pending if p.get("id") != cand_id]
            pending_by_id.pop(cand_id, None)
            pending_dirty = True
            stats["downgraded_redteam"] += 1
        elif verdict == "REJECT":
            pending = [p for p in pending if p.get("id") != cand_id]
            pending_by_id.pop(cand_id, None)
            pending_dirty = True
            name_en = str(entry.get("name_en") or cand_id).strip()
            if name_en and not any(_slugify(b) == _slugify(name_en) for b in backlog):
                backlog.append(name_en)
                backlog_dirty = True
            stats["rejected_redteam"] += 1
        else:
            stats["invalid_skipped"] += 1

        processed.add(rp.stem)
        processed_dirty = True

    if atlas_dirty:
        _save_json(atlas_path, atlas)
    if backlog_dirty:
        _save_json(backlog_path, backlog)
    if pending_dirty:
        _save_json(pending_path, pending)
    if processed_dirty:
        _save_json(processed_path, sorted(processed))

    stats["changed"] = (
        stats["published"]
        + stats["staged_redteam"]
        + stats["promoted_redteam"]
        + stats["downgraded_redteam"]
        + stats["rejected_redteam"]
    )
    return stats


# ---------------------------------------------------------------------------
# Perpetual Atlas loops: atlas_expansion, interaction_evidence_audit, evidence_refresh
# ---------------------------------------------------------------------------

VALID_INTERACTION_TYPES = {"SYNERGY", "CAUTION", "CONTRAINDICATION", "NEUTRAL"}
REQUIRED_INTERACTION_TEXT_FIELDS = (
    "name_fr",
    "name_en",
    "subtitle_fr",
    "subtitle_en",
    "verdict_fr",
    "verdict_en",
    "mechanism_fr",
    "mechanism_en",
    "clinical_evidence_fr",
    "clinical_evidence_en",
    "guidance_fr",
    "guidance_en",
)
_PAIR_SLUG_RE = re.compile(r"^[a-z0-9_]{3,64}$")


def _slugify_pair(val: str) -> str:
    s = re.sub(r"[^a-z0-9]+", "_", str(val or "").strip().lower()).strip("_")
    s = re.sub(r"_+", "_", s)
    return s[:64].strip("_")


def ingest_atlas_expansions(
    reports_dir: Path,
    supp_atlas_path: Path,
    supp_backlog_path: Path,
    supp_pending_path: Path,
    gen_atlas_path: Path,
    gen_backlog_path: Path,
    gen_pending_path: Path,
    processed_path: Path,
    pmid_verifier: Callable[[list[str]], tuple[list[str], list[str]]] | None = None,
) -> dict:
    """Ingest PubMed-verified atlas_expansion candidate lists into OTC/Rx backlogs."""
    stats = {
        "added_otc": 0,
        "added_rx": 0,
        "invalid_skipped": 0,
        "duplicates_skipped": 0,
        "changed": 0,
    }
    if not reports_dir.exists():
        return stats

    supp_atlas: list[dict] = _load_json(supp_atlas_path, [])
    supp_backlog: list[str] = _load_json(supp_backlog_path, [])
    supp_pending: list[dict] = _load_json(supp_pending_path, [])
    gen_atlas: list[dict] = _load_json(gen_atlas_path, [])
    gen_backlog: list[str] = _load_json(gen_backlog_path, [])
    gen_pending: list[dict] = _load_json(gen_pending_path, [])
    processed_list: list[str] = _load_json(processed_path, [])
    processed: set[str] = set(processed_list)

    def _collect_existing(atlas: list[dict], backlog: list[str], pending: list[dict]) -> tuple[set[str], list[str]]:
        slugs: set[str] = set()
        lows: list[str] = []
        for x in atlas:
            if isinstance(x, dict):
                if x.get("id"):
                    slugs.add(_slugify(str(x["id"])))
                if x.get("name_en"):
                    s = str(x["name_en"]).strip().lower()
                    slugs.add(_slugify(s))
                    lows.append(s)
        for p in pending:
            if isinstance(p, dict):
                if p.get("id"):
                    slugs.add(_slugify(str(p["id"])))
                en = str((p.get("entry") or {}).get("name_en") or "").strip().lower()
                if en:
                    slugs.add(_slugify(en))
                    lows.append(en)
        for b in backlog:
            bs = str(b or "").strip()
            if bs:
                slugs.add(_slugify(bs))
                lows.append(bs.lower())
        return slugs, lows

    def _is_dup(name: str, slugs: set[str], lows: list[str]) -> bool:
        sl = _slugify(name)
        nl = name.strip().lower()
        if not sl or sl in slugs:
            return True
        for ex in lows:
            if min(len(nl), len(ex)) >= 5 and (nl == ex or nl in ex or ex in nl):
                return True
        return False

    otc_slugs, otc_lows = _collect_existing(supp_atlas, supp_backlog, supp_pending)
    rx_slugs, rx_lows = _collect_existing(gen_atlas, gen_backlog, gen_pending)

    supp_backlog_dirty = False
    gen_backlog_dirty = False
    processed_dirty = False
    verifier = pmid_verifier or verify_pmids_live

    for rp in sorted(reports_dir.glob("*.md")):
        if rp.stem in processed:
            continue
        text = rp.read_text(encoding="utf-8", errors="replace")
        meta = parse_report_header(text)
        if meta.get("type", "").strip().lower() != "atlas_expansion":
            continue

        raw_obj = extract_json_block(text)
        if not isinstance(raw_obj, dict):
            stats["invalid_skipped"] += 1
            processed.add(rp.stem)
            processed_dirty = True
            continue

        target = str(raw_obj.get("target") or "").strip().lower()
        if target not in ("otc", "rx"):
            tk = meta.get("task_key", "").lower()
            if ":rx:" in tk:
                target = "rx"
            elif ":otc:" in tk:
                target = "otc"
        candidates = raw_obj.get("candidates")
        if target not in ("otc", "rx") or not isinstance(candidates, list) or not candidates:
            stats["invalid_skipped"] += 1
            processed.add(rp.stem)
            processed_dirty = True
            continue

        trimmed_cands = [c for c in candidates[:15] if isinstance(c, dict)]
        cand_pmids = [str(c.get("pmid") or "").strip() for c in trimmed_cands if _PMID_RE.fullmatch(str(c.get("pmid") or "").strip())]
        valid_pmids_list, _ = verifier(cand_pmids) if cand_pmids else ([], [])
        valid_pmids = set(valid_pmids_list)

        for c in trimmed_cands:
            name = str(c.get("name") or "").strip()
            pmid = str(c.get("pmid") or "").strip()
            if not (3 <= len(name) <= 90) or pmid not in valid_pmids:
                stats["invalid_skipped"] += 1
                continue
            if target == "otc":
                if _is_dup(name, otc_slugs, otc_lows):
                    stats["duplicates_skipped"] += 1
                    continue
                supp_backlog.append(name)
                otc_slugs.add(_slugify(name))
                otc_lows.append(name.lower())
                supp_backlog_dirty = True
                stats["added_otc"] += 1
            else:
                if _is_dup(name, rx_slugs, rx_lows):
                    stats["duplicates_skipped"] += 1
                    continue
                gen_backlog.append(name)
                rx_slugs.add(_slugify(name))
                rx_lows.append(name.lower())
                gen_backlog_dirty = True
                stats["added_rx"] += 1

        processed.add(rp.stem)
        processed_dirty = True

    if supp_backlog_dirty:
        _save_json(supp_backlog_path, supp_backlog)
    if gen_backlog_dirty:
        _save_json(gen_backlog_path, gen_backlog)
    if processed_dirty:
        _save_json(processed_path, sorted(processed))

    stats["changed"] = stats["added_otc"] + stats["added_rx"]
    return stats


def validate_interaction_entry(
    entry: dict,
    expected_verdict: str = "",
    pmid_verifier: Callable[[list[str]], tuple[list[str], list[str]]] | None = None,
) -> tuple[dict | None, str]:
    """Validate bilingual OTC×OTC / OTC×Rx interaction entry and live-verify PMIDs."""
    if not isinstance(entry, dict):
        return None, "ENTRY_NOT_OBJECT"

    pair_a = str(entry.get("pair_a") or "").strip()
    pair_b = str(entry.get("pair_b") or "").strip()
    if not (2 <= len(pair_a) <= 90) or not (2 <= len(pair_b) <= 90):
        return None, "INVALID_PAIR"

    raw_id = str(entry.get("id") or f"{pair_a}_plus_{pair_b}").strip()
    slug = _slugify_pair(raw_id)
    if not _PAIR_SLUG_RE.fullmatch(slug):
        return None, "INVALID_ID"

    itype = str(entry.get("interaction_type") or "").strip().upper()
    if itype not in VALID_INTERACTION_TYPES:
        return None, "INVALID_INTERACTION_TYPE"
    ev = str(expected_verdict or "").strip().upper()
    if ev in VALID_INTERACTION_TYPES and ev != itype:
        return None, "INTERACTION_VERDICT_MISMATCH"

    try:
        severity = int(entry.get("severity"))
    except Exception:
        return None, "INVALID_SEVERITY"
    if severity not in (1, 2, 3, 4):
        return None, "INVALID_SEVERITY"

    sanitized: dict = {
        "id": slug,
        "pair_a": pair_a,
        "pair_b": pair_b,
        "interaction_type": itype,
        "severity": severity,
    }
    for field in REQUIRED_INTERACTION_TEXT_FIELDS:
        val = str(entry.get(field) or "").strip()
        if field.startswith("name_"):
            min_len, max_len = 2, 140
        elif field.startswith("subtitle_"):
            min_len, max_len = 4, 240
        else:
            min_len, max_len = 15, 1200
        if len(val) < min_len or len(val) > max_len:
            return None, f"INVALID_FIELD_{field.upper()}"
        sanitized[field] = val

    raw_pmids = entry.get("pmids")
    if not isinstance(raw_pmids, list) or not (1 <= len(raw_pmids) <= 8):
        return None, "PMIDS_REQUIRED"
    norm_pmids = [str(p).strip() for p in raw_pmids if str(p).strip()]
    if not norm_pmids or any(not _PMID_RE.fullmatch(p) for p in norm_pmids):
        return None, "INVALID_PMID_FORMAT"

    verifier = pmid_verifier or verify_pmids_live
    valid_pmids, invalid_pmids = verifier(norm_pmids)
    if invalid_pmids or not valid_pmids:
        return None, f"UNVERIFIED_PMIDS:{','.join(invalid_pmids[:5]) or 'NONE'}"
    sanitized["pmids"] = valid_pmids

    clean_refs: list[dict[str, str]] = []
    raw_refs = entry.get("refs") or []
    if isinstance(raw_refs, list):
        for rf in raw_refs[:6]:
            if not isinstance(rf, dict):
                continue
            label = str(rf.get("label") or "").strip()[:140]
            url = str(rf.get("url") or "").strip()
            if not label or not url.startswith("https://") or len(url) > 400 or any(ch.isspace() for ch in url):
                return None, "INVALID_REF_URL"
            clean_refs.append({"label": label, "url": url})
    sanitized["refs"] = clean_refs
    sanitized["audited_at_utc"] = datetime.now(timezone.utc).isoformat()
    return sanitized, "OK"


def _canonical_pair_key(a: str, b: str) -> str:
    sa, sb = sorted((_slugify(a), _slugify(b)))
    return f"{sa}__{sb}"


def ingest_interaction_reports(
    reports_dir: Path,
    atlas_path: Path,
    backlog_path: Path,
    processed_path: Path,
    pmid_verifier: Callable[[list[str]], tuple[list[str], list[str]]] | None = None,
) -> dict:
    """Ingest PubMed-verified interaction_evidence_audit reports safely."""
    stats = {
        "published": 0,
        "invalid_skipped": 0,
        "duplicates_skipped": 0,
        "changed": 0,
    }
    if not reports_dir.exists():
        return stats

    atlas: list[dict] = _load_json(atlas_path, [])
    backlog: list[dict] = _load_json(backlog_path, [])
    processed_list: list[str] = _load_json(processed_path, [])
    processed: set[str] = set(processed_list)

    atlas_ids = {str(x.get("id") or "").strip() for x in atlas if isinstance(x, dict)}
    atlas_pairs = {
        _canonical_pair_key(str(x.get("pair_a") or ""), str(x.get("pair_b") or ""))
        for x in atlas
        if isinstance(x, dict)
    }

    atlas_dirty = False
    backlog_dirty = False
    processed_dirty = False

    for rp in sorted(reports_dir.glob("*.md")):
        if rp.stem in processed:
            continue
        text = rp.read_text(encoding="utf-8", errors="replace")
        meta = parse_report_header(text)
        if meta.get("type", "").strip().lower() != "interaction_evidence_audit":
            continue

        raw_obj = extract_json_block(text)
        if not raw_obj:
            stats["invalid_skipped"] += 1
            processed.add(rp.stem)
            processed_dirty = True
            continue

        entry, reason = validate_interaction_entry(
            raw_obj,
            expected_verdict=meta.get("verdict", ""),
            pmid_verifier=pmid_verifier,
        )
        if entry is None:
            print(f"[interaction_ingest] skipped {rp.name}: {reason}")
            stats["invalid_skipped"] += 1
            processed.add(rp.stem)
            processed_dirty = True
            continue

        pkey = _canonical_pair_key(entry["pair_a"], entry["pair_b"])
        if entry["id"] in atlas_ids or pkey in atlas_pairs:
            stats["duplicates_skipped"] += 1
            processed.add(rp.stem)
            processed_dirty = True
            continue

        atlas.append(entry)
        atlas_ids.add(entry["id"])
        atlas_pairs.add(pkey)
        atlas_dirty = True
        stats["published"] += 1

        new_backlog = [
            b for b in backlog
            if not (isinstance(b, dict) and _canonical_pair_key(str(b.get("pair_a") or ""), str(b.get("pair_b") or "")) == pkey)
        ]
        if len(new_backlog) != len(backlog):
            backlog = new_backlog
            backlog_dirty = True

        processed.add(rp.stem)
        processed_dirty = True

    if atlas_dirty:
        _save_json(atlas_path, atlas)
    if backlog_dirty:
        _save_json(backlog_path, backlog)
    if processed_dirty:
        _save_json(processed_path, sorted(processed))

    stats["changed"] = stats["published"]
    return stats


def ingest_evidence_refreshes(
    reports_dir: Path,
    atlas_path: Path,
    processed_path: Path,
    target_scope: str = "otc",
    pmid_verifier: Callable[[list[str]], tuple[list[str], list[str]]] | None = None,
) -> dict:
    """Ingest PubMed-verified evidence_refresh updates for published OTC or Rx entries."""
    stats = {
        "updated": 0,
        "confirmed": 0,
        "invalid_skipped": 0,
        "changed": 0,
    }
    if not reports_dir.exists():
        return stats

    scope = target_scope.strip().lower()
    prefix = f"evidence_refresh:{scope}:"
    atlas: list[dict] = _load_json(atlas_path, [])
    processed_list: list[str] = _load_json(processed_path, [])
    processed: set[str] = set(processed_list)
    idx_by_id = {str(x.get("id") or "").strip(): i for i, x in enumerate(atlas) if isinstance(x, dict)}

    atlas_dirty = False
    processed_dirty = False
    verifier = pmid_verifier or verify_pmids_live
    now_iso = datetime.now(timezone.utc).isoformat()

    for rp in sorted(reports_dir.glob("*.md")):
        if rp.stem in processed:
            continue
        text = rp.read_text(encoding="utf-8", errors="replace")
        meta = parse_report_header(text)
        if meta.get("type", "").strip().lower() != "evidence_refresh":
            continue
        tk = meta.get("task_key", "").strip()
        if not tk.lower().startswith(prefix):
            continue

        parts = tk.split(":")
        slug = _slugify(parts[2] if len(parts) >= 3 else "")
        idx = idx_by_id.get(slug)
        if idx is None:
            stats["invalid_skipped"] += 1
            processed.add(rp.stem)
            processed_dirty = True
            continue

        verdict = meta.get("verdict", "").strip().upper()
        raw_obj = extract_json_block(text) or {}
        if verdict == "UPDATED":
            entry, reason = validate_supplement_entry(
                raw_obj,
                expected_verdict="",
                pmid_verifier=verifier,
            )
            if entry is None:
                print(f"[refresh_ingest] skipped {rp.name}: {reason}")
                stats["invalid_skipped"] += 1
                processed.add(rp.stem)
                processed_dirty = True
                continue
            entry["id"] = slug
            if scope == "rx":
                entry["rx"] = True
            entry["last_refreshed_utc"] = now_iso
            atlas[idx] = entry
            atlas_dirty = True
            stats["updated"] += 1
        elif verdict == "CONFIRMED":
            cur = dict(atlas[idx])
            cur["last_refreshed_utc"] = now_iso
            new_pmids_raw = raw_obj.get("new_pmids") if isinstance(raw_obj, dict) else None
            if isinstance(new_pmids_raw, list) and new_pmids_raw:
                cand = [str(p).strip() for p in new_pmids_raw if _PMID_RE.fullmatch(str(p).strip())]
                if cand:
                    valid_new, _ = verifier(cand)
                    existing_pmids = [str(p).strip() for p in (cur.get("pmids") or [])]
                    for npid in valid_new:
                        if npid not in existing_pmids and len(existing_pmids) < 8:
                            existing_pmids.append(npid)
                    cur["pmids"] = existing_pmids
            atlas[idx] = cur
            atlas_dirty = True
            stats["confirmed"] += 1
        else:
            stats["invalid_skipped"] += 1

        processed.add(rp.stem)
        processed_dirty = True

    if atlas_dirty:
        _save_json(atlas_path, atlas)
    if processed_dirty:
        _save_json(processed_path, sorted(processed))

    stats["changed"] = stats["updated"] + stats["confirmed"]
    return stats
