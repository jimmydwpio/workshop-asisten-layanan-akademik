#!/usr/bin/env python3
"""Delete 3 unused chatflow apps in the running Dify 1.19.0 POC.

Route (from dify-src/api/controllers/console/app/app.py, AppApi.delete):
  DELETE /console/api/apps/<id>   -> 204 No Content

Each target name must resolve to exactly one app id before anything is deleted;
the script aborts without deleting if any name has 0 or >1 matches.
Secrets and tokens are never printed. Login reuses e2e.py helpers (ensure_login, S, CON).
"""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from e2e import S, CON, ensure_login  # noqa: E402

TARGET_NAMES = [
    "DL chatflow C-gpt-oss-120b-k8",
    "DL chatflow C-gpt-oss-120b-k5",
    "DL chatflow C-gpt-oss-120b-k5-r1",
]


def csrf_headers():
    return {"X-CSRF-Token": S.cookies.get("csrf_token", "")}


def list_all_apps():
    items, page = [], 1
    while True:
        r = S.get(f"{CON}/apps", params={"page": page, "limit": 100}, timeout=60)
        assert r.status_code == 200, f"GET /apps -> {r.status_code}"
        body = r.json()
        items.extend(body["data"])
        if not body.get("has_more"):
            return items
        page += 1


def main():
    ensure_login()
    S.headers["X-CSRF-Token"] = S.cookies.get("csrf_token", "")  # required on GET too in this build
    print("login ok", flush=True)

    apps = list_all_apps()
    print(f"apps listed: {len(apps)}", flush=True)

    # Resolve every target to exactly one id BEFORE deleting anything.
    plan = []
    for name in TARGET_NAMES:
        hits = [a for a in apps if a.get("name") == name]
        if len(hits) != 1:
            print(f"ABORT: {name!r} matched {len(hits)} apps; nothing deleted", flush=True)
            sys.exit(1)
        plan.append((name, hits[0]["id"]))
    print("resolved:", flush=True)
    for name, app_id in plan:
        print(f"  {name!r} -> {app_id}", flush=True)

    for name, app_id in plan:
        r = S.delete(f"{CON}/apps/{app_id}", headers=csrf_headers(), timeout=60)
        if r.status_code != 204:
            print(f"FAILED: DELETE {name!r} -> HTTP {r.status_code}", flush=True)
            sys.exit(1)
        print(f"deleted {name!r} (HTTP {r.status_code})", flush=True)

    remaining = {a.get("name") for a in list_all_apps()}
    still = [n for n in TARGET_NAMES if n in remaining]
    if still:
        print(f"VERIFY FAILED: still present: {still}", flush=True)
        sys.exit(1)
    print(f"VERIFY OK: none of {len(TARGET_NAMES)} target names remain", flush=True)


if __name__ == "__main__":
    main()
