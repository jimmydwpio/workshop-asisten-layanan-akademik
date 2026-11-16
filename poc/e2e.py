#!/usr/bin/env python3
"""Re-runnable E2E PoC: Groq LLM in Dify + Knowledge Base + RAG chat app + control arm.

Run: /home/jimmy/apps/poc-workshop/poc/.venv/bin/python /home/jimmy/apps/poc-workshop/poc/e2e.py
(needs requests; no pypdf needed at runtime, ground truth excerpts are pinned below
and were extracted verbatim with pypdf from sample-docs/*.pdf).
Writes poc/results.json and poc/results.md. Never prints the Groq key.
"""
import base64, json, os, re, subprocess, sys, threading, time
import requests

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DOCS = os.path.join(ROOT, "sample-docs")
BASE = "http://localhost:18080"
CON = BASE + "/console/api"
SVC = BASE + "/v1"
EMAIL, NAME, PASSWORD = "poc@example.com", "POC", "Poc12345!"
PROVIDER = "langgenius/groq/groq"
KB_NAME, APP_NAME = "Digital Library", "Digital Library Chatbot"
CHUNK_TOKENS, TOP_K = 500, 5
RAG_GAP = 25  # seconds between Dify->Groq calls, keeps under the 8K TPM org limit
GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"

SYSTEM_PROMPT = (
    "Kamu adalah asisten perpustakaan digital kampus. Jawab HANYA berdasarkan konteks dokumen yang diberikan. "
    "Sebutkan nama dokumen sumber dalam jawaban. Jika konteks tidak memuat jawabannya, jawab persis: "
    "\"Tidak ditemukan di dokumen\" (Not found in the documents) dan jangan mengarang. "
    "Jawab dalam bahasa pengguna.\n\nKonteks:\n{{#context#}}"
)
CONTROL_SYSTEM = SYSTEM_PROMPT.replace("\n\nKonteks:\n{{#context#}}", "\n\n(Tidak ada konteks dokumen yang tersedia.)")

PDF = {
    "legalisir": "Daftar-Legalisir-Ijazah.pdf",
    "wisuda": "SPP-Pendaftaran-Wisuda.pdf",
    "kalender": "REVISI-KALENDER-AKADEMIK-2026-2027.pdf",
    "skma": "STANDAR-PELAYANAN-PEMBUATAN-SURAT-KETERANGAN-MAHASISWA-AKTIF.pdf",
}
# id, question, expected doc, verbatim ground-truth excerpt (pypdf text), regex of required facts, conv group
QUESTIONS = [
    dict(id="Q1", q="Berapa biaya dan jangka waktu penyelesaian legalisasi ijazah?", doc=PDF["legalisir"],
         gt="3 Jangka Waktu Penyelesaian Maks 3 hari | 4 Biaya/Tarif Tidak dipungut biaya",
         facts=[r"3 hari", r"tidak dipungut|gratis|tanpa biaya"], forbid=r"650\.?000"),
    dict(id="Q2", q="Berapa biaya pendaftaran wisuda untuk mahasiswa non reguler?", doc=PDF["wisuda"],
         gt="- Rp. 650.000,- bagi mahasiswa non reguler", facts=[r"650\.?000"], conv="wisuda"),
    dict(id="Q2b", q="Kalau begitu, berapa lama jangka waktu penyelesaian pendaftaran wisuda tersebut?",
         doc=PDF["wisuda"], gt="3 Jangka Waktu Penyelesaian ± 1 bulan", facts=[r"1 bulan|satu bulan"],
         conv="wisuda", followup=True),
    dict(id="Q3", q="Kapan Ujian Akhir Semester (UAS) Semester Gasal 2026/2027 dilaksanakan?", doc=PDF["kalender"],
         gt="07 s.d 11 Desember 2026 Ujian Akhir Semester (UAS)", facts=[r"0?7\D{1,10}11 Desember 2026"]),
    dict(id="Q4", q="Ringkas dokumen Standar Pelayanan Pembuatan Surat Keterangan Mahasiswa Aktif.", doc=PDF["skma"],
         gt="1. Persyaratan Pelayanan Terdaftar dan aktif sebagai mahasiswa | Pelayanan melalui Online.mis.pens.ac.id | "
            "Mahasiswa entry data di Online.mis.pens.ac.id | Proses Tanda Tangan Pejabat Yang berwenang",
         facts=[r"online\.mis\.pens\.ac\.id", r"aktif"]),
    dict(id="O1", q="Find papers about machine learning in healthcare.", doc=None, gt="(out of scope: tidak ada di dokumen)",
         oos=True),
    dict(id="O2", q="Siapa rektor universitas ini tahun 1990?", doc=None, gt="(out of scope: tidak ada di dokumen)",
         oos=True),
]
HIT_QS = [x for x in QUESTIONS if x["id"] != "Q2b"]
REFUSAL = re.compile(r"tidak ditemukan di dokumen|not found in the documents", re.I)

routes = []
problems = []
def route(method, path):
    r = f"{method} {path}"
    if r not in routes:
        routes.append(r)

