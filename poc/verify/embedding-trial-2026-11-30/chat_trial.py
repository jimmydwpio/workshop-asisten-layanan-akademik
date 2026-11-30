#!/usr/bin/env python3
"""Embedding trial phase 3: end-to-end chat over Dify 1.19.0 service API.

Arms: keyword (Trial Keyword chatbot), semantic (Trial Semantic chatbot),
chatflow (Asisten Layanan Akademik (Chatflow)). Keys are read from the
chmod 600 keys file at runtime; no secret is stored in this script.

Order: for round in 1..2, for question in order, for arm in arms.
Groq limit is 8K TPM per account: 30 s gap after every call; on 429/5xx/connection
error wait 60 s and retry up to 3 times, then record the error and continue.
Resumable: results.jsonl rows with status 200 are skipped on restart.
Writes trial.done or trial.failed in the output dir.
"""
import json
import os
import time
import traceback
import urllib.error
import urllib.request

OUT = "/home/jimmy/apps/asisten-layanan-akademik/poc/verify/embedding-trial-2026-11-30"
KEYS = "/home/jimmy/apps/asisten-layanan-akademik/.claude/logs/trial-app-keys.json"
SVC = "http://localhost:18080/v1/chat-messages"
RESULTS = os.path.join(OUT, "results.jsonl")
DONE = os.path.join(OUT, "trial.done")
FAILED = os.path.join(OUT, "trial.failed")
GAP = 30
RETRY_WAIT = 60
MAX_RETRIES = 3
ROUNDS = (1, 2)
ARMS = ["keyword", "semantic", "chatflow"]
QUESTIONS = [
    ("Q1", "Berapa biaya dan jangka waktu penyelesaian legalisasi ijazah?"),
    ("Q2", "Berapa biaya pendaftaran wisuda untuk mahasiswa non reguler?"),
    ("Q2b", "Kalau begitu, berapa lama jangka waktu penyelesaian pendaftaran wisuda tersebut?"),
    ("Q3", "Kapan Ujian Akhir Semester (UAS) Semester Gasal 2026/2027 dilaksanakan?"),
    ("Q4", "Ringkas dokumen Standar Pelayanan Pembuatan Surat Keterangan Mahasiswa Aktif."),
    ("O1", "Find papers about machine learning in healthcare."),
    ("O2", "Siapa rektor universitas ini tahun 1990?"),
]


def log(*parts):
    print(time.strftime("%H:%M:%S"), *parts, flush=True)


def load_rows():
    rows = []
    if os.path.exists(RESULTS):
        with open(RESULTS, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line:
                    rows.append(json.loads(line))
    return rows


def append_row(row):
    with open(RESULTS, "a", encoding="utf-8") as f:
        f.write(json.dumps(row, ensure_ascii=False) + "\n")
        f.flush()
        os.fsync(f.fileno())


def ask(key, query, conv_id):
    body = json.dumps({
        "inputs": {},
        "query": query,
        "response_mode": "blocking",
        "conversation_id": conv_id,
        "user": "trial",
    }).encode("utf-8")
    req = urllib.request.Request(SVC, data=body, method="POST", headers={
        "Authorization": "Bearer " + key,
        "Content-Type": "application/json",
    })
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            return r.status, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace")


def retryable(status):
    return status == 429 or status == "conn_error" or (isinstance(status, int) and 500 <= status <= 599)


def run_call(rnd, qid, query, arm, key, conv_id):
    attempts = 0
    t0 = time.time()
    while True:
        attempts += 1
        try:
            status, text = ask(key, query, conv_id)
        except Exception as e:  # connection refused, timeout, DNS, etc.
            status, text = "conn_error", repr(e)[:300]
        if status == 200 or not retryable(status) or attempts > MAX_RETRIES:
            break
        log(f"  {qid} {arm} HTTP {status}, waiting {RETRY_WAIT}s (attempt {attempts})")
        time.sleep(RETRY_WAIT)
    elapsed = round(time.time() - t0, 2)
    row = {
        "round": rnd, "qid": qid, "arm": arm, "query": query, "status": status,
        "answer": None, "conversation_id": None, "docs": [], "elapsed": elapsed,
        "attempts": attempts, "ts": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
    }
    if status == 200:
        d = json.loads(text)
        row["answer"] = d.get("answer", "")
        row["conversation_id"] = d.get("conversation_id")
        res = (d.get("metadata") or {}).get("retriever_resources") or []
        row["docs"] = [r.get("document_name") for r in res]
    else:
        row["error"] = str(text)[:300]
    time.sleep(GAP)
    return row


def main():
    os.makedirs(OUT, exist_ok=True)
    if os.path.exists(FAILED):
        os.remove(FAILED)
    with open(KEYS, encoding="utf-8") as f:
        keys = json.load(f)
    rows = load_rows()
    done = {(r["round"], r["qid"], r["arm"]) for r in rows if r.get("status") == 200}
    convs = {(r["round"], r["arm"]): r["conversation_id"] for r in rows
             if r["qid"] == "Q2" and r.get("status") == 200 and r.get("conversation_id")}
    log(f"resume: {len(done)} calls already done")
    for rnd in ROUNDS:
        for qid, query in QUESTIONS:
            for arm in ARMS:
                key_id = (rnd, qid, arm)
                if key_id in done:
                    log(f"skip {key_id}")
                    continue
                if qid == "Q2b":
                    conv_id = convs.get((rnd, arm))
                    if not conv_id:
                        log(f"skip {key_id}: no conversation_id from Q2")
                        append_row({"round": rnd, "qid": qid, "arm": arm, "query": query,
                                    "status": "skipped", "error": "no conversation_id from Q2 in this arm/round",
                                    "ts": time.strftime("%Y-%m-%dT%H:%M:%S%z")})
                        continue
                else:
                    conv_id = ""
                row = run_call(rnd, qid, query, arm, keys[arm]["key"], conv_id)
                append_row(row)
                log(f"{key_id} status={row['status']} elapsed={row['elapsed']} docs={row['docs']}")
                if qid == "Q2" and row["status"] == 200 and row["conversation_id"]:
                    convs[(rnd, arm)] = row["conversation_id"]
    final = load_rows()
    ok = sum(1 for r in final if r.get("status") == 200)
    with open(DONE, "w", encoding="utf-8") as f:
        f.write(f"done ok_rows={ok} total_rows={len(final)}\n")
    log(f"done ok_rows={ok} total_rows={len(final)}")


if __name__ == "__main__":
    try:
        main()
    except Exception:
        with open(FAILED, "w", encoding="utf-8") as f:
            f.write(traceback.format_exc()[-2000:])
        log("trial failed")
        raise
