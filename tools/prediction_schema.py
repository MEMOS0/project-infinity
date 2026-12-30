"""Canonical prediction schema (v1) — normalization VIEW layer.

Never mutates original records. Normalizes the heterogeneous legacy status/timestamp
conventions into a canonical form. Records that cannot be unambiguously interpreted
are quarantined and surfaced, never silently coerced.

Canonical output fields:
  id, created_at (aware UTC or None), resolution_time (market event time, or None),
  learned_time (when the system scored it, or None), outcome ('hit'|'miss'|None),
  status ('open'|'resolved'|'cancelled'|'invalid'|'quarantined'),
  family (or None), confidence, quality_flags, provenance
"""
from datetime import datetime, timezone

SCHEMA_VERSION = 'pred-schema-v1'


def parse_ts(s):
    """Parse heterogeneous ISO-ish timestamps into aware UTC datetime. None on failure."""
    if not s or not isinstance(s, str):
        return None
    t = s.strip()
    try:
        if t.endswith('Z'):
            dt = datetime.fromisoformat(t[:-1] + '+00:00')
        elif '+' in t[10:] or t.count('-') > 2 and '-' in t[10:]:
            dt = datetime.fromisoformat(t)
        else:
            dt = datetime.fromisoformat(t)
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        return dt.astimezone(timezone.utc)
    except (ValueError, TypeError):
        return None


def _first_ts(raw, keys):
    for k in keys:
        v = raw.get(k)
        if v:
            dt = parse_ts(str(v)[:40]) if not isinstance(v, (int, float)) else datetime.fromtimestamp(v / 1000 if v > 1e12 else v, tz=timezone.utc)
            if dt:
                return dt
    return None


def canonicalize(raw):
    """Return canonical prediction dict. Original record untouched."""
    flags = []
    status_raw = raw.get('status')
    # outcome extraction: explicit verdict wins for 'resolved' status; direct otherwise
    outcome = None
    if status_raw in ('hit', 'scored-hit'):
        outcome = 'hit'
    elif status_raw in ('miss', 'scored-miss'):
        outcome = 'miss'
    elif status_raw == 'resolved':
        v = raw.get('verdict')
        if v in ('hit', 'miss'):
            outcome = v
            flags.append('outcome-from-verdict-field')
        else:
            flags.append('resolved-without-verdict')
    elif status_raw == 'open':
        outcome = None
    elif status_raw is None:
        flags.append('status-missing')

    # canonical status
    if outcome in ('hit', 'miss'):
        status = 'resolved'
    elif status_raw == 'open':
        status = 'open'
    elif status_raw in ('cancelled', 'void'):
        status = 'cancelled'
    elif status_raw == 'invalid':
        status = 'invalid'
    elif status_raw is None and raw.get('expires'):
        # treatable as open if it has an expiry and no outcome
        status = 'open'
        flags.append('status-inferred-open-from-expiry')
    else:
        status = 'quarantined'
        flags.append('unrecognized-status-convention')

    created_at = _first_ts(raw, ['created_utc', 'ts'])
    if created_at is None:
        flags.append('created-time-unknown')

    # market event resolution time — NEVER creation time, NEVER learned time
    resolution_time = _first_ts(raw, ['resolution_market_ts', 'resolved_ts', 'resolved_at'])
    res_implicit = False
    if resolution_time is None:
        # conservative fallback: the expiry of a time-bound prediction IS its market resolution
        # time; for barrier-touch predictions the true resolution is EARLIER, so using expiry
        # only DELAYS pool entry — the safe direction (never leaks future info).
        resolution_time = _first_ts(raw, ['expires_utc', 'expires', 'score_after', 'score_after_utc'])
        if resolution_time is not None:
            res_implicit = True
    # learned time — when the system recorded the score
    learned_time = _first_ts(raw, ['scored_utc', 'scored_at'])

    if res_implicit:
        flags.append('resolution-time-implicit-expiry')
    if outcome in ('hit', 'miss') and resolution_time is None and learned_time is None:
        flags.append('resolution-time-unknown')
    elif outcome in ('hit', 'miss') and resolution_time is None:
        # we know when we learned it but not the market event time; usable for brier, not base-rate pools
        flags.append('market-resolution-time-unknown')

    fam = raw.get('family')
    if not fam:
        flags.append('family-missing')

    return {
        'id': raw.get('id'),
        'created_at': created_at.isoformat() if created_at else None,
        'resolution_time': resolution_time.isoformat() if resolution_time else None,
        'learned_time': learned_time.isoformat() if learned_time else None,
        'outcome': outcome,
        'status': status,
        'family': fam,
        'confidence': float(raw.get('confidence', 0.5)),
        'quality_flags': flags,
        'provenance': 'legacy-v1-normalized',
        '_created_dt': created_at,
        '_resolution_dt': resolution_time,
        '_learned_dt': learned_time,
    }


def reconcile(canonical_rows):
    """Accounting: total = open + resolved + cancelled + invalid + quarantined. Nothing disappears."""
    counts = {'open': 0, 'resolved': 0, 'cancelled': 0, 'invalid': 0, 'quarantined': 0}
    for r in canonical_rows:
        counts[r['status']] = counts.get(r['status'], 0) + 1
    total = sum(counts.values())
    counts['total'] = total
    counts['reconciles'] = (total == len(canonical_rows))
    return counts