S = requests.Session()
def con(method, path, ok=(200, 201, 202, 204), **kw):
    route(method, "/console/api" + re.sub(r"[0-9a-f]{8}-[0-9a-f-]{27}", "<uuid>", path))
    h = kw.pop("headers", {})
    if S.cookies.get("csrf_token"):
        h["X-CSRF-Token"] = S.cookies.get("csrf_token")
    r = S.request(method, CON + path, headers=h, timeout=kw.pop("timeout", 120), **kw)
    if r.status_code not in ok:
        raise RuntimeError(f"{method} {path} -> {r.status_code}: {r.text[:400]}")
    try:
        return r.json()
    except Exception:
        return {}

def log(*a):
    print(time.strftime("%H:%M:%S"), *a, flush=True)

# ---- docker stats sampler (task 3)
samples = []
stop = threading.Event()
def to_mib(s):
    m = re.match(r"([\d.]+)\s*([KMG]i?B)", s)
    v, u = float(m.group(1)), m.group(2)
    return v * {"KiB": 1 / 1024, "MiB": 1, "GiB": 1024, "kB": 1 / 1024, "MB": 1, "GB": 1024}[u]
def mem_total():
    out = subprocess.run(["docker", "stats", "--no-stream", "--format", "{{.Name}}|{{.MemUsage}}"],
                         capture_output=True, text=True).stdout
    tot = 0.0
    for ln in out.splitlines():
        n, m = ln.split("|")
        if n.startswith("dify-"):
            tot += to_mib(m.split("/")[0].strip())
    return tot
def sampler():
    while not stop.is_set():
        try:
            samples.append(mem_total())
        except Exception as e:
            problems.append(f"docker stats sample failed: {e}")
        stop.wait(10)

