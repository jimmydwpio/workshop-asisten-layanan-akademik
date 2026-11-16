#!/usr/bin/env python3
"""Rename 4 Dify apps and 3 knowledge bases (datasets) in the running Dify 1.19.0.

Routes (from dify-src/api/controllers/console):
  apps:      POST  /console/api/apps/<id>/name   body {"name": ...}   (app/app.py AppNameApi -> apps.console.rename, name only)
  datasets:  PATCH /console/api/datasets/<id>    body {"name": ...}   (datasets/datasets.py DatasetApi.patch, exclude_unset=True)

Nothing is deleted. Before/after GET snapshots are compared per object; only the name
(and server-side updated_at) may differ. Secrets and tokens are never printed.
Login reuses e2e.py helpers (ensure_login, S, CON).
"""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from e2e import S, CON, ensure_login  # noqa: E402

APP_MAP = {
    "DL chat B-gpt-oss-120b-k5": "Asisten Layanan Akademik",
    "DL chatflow C-gpt-oss-120b-k5-r2": "Asisten Layanan Akademik (Chatflow)",
    "Digital Library Chatbot": "Demo Baseline 500-100",
    "DL chat B-gpt-oss-120b-k8": "Demo Chunk Kecil 300-50",
}
KB_MAP = {
    "DL-800-100": "Dokumen Akademik (800-100)",
    "DL-300-50": "Dokumen Akademik (300-50)",
    "Digital Library": "Dokumen Akademik (500-100)",
}
IGNORE_KEYS = {"name", "updated_at"}


def csrf_headers():
    return {"X-CSRF-Token": S.cookies.get("csrf_token", "")}


def list_all(path, key="data"):
    items, page = [], 1
    while True:
        r = S.get(f"{CON}{path}", params={"page": page, "limit": 100}, timeout=60)
        assert r.status_code == 200, f"GET {path} -> {r.status_code}"
        body = r.json()
        items.extend(body[key])
        if not body.get("has_more"):
            return items
        page += 1


def get_one(path):
    r = S.get(f"{CON}{path}", timeout=60)
    assert r.status_code == 200, f"GET {path} -> {r.status_code}"
    return r.json()


def find_unique(items, name):
    hits = [x for x in items if x.get("name") == name]
    return hits


def diff_keys(before, after):
    keys = set(before) | set(after)
    return sorted(k for k in keys if k not in IGNORE_KEYS and before.get(k) != after.get(k))


def rename_one(kind, obj_id, old, new, get_path, post):
    before = get_one(get_path(obj_id))
    if before.get("name") == new:
        print(f"[{kind}] already named: {new!r} (id skipped)", flush=True)
        return "skipped"
    status = post(obj_id)
    assert status == 200, f"[{kind}] rename {old!r} -> {new!r} failed with HTTP {status}"
    after = get_one(get_path(obj_id))
    assert after.get("name") == new, f"[{kind}] name not updated for {old!r}: got {after.get('name')!r}"
    changed = diff_keys(before, after)
    print(f"[{kind}] renamed {old!r} -> {new!r}; other changed keys: {changed or 'none'}", flush=True)
    return "renamed"


def main():
    ensure_login()
    S.headers["X-CSRF-Token"] = S.cookies.get("csrf_token", "")  # required on GET too in this build
    print("login ok", flush=True)

    apps = list_all("/apps")
    kbs = list_all("/datasets")
    print(f"apps listed: {len(apps)}, datasets listed: {len(kbs)}", flush=True)

    # Resolve every mapping to exactly one id BEFORE mutating anything.
    plan = []
    for old, new in APP_MAP.items():
        hits = find_unique(apps, old)
        if not hits and find_unique(apps, new):
            print(f"[app] {old!r} not found but {new!r} exists (already renamed)", flush=True)
            continue
        assert len(hits) == 1, f"[app] {old!r}: expected 1 match, got {len(hits)}"
        plan.append(("app", hits[0]["id"], old, new))
    for old, new in KB_MAP.items():
        hits = find_unique(kbs, old)
        if not hits and find_unique(kbs, new):
            print(f"[kb] {old!r} not found but {new!r} exists (already renamed)", flush=True)
            continue
        assert len(hits) == 1, f"[kb] {old!r}: expected 1 match, got {len(hits)}"
        plan.append(("kb", hits[0]["id"], old, new))

    results = []
    for kind, obj_id, old, new in plan:
        if kind == "app":
            res = rename_one(
                "app", obj_id, old, new,
                get_path=lambda i: f"/apps/{i}",
                post=lambda i, n=new: S.post(f"{CON}/apps/{i}/name", json={"name": n}, headers=csrf_headers(), timeout=60).status_code,
            )
        else:
            res = rename_one(
                "kb", obj_id, old, new,
                get_path=lambda i: f"/datasets/{i}",
                post=lambda i, n=new: S.patch(f"{CON}/datasets/{i}", json={"name": n}, headers=csrf_headers(), timeout=60).status_code,
            )
        results.append((kind, old, new, res))

    print("SUMMARY", flush=True)
    for kind, old, new, res in results:
        print(f"  {kind:4} {res:8} {old!r} -> {new!r}", flush=True)


if __name__ == "__main__":
    main()