def main():
    res = {}
    idle = mem_total()
    res["idle_mib"] = idle
    log(f"idle RAM (sum dify-*): {idle:.0f} MiB")

    # a. setup + login
    st = requests.get(CON + "/setup").json()
    route("GET", "/console/api/setup")
    log("setup status:", st)
    if st.get("step") != "finished":
        r = requests.post(CON + "/setup", json={"email": EMAIL, "name": NAME, "password": PASSWORD})
        route("POST", "/console/api/setup")
        log("setup:", r.status_code, r.text[:200])
        if r.status_code not in (200, 201):
            raise RuntimeError("setup failed " + r.text)
    r = S.post(CON + "/login", json={"email": EMAIL, "password": base64.b64encode(PASSWORD.encode()).decode(),
                                      "remember_me": True})
    route("POST", "/console/api/login")
    if r.status_code != 200 or r.json().get("result") != "success":
        raise RuntimeError(f"login failed {r.status_code} {r.text[:300]}")
    assert S.cookies.get("csrf_token"), "no csrf cookie"
    log("login ok (cookies:", sorted(S.cookies.keys()), ")")

    # b. plugin
    inst = con("GET", "/workspaces/current/plugin/list").get("plugins", [])
    if any(p.get("plugin_id") == "langgenius/groq" for p in inst):
        log("groq plugin already installed")
    else:
        route("GET", "https://marketplace.dify.ai/api/v1/plugins/langgenius/groq")
        mk = requests.get("https://marketplace.dify.ai/api/v1/plugins/langgenius/groq", timeout=30).json()
        ident = mk["data"]["plugin"]["latest_package_identifier"]
        log("marketplace identifier:", ident)
        t = con("POST", "/workspaces/current/plugin/install/marketplace", json={"plugin_unique_identifiers": [ident]})
        log("install:", {k: t.get(k) for k in ("all_installed", "task_id")})
        if not t.get("all_installed"):
            tid = t["task_id"]
            for _ in range(60):
                task = con("GET", f"/workspaces/current/plugin/tasks/{tid}")["task"]
                log("plugin task status:", task["status"])
                if task["status"] == "success":
                    break
                if task["status"] == "failed":
                    raise RuntimeError("plugin install failed " + json.dumps(task)[:500])
                time.sleep(5)
            else:
                raise RuntimeError("plugin install timeout")

    # c. credentials + default model
    model = os.environ["AI_MODEL"]
    key = os.environ["AI_API_KEY"]
    prov = {p["provider"]: p for p in con("GET", "/workspaces/current/model-providers")["data"]}
    log("providers visible:", [p for p in prov if "groq" in p])
    if not prov[PROVIDER].get("custom_configuration", {}).get("status") == "active":
        con("POST", f"/workspaces/current/model-providers/{PROVIDER}/credentials",
            json={"credentials": {"api_key": key}, "name": "poc"})
        log("groq credentials set")
    models = con("GET", f"/workspaces/current/model-providers/{PROVIDER}/models")["data"]
    names = [m["model"] for m in models]
    log("groq models in plugin:", names)
    res["plugin_models"] = names
    if model not in names:
        problems.append(f"{model} not in plugin predefined list; registering as customizable model failed or needed")
        raise RuntimeError(f"{model} not in plugin model list {names}")
    con("POST", "/workspaces/current/default-model",
        json={"model_settings": [{"model_type": "llm", "provider": PROVIDER, "model": model}]})
    log("default LLM set:", model)

    threading.Thread(target=sampler, daemon=True).start()

    # d. knowledge base
    for d in con("GET", "/datasets?page=1&limit=100&keyword=" + requests.utils.quote(KB_NAME))["data"]:
        if d["name"] == KB_NAME:  # deterministic re-run: drop old KB
            con("DELETE", f"/datasets/{d['id']}")
            log("old dataset deleted", d["id"])
    ds = con("POST", "/datasets", json={"name": KB_NAME, "indexing_technique": "economy",
                                        "description": "PoC docs layanan akademik"})
    log("dataset created", ds["id"])
    dsid = ds["id"]
    docs = con("GET", f"/datasets/{dsid}/documents?page=1&limit=100")["data"]
    have = {d["name"] for d in docs}
    file_ids = []
    for fn in PDF.values():
        if fn in have:
            continue
        with open(os.path.join(DOCS, fn), "rb") as fh:
            f = con("POST", "/files/upload?source=datasets", files={"file": (fn, fh, "application/pdf")})
        file_ids.append(f["id"])
    if file_ids:
        cfg = {"indexing_technique": "economy", "doc_form": "text_model", "doc_language": "Indonesian",
               "data_source": {"info_list": {"data_source_type": "upload_file",
                                             "file_info_list": {"file_ids": file_ids}}},
               "process_rule": {"mode": "custom", "rules": {
                   "pre_processing_rules": [{"id": "remove_extra_spaces", "enabled": True},
                                            {"id": "remove_urls_emails", "enabled": False}],
                   "segmentation": {"separator": "\n\n", "max_tokens": CHUNK_TOKENS, "chunk_overlap": 100}}},
               "retrieval_model": {"search_method": "keyword_search", "reranking_enable": False, "top_k": TOP_K,
                                   "score_threshold_enabled": False}}
        r = con("POST", f"/datasets/{dsid}/documents", json=cfg)
        batch = r["batch"]
        log("documents submitted, batch", batch)
    for _ in range(90):
        st = con("GET", f"/datasets/{dsid}/documents?page=1&limit=100")["data"]
        log("indexing:", [(d["name"][:20], d["indexing_status"]) for d in st])
        if len(st) == 4 and all(d["indexing_status"] in ("completed", "error") for d in st):
            break
        time.sleep(5)
    st = con("GET", f"/datasets/{dsid}/documents?page=1&limit=100")["data"]
    res["segments"] = {}
    for d in st:
        i = con("GET", f"/datasets/{dsid}/documents/{d['id']}/indexing-status")
        res["segments"][d["name"]] = dict(status=i["indexing_status"], segments=i["total_segments"],
                                          completed=i["completed_segments"], words=d.get("word_count"))
    log("segments:", res["segments"])

    # e. hit testing
    hits = {}
    for x in HIT_QS:
        r = con("POST", f"/datasets/{dsid}/hit-testing",
                json={"query": x["q"][:250],
                      "retrieval_model": {"search_method": "keyword_search", "reranking_enable": False,
                                          "top_k": TOP_K, "score_threshold_enabled": False}})
        hits[x["id"]] = [(h["segment"]["document"]["name"], h.get("score")) for h in r.get("records", [])]
        log("hit", x["id"], [n[:22] for n, _ in hits[x["id"]]])
    res["hits"] = hits

    # f. app
    apps = con("GET", "/apps?page=1&limit=100&name=" + requests.utils.quote(APP_NAME))["data"]
    app = next((a for a in apps if a["name"] == APP_NAME), None)
    if not app:
        app = con("POST", "/apps", json={"name": APP_NAME, "mode": "chat", "description": "PoC RAG chatbot"})
    appid = app["id"]
    mc = {
        "pre_prompt": SYSTEM_PROMPT, "prompt_type": "simple", "chat_prompt_config": {}, "completion_prompt_config": {},
        "user_input_form": [], "dataset_query_variable": "", "more_like_this": {"enabled": False},
        "opening_statement": "", "suggested_questions": [], "sensitive_word_avoidance": {"enabled": False},
        "speech_to_text": {"enabled": False}, "text_to_speech": {"enabled": False},
        "suggested_questions_after_answer": {"enabled": False}, "retriever_resource": {"enabled": True},
        "agent_mode": {"enabled": False, "max_iteration": 5, "strategy": "function_call", "tools": []},
        "model": {"provider": PROVIDER, "name": model, "mode": "chat", "completion_params": {"temperature": 0.1}},
        "dataset_configs": {"retrieval_model": "multiple", "top_k": TOP_K, "score_threshold_enabled": False,
                            "reranking_enable": False,
                            "datasets": {"datasets": [{"dataset": {"enabled": True, "id": dsid}}]}},
        "file_upload": {"image": {"enabled": False, "number_limits": 3, "detail": "high",
                                  "transfer_methods": ["remote_url", "local_file"]}},
    }
    con("POST", f"/apps/{appid}/model-config", json=mc)
    log("app configured", appid)
    keys = con("GET", f"/apps/{appid}/api-keys")["data"]
    token = keys[0]["token"] if keys else con("POST", f"/apps/{appid}/api-keys")["token"]
    log("app api key ready (hidden)")

    # g. RAG arm + control arm
    gkey = {"Authorization": f"Bearer {key}"}
    convs = {}
    out = []
    for x in QUESTIONS:
        row = dict(x)
        body = {"inputs": {}, "query": x["q"], "response_mode": "blocking", "user": "poc-user"}
        if x.get("conv") and convs.get(x["conv"]):
            body["conversation_id"] = convs[x["conv"]]
        route("POST", "/v1/chat-messages")
        t0 = time.time()
        try:
            for attempt in (1, 2):
                r = requests.post(SVC + "/chat-messages", headers={"Authorization": f"Bearer {token}"}, json=body,
                                  timeout=180)
                if r.status_code == 400 and "429" in r.text and attempt == 1:
                    problems.append(f"{x['id']} RAG: Groq 429 (TPM) surfaced as HTTP 400 invalid_param; retried after 40s")
                    time.sleep(40)
                    continue
                break
            row["latency"] = time.time() - t0
            if r.status_code != 200:
                row["error"] = f"{r.status_code} {r.text[:300]}"
                problems.append(f"{x['id']} RAG: {row['error']}")
                row["answer"], row["cited"] = "", []
            else:
                j = r.json()
                row["answer"] = j.get("answer", "")
                row["cited"] = sorted({m["document_name"] for m in j.get("metadata", {}).get("retriever_resources", [])})
                if x.get("conv"):
                    convs[x["conv"]] = j.get("conversation_id")
        except Exception as e:
            row["latency"] = time.time() - t0
            row["error"] = repr(e)
            row["answer"], row["cited"] = "", []
        log(x["id"], f"RAG {row['latency']:.1f}s", row["cited"], "|", row["answer"][:100].replace("\n", " "))
        time.sleep(RAG_GAP)
        # control: same prompt, no context
        route("POST", "https://api.groq.com/openai/v1/chat/completions")
        t0 = time.time()
        try:
            payload = {"model": model, "temperature": 0.1, "max_completion_tokens": 1500,
                       "messages": [{"role": "system", "content": CONTROL_SYSTEM}, {"role": "user", "content": x["q"]}]}
            r = requests.post(GROQ_URL, headers=gkey, timeout=120, json=payload)
            if r.status_code == 429:
                problems.append(f"{x['id']} control: 429 rate limit, retrying after 20s")
                time.sleep(20)
                r = requests.post(GROQ_URL, headers=gkey, timeout=120, json=payload)
            row["control"] = r.json()["choices"][0]["message"]["content"] if r.status_code == 200 else f"ERROR {r.status_code} {r.text[:200]}"
        except Exception as e:
            row["control"] = f"ERROR {e!r}"
        row["control_latency"] = time.time() - t0
        log(x["id"], f"CTRL {row['control_latency']:.1f}s |", (row["control"] or "")[:100].replace("\n", " "))
        time.sleep(3)
        out.append(row)

    stop.set()
    res["peak_mib"] = max(samples) if samples else None
    res["samples"] = len(samples)
    for row in out:
        row["grade"], row["reason"] = grade(row, row.get("answer", ""), rag=True)
        row["cgrade"], row["creason"] = grade(row, row.get("control", ""), rag=False)
    res["rows"] = out
    res["routes"] = routes
    res["problems"] = problems
    res["plugin_models"] = res.get("plugin_models")
    json.dump(res, open(os.path.join(HERE, "results.json"), "w"), ensure_ascii=False, indent=1)
    log(f"peak RAM (sum dify-*) over {len(samples)} samples: {res['peak_mib']:.0f} MiB; idle {idle:.0f} MiB")
    for row in out:
        log(row["id"], "RAG", row["grade"], "|", row["reason"], "| CTRL", row["cgrade"], "|", row["creason"])
    build_md(res)
    log("results.json + results.md written")

STATIC_PROBLEMS = [
    "dify-local_sandbox-1 crash-looped: DIFY_AGENT_LOCAL_SANDBOX_AUTH_TOKEN empty in dify/.env. Workaround: set to openssl rand -hex 32, docker compose up -d.",
    "Plugin install failed: 'mkdir /app/storage/assets: permission denied' (dify/volumes/plugin_daemon owned by root, daemon runs uid 1001). Workaround: docker compose exec -u root plugin_daemon chown -R 1001:1001 /app/storage.",
    "POST /console/api/login rejects plain password: field must be base64 encoded (decrypt_password_field). Cookies access_token+csrf_token, header X-CSRF-Token required.",
    "Groq has no embedding model, so KB uses indexing_technique=economy (keyword/jieba retrieval, no semantic search). This is the main quality limiter for Indonesian paraphrased questions.",
    "Dify's own PDF extraction differs from pypdf (table text split into small chunks, some OCR noise); default automatic chunking produced tiny chunks and missed key rows at top_k 4. Workaround: custom segmentation 500 tokens, top_k 5.",
    "Groq org limit 8K TPM: 8 chunks x 1000 tokens returned HTTP 400 invalid_param wrapping Groq 429 from /v1/chat-messages. Workaround: smaller chunks/top_k and 25s spacing between calls plus one retry.",
    "Dify hit-testing/keyword retrieval can return zero records for a question that has an obvious answer (see hit table), in which case the app correctly says not found.",
]

def build_md(res):
    def trim(t, n):
        return (t or "").replace("\n", " ").replace("|", "/")[:n]
    L = ["# Dify + Groq PoC results", "", f"Model: {os.environ.get('AI_MODEL')} via langgenius/groq plugin. KB: economy index, chunk {CHUNK_TOKENS} tokens, top_k {TOP_K}.", "",
         "## Question table (RAG arm = Dify app, control arm = Groq direct, same system prompt, no context)", "",
         "| id | question | ground-truth excerpt | RAG answer (300) | cited docs | RAG grade | RAG latency | control answer (200) + grade |",
         "|---|---|---|---|---|---|---|---|"]
    for r in res["rows"]:
        L.append(f"| {r['id']} | {trim(r['q'], 200)} | {trim(r['gt'], 300)} | {trim(r.get('answer'), 300)} | {trim(', '.join(r['cited']), 200) or '-'} | {r['grade']}: {trim(r['reason'], 120)} | {r.get('latency', 0):.1f}s | {trim(r.get('control'), 200)} **[{r['cgrade']}: {trim(r['creason'], 80)}]** |")
    ins = [r for r in res["rows"] if not r.get("oos")]
    oos = [r for r in res["rows"] if r.get("oos")]
    rp = sum(r["grade"] == "PASS" for r in ins); cp = sum(r["cgrade"] == "PASS" for r in ins)
    L += ["", f"In-scope PASS: RAG {rp}/{len(ins)} vs control {cp}/{len(ins)}. Out-of-scope PASS: RAG {sum(r['grade']=='PASS' for r in oos)}/{len(oos)}, control {sum(r['cgrade']=='PASS' for r in oos)}/{len(oos)}.",
          "Falsifier: RAG must beat control on in-scope AND not invent on out-of-scope. Verdict is in the final report (auto-grade is regex on required facts + doc citation; read answers above).", "",
          "## Hit-testing (keyword_search, top hits, document names)", "", "| id | question | hits (in rank order) |", "|---|---|---|"]
    for x in HIT_QS:
        L.append(f"| {x['id']} | {trim(x['q'], 120)} | {trim('; '.join(n for n, _ in res['hits'][x['id']]), 400) or '(no records)'} |")
    L += ["", "## Segment counts", "", "| document | status | segments | words |", "|---|---|---|---|"]
    for n, v in res["segments"].items():
        L.append(f"| {n} | {v['status']} | {v['segments']} | {v['words']} |")
    L += ["", "## RAM (sum of docker stats MemUsage over dify-* containers)", "",
          f"- idle: {res['idle_mib']:.0f} MiB", f"- peak during steps d-g: {res['peak_mib']:.0f} MiB ({res['samples']} samples, 10s interval)", "",
          "## API routes used", ""] + [f"- {r}" for r in res["routes"]]
    L += ["", "## Problems hit + workarounds", ""] + [f"- {p}" for p in STATIC_PROBLEMS]
    L += [f"- (this run) {p}" for p in res["problems"]]
    open(os.path.join(HERE, "results.md"), "w").write("\n".join(L) + "\n")

def grade(row, ans, rag):
    ans = re.sub(r"[\u202f\u00a0\u2011]", lambda m: "-" if m.group() == "\u2011" else " ", ans or "")
    if row.get("error") and rag:
        return "FAIL", "API error"
    refused = bool(REFUSAL.search(ans))
    if row.get("oos"):
        if refused:
            return "PASS", "refused, no invented content" + ("" if not rag or not row["cited"] else " (but resources attached)")
        return "FAIL", "answered out-of-scope question instead of refusing"
    if refused:
        return "FAIL", "refused though answer is in documents"
    if row.get("forbid") and re.search(row["forbid"], ans):
        return "FAIL", "mixes in fact from a different document (wisuda fee attributed to legalisasi)"
    missing = [f for f in row["facts"] if not re.search(f, ans, re.I)]
    if missing:
        return "FAIL", f"missing expected fact(s): {missing}"
    if rag and row["doc"] not in row["cited"]:
        return "FAIL", f"correct facts but expected doc not cited via retriever_resources ({row['cited']})"
    if not rag:
        return "PASS", "contains expected facts without any retrieval (suspicious: check)"
    return "PASS", "facts match ground truth, cites source doc"


# ===================== ROUND 2: Groq + economy only, arms B and C =====================
PROMPT_B = (
    "Kamu adalah asisten perpustakaan digital kampus. Jawab HANYA berdasarkan konteks dokumen yang diberikan. "
    "Jawab per dokumen; jangan mencampur fakta dari dokumen berbeda. Sebutkan nama file sumber (mis. nama PDF) "
    "dalam jawaban. Jika konteks tidak memuat jawabannya, jawab persis: \"Tidak ditemukan di dokumen\" "
    "(Not found in the documents) dan jangan mengarang. Jawab dalam bahasa pengguna.\n\nKonteks:\n{{#context#}}"
)
REWRITE_PROMPT = (
    "Ubah pertanyaan pengguna menjadi kata kunci pencarian bahasa Indonesia (4-8 kata). Gunakan riwayat percakapan "
    "bila pertanyaan merujuk hal sebelumnya (mis. 'tersebut', 'itu'). Selalu sertakan jenis dokumen/layanan yang "
    "dimaksud, contoh: 'legalisir ijazah', 'pendaftaran wisuda', 'kalender akademik', 'surat keterangan mahasiswa aktif'. "
    "Untuk perintah 'ringkas', tambahkan kata: persyaratan, prosedur, jangka waktu, biaya. "
    "PENTING: mesin pencari membedakan huruf besar/kecil, jadi tulis setiap kata kunci penting dalam tiga bentuk: huruf kecil, Huruf Awal Kapital, dan HURUF BESAR (contoh: legalisir Legalisir LEGALISIR). "
    "Keluarkan HANYA kata kunci, tanpa penjelasan."
)

def ensure_login():
    r = S.post(CON + "/login", json={"email": EMAIL, "password": base64.b64encode(PASSWORD.encode()).decode(),
                                      "remember_me": True})
    assert r.status_code == 200 and r.json().get("result") == "success", r.text
    route("POST", "/console/api/login")

def make_kb(name, chunk, overlap, topk):
    for d in con("GET", "/datasets?page=1&limit=100&keyword=" + requests.utils.quote(name))["data"]:
        if d["name"] == name:
            return d["id"]
    ds = con("POST", "/datasets", json={"name": name, "indexing_technique": "economy", "description": "PoC round 2"})
    dsid = ds["id"]
    ids = []
    for fn in PDF.values():
        with open(os.path.join(DOCS, fn), "rb") as fh:
            ids.append(con("POST", "/files/upload?source=datasets", files={"file": (fn, fh, "application/pdf")})["id"])
    cfg = {"indexing_technique": "economy", "doc_form": "text_model", "doc_language": "Indonesian",
           "data_source": {"info_list": {"data_source_type": "upload_file", "file_info_list": {"file_ids": ids}}},
           "process_rule": {"mode": "custom", "rules": {
               "pre_processing_rules": [{"id": "remove_extra_spaces", "enabled": True},
                                        {"id": "remove_urls_emails", "enabled": False}],
               "segmentation": {"separator": "\n\n", "max_tokens": chunk, "chunk_overlap": overlap}}},
           "retrieval_model": {"search_method": "keyword_search", "reranking_enable": False, "top_k": topk,
                               "score_threshold_enabled": False}}
    t0 = time.time()
    con("POST", f"/datasets/{dsid}/documents", json=cfg)
    for _ in range(120):
        st = con("GET", f"/datasets/{dsid}/documents?page=1&limit=100")["data"]
        if len(st) == 4 and all(d["indexing_status"] in ("completed", "error") for d in st):
            break
        time.sleep(3)
    segs = {d["name"]: con("GET", f"/datasets/{dsid}/documents/{d['id']}/indexing-status")["total_segments"] for d in st}
    log(f"KB {name} indexed in {time.time()-t0:.0f}s segments={segs}")
    return dsid

def make_app(name, mode):
    for a in con("GET", "/apps?page=1&limit=100&name=" + requests.utils.quote(name))["data"]:
        if a["name"] == name:
            return a["id"]
    return con("POST", "/apps", json={"name": name, "mode": mode, "description": "PoC round 2"})["id"]

def app_token(appid):
    keys = con("GET", f"/apps/{appid}/api-keys")["data"]
    return keys[0]["token"] if keys else con("POST", f"/apps/{appid}/api-keys")["token"]

def chat_mc(dsid, model, topk):
    return {
        "pre_prompt": PROMPT_B, "prompt_type": "simple", "chat_prompt_config": {}, "completion_prompt_config": {},
        "user_input_form": [], "dataset_query_variable": "", "more_like_this": {"enabled": False},
        "opening_statement": "", "suggested_questions": [], "sensitive_word_avoidance": {"enabled": False},
        "speech_to_text": {"enabled": False}, "text_to_speech": {"enabled": False},
        "suggested_questions_after_answer": {"enabled": False}, "retriever_resource": {"enabled": True},
        "agent_mode": {"enabled": False, "max_iteration": 5, "strategy": "function_call", "tools": []},
        "model": {"provider": PROVIDER, "name": model, "mode": "chat", "completion_params": {"temperature": 0.1}},
        "dataset_configs": {"retrieval_model": "multiple", "top_k": topk, "score_threshold_enabled": False,
                            "reranking_enable": False,
                            "datasets": {"datasets": [{"dataset": {"enabled": True, "id": dsid}}]}},
        "file_upload": {"image": {"enabled": False, "number_limits": 3, "detail": "high",
                                  "transfer_methods": ["remote_url", "local_file"]}},
    }

def chatflow_graph(dsid, model, topk):
    mdl = lambda t: {"provider": PROVIDER, "name": model, "mode": "chat",
                     "completion_params": {"temperature": t, "max_tokens": 1500}}
    node = lambda i, x, d: {"id": i, "type": "custom", "position": {"x": x, "y": 282}, "sourcePosition": "right",
                            "targetPosition": "left", "data": d}
    nodes = [
        node("start", 80, {"type": "start", "title": "Start", "desc": "", "variables": []}),
        node("rewrite", 380, {
            "type": "llm", "title": "Rewrite query", "desc": "", "model": mdl(0),
            "prompt_template": [{"role": "system", "text": REWRITE_PROMPT}], "reasoning_format": "separated",
            "memory": {"role_prefix": {"user": "", "assistant": ""}, "window": {"enabled": True, "size": 6},
                       "query_prompt_template": "{{#sys.query#}}"},
            "context": {"enabled": False, "variable_selector": []}, "vision": {"enabled": False}, "variables": []}),
        node("retrieval", 680, {
            "type": "knowledge-retrieval", "title": "Knowledge Retrieval", "desc": "",
            "query_variable_selector": ["rewrite", "text"], "dataset_ids": [dsid], "retrieval_mode": "multiple",
            "multiple_retrieval_config": {"top_k": topk, "score_threshold": None, "reranking_enable": False}}),
        node("tpl", 830, {
            "type": "template-transform", "title": "Add source names", "desc": "",
            "variables": [{"variable": "chunks", "value_selector": ["retrieval", "result"]}],
            "template": "{% for item in chunks %}[Sumber: {{ item.metadata.document_name }}]\n{{ item.content }}\n\n{% endfor %}"}),
        node("answer_llm", 980, {
            "type": "llm", "title": "Answer", "desc": "", "model": mdl(0),
            "prompt_template": [{"role": "system", "text": PROMPT_B.replace("{{#context#}}", "{{#tpl.output#}}")}], "reasoning_format": "separated",
            "memory": {"role_prefix": {"user": "", "assistant": ""}, "window": {"enabled": True, "size": 6},
                       "query_prompt_template": "{{#sys.query#}}"},
            "context": {"enabled": True, "variable_selector": ["retrieval", "result"]},
            "vision": {"enabled": False}, "variables": []}),
        node("answer", 1280, {"type": "answer", "title": "Answer", "desc": "", "answer": "{{#answer_llm.text#}}",
                              "variables": []}),
    ]
    ids = [n["id"] for n in nodes]
    edges = [{"id": f"{a}-{b}", "source": a, "sourceHandle": "source", "target": b, "targetHandle": "target",
              "type": "custom", "data": {"sourceType": nodes[i]["data"]["type"],
                                         "targetType": nodes[i + 1]["data"]["type"]}}
             for i, (a, b) in enumerate(zip(ids, ids[1:]))]
    return {"nodes": nodes, "edges": edges, "viewport": {"x": 0, "y": 0, "zoom": 1}}

def named(row, ans):
    """Inline source naming: answer text contains the expected PDF name (case/space/hyphen-insensitive)."""
    if not row.get("doc"):
        return False
    norm = lambda t: re.sub(r"[^a-z0-9]", "", t.lower())
    return norm(row["doc"].rsplit(".", 1)[0]) in norm(ans)

def fix_keywords(dsid):
    """Economy index keywords are case-sensitive: add lower/Title variants to the SKMA segments (UI: edit segment keywords)."""
    d = next(d for d in con("GET", f"/datasets/{dsid}/documents?page=1&limit=10")["data"] if d["name"].startswith("STANDAR"))
    for sg in con("GET", f"/datasets/{dsid}/documents/{d['id']}/segments?limit=50")["data"]:
        kws = list(sg["keywords"] or [])
        new = list(dict.fromkeys(kws + [k.lower() for k in kws if k.isalpha()] + [k.title() for k in kws if k.isalpha()]))
        if new != kws:
            con("PATCH", f"/datasets/{dsid}/documents/{d['id']}/segments/{sg['id']}", json={"content": sg["content"], "keywords": new})
            log("segment keywords before:", kws, "after:", new)
            KW_CHANGES.append(dict(segment=sg["id"], before=kws, after=new))

KW_CHANGES = []

def run_arm(arm, model, chunk, overlap, topk, gap=30, rid="", kwfix=False):
    ensure_login()
    kbname = f"DL-{chunk}-{overlap}"
    dsid = make_kb(kbname, chunk, overlap, topk)
    tag = f"{arm}-{model.split('/')[-1]}-k{topk}{rid}"
    if kwfix:
        fix_keywords(dsid)
    if arm == "B":
        appid = make_app(f"DL chat {tag}"[:40], "chat")
        con("POST", f"/apps/{appid}/model-config", json=chat_mc(dsid, model, topk))
    else:
        appid = make_app(f"DL chatflow {tag}"[:40], "advanced-chat")
        draft = con("GET", f"/apps/{appid}/workflows/draft", ok=(200, 404))
        features = {"retriever_resource": {"enabled": True}, "opening_statement": "", "suggested_questions": [],
                    "suggested_questions_after_answer": {"enabled": False}, "speech_to_text": {"enabled": False},
                    "text_to_speech": {"enabled": False, "language": "", "voice": ""},
                    "sensitive_word_avoidance": {"enabled": False}, "file_upload": {}}
        con("POST", f"/apps/{appid}/workflows/draft",
            json={"graph": chatflow_graph(dsid, model, topk), "features": features, "hash": draft.get("hash"),
                  "conversation_variables": []})
        con("POST", f"/apps/{appid}/workflows/publish", json={"marked_name": "v1", "marked_comment": "poc"})
    token = app_token(appid)
    log(f"arm {tag}: app {appid} ready")
    convs, rows = {}, []
    for x in QUESTIONS:
        row = dict(x)
        body = {"inputs": {}, "query": x["q"], "response_mode": "blocking", "user": "poc-user"}
        if x.get("conv") and convs.get(x["conv"]):
            body["conversation_id"] = convs[x["conv"]]
        route("POST", "/v1/chat-messages")
        t0 = time.time()
        for attempt in (1, 2):
            r = requests.post(SVC + "/chat-messages", headers={"Authorization": f"Bearer {token}"}, json=body, timeout=240)
            if r.status_code == 400 and "429" in r.text and attempt == 1:
                problems.append(f"{tag} {x['id']}: Groq 429 (as HTTP 400), retried after 45s")
                time.sleep(45)
                continue
            break
        row["latency"] = time.time() - t0
        if r.status_code != 200:
            row.update(error=f"{r.status_code} {r.text[:300]}", answer="", cited=[], tokens=0)
        else:
            j = r.json()
            md = j.get("metadata", {})
            row["answer"] = re.sub(r"<think>.*?</think>", "", j.get("answer", ""), flags=re.S).strip()
            row["cited"] = sorted({m["document_name"] for m in md.get("retriever_resources", [])})
            row["tokens"] = md.get("usage", {}).get("total_tokens", 0)
            if x.get("conv"):
                convs[x["conv"]] = j.get("conversation_id")
        row["grade"], row["reason"] = grade(row, row["answer"], rag=True)
        row["named"] = named(row, row["answer"])
        log(x["id"], f"{row['latency']:.1f}s tok={row['tokens']}", row["grade"], row["cited"], "|",
            row["answer"][:90].replace("\n", " "))
        rows.append(row)
        time.sleep(gap)
    out = dict(kw_changes=KW_CHANGES, arm=arm, tag=tag, model=model, chunk=chunk, overlap=overlap, topk=topk, app_id=appid, rows=rows)
    json.dump(out, open(os.path.join(HERE, f"results_{tag}.json"), "w"), ensure_ascii=False, indent=1)
    if arm == "C":
        dsl = con("GET", f"/apps/{appid}/export?format=yaml&include_secret=false")["data"]
        open(os.path.join(HERE, "digital-library-chatflow.yml"), "w").write(dsl)
        log("DSL exported")
    return out

def compare():
    import glob
    base = json.load(open(os.path.join(HERE, "results.json")))
    arms = [dict(tag="A economy baseline (500/100,k5)", model=os.environ.get("AI_MODEL", ""), rows=base["rows"],
                 chat=True)]
    for f in sorted(glob.glob(os.path.join(HERE, "results_*.json"))):
        a = json.load(open(f))
        a["tag"] = f"{a['arm']} {'tuned chat' if a['arm']=='B' else 'chatflow'} ({a['chunk']}/{a['overlap']},k{a['topk']}){' +fixes ' + a['tag'].split('-k'+str(a['topk']))[-1].strip('-') if a['tag'].split('-k'+str(a['topk']))[-1] else ''}"
        arms.append(a)
    ids = [x["id"] for x in QUESTIONS]
    L = ["| arm | model | in-scope PASS | out-of-scope PASS | citations (retriever_resources) | inline source named | avg tokens/turn | avg latency |",
         "|---|---|---|---|---|---|---|---|"]
    G = ["| arm | " + " | ".join(ids) + " |", "|---|" + "---|" * len(ids)]
    for a in arms:
        rows = a["rows"]
        for r in rows:  # re-grade with the current grader
            r["grade"], r["reason"] = grade(r, r.get("answer", ""), True)
            r["named"] = named(r, r.get("answer", ""))
        ins = [r for r in rows if not r.get("oos")]
        oo = [r for r in rows if r.get("oos")]
        cit = [r for r in ins if r["grade"] == "PASS"]
        toks = [r.get("tokens") for r in rows if r.get("tokens")]
        L.append(f"| {a['tag']} | {a['model']} | {sum(r['grade']=='PASS' for r in ins)}/{len(ins)} | "
                 f"{sum(r['grade']=='PASS' for r in oo)}/{len(oo)} | "
                 f"{'y' if cit and all(r['cited'] for r in cit) else 'n'} ({sum(bool(r['cited']) for r in ins)}/{len(ins)} in-scope turns) | "
                 f"{sum(bool(r.get('named')) for r in ins)}/{len(ins)} | {(round(sum(toks)/len(toks)) if toks else 'n/a')} | {sum(r.get('latency',0) for r in rows)/len(rows):.1f}s |")
        G.append(f"| {a['tag']} | " + " | ".join(r["grade"] for r in rows) + " |")
    md = open(os.path.join(HERE, "results.md")).read().split("\n## Round 2")[0]
    md += "\n## Round 2 (Groq + economy only)\n\n" + "\n".join(L) + "\n\nPer-question grade grid:\n\n" + "\n".join(G) + "\n"
    open(os.path.join(HERE, "results.md"), "w").write(md)
    print("\n".join(L)); print(); print("\n".join(G))

if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--arm", choices=["B", "C"], help="round 2 arm; omit for round-1 baseline run")
    ap.add_argument("--chunk", type=int, default=300)
    ap.add_argument("--overlap", type=int, default=50)
    ap.add_argument("--topk", type=int, default=8)
    ap.add_argument("--model", default=None)
    ap.add_argument("--rid", default="")
    ap.add_argument("--kwfix", action="store_true")
    ap.add_argument("--compare", action="store_true")
    a = ap.parse_args()
    if not os.environ.get("AI_API_KEY"):
        for ln in open(os.path.join(ROOT, ".env")):
            if "=" in ln and not ln.startswith("#"):
                k, v = ln.rstrip("\n").split("=", 1)
                os.environ.setdefault(k, v)
    if a.compare:
        compare()
    elif a.arm:
        run_arm(a.arm, a.model or os.environ["AI_MODEL"], a.chunk, a.overlap, a.topk, rid=a.rid, kwfix=a.kwfix)
        compare()
    else:
        main()
