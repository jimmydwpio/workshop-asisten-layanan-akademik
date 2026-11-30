#!/usr/bin/env python3
"""Embedding trial phase 2: build two new KBs from sample-docs/ and run free hit-testing.

KB A "Trial Keyword (800-100)": economy index, keyword_search, top_k 5 (control, no manual keywords).
KB B "Trial Semantic (800-100)": high_quality index, gemini-embedding-2 (langgenius/gemini/google),
    semantic_search, top_k 5, no rerank, no score threshold.
Both: process_rule custom, separator \\n\\n, max_tokens 800, chunk_overlap 100, default pre-processing.

No LLM calls (hit-testing only). Existing KBs and apps are never touched. Reads no .env.
Writes retrieval.json and retrieval.md into this script's directory.
Login and HTTP helpers are reused from poc/e2e.py (ensure_login, con).
"""
import json, os, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
POC = os.path.dirname(os.path.dirname(HERE))
ROOT = os.path.dirname(POC)
DOCS = os.path.join(ROOT, "sample-docs")
sys.path.insert(0, POC)
from e2e import con, ensure_login, S, CON  # noqa: E402

PROVIDER = "langgenius/gemini/google"
EMB_MODEL = "gemini-embedding-2"
TOP_K = 5
FILES = [
    "Daftar-Legalisir-Ijazah.pdf",
    "SPP-Pendaftaran-Wisuda.pdf",
    "REVISI-KALENDER-AKADEMIK-2026-2027.pdf",
    "STANDAR-PELAYANAN-PEMBUATAN-SURAT-KETERANGAN-MAHASISWA-AKTIF.pdf",
]
KB_KEYWORD = "Trial Keyword (800-100)"
KB_SEMANTIC = "Trial Semantic (800-100)"

QUERIES = [
    ("Q1", "Berapa biaya dan jangka waktu penyelesaian legalisasi ijazah?"),
    ("Q2", "Berapa biaya pendaftaran wisuda untuk mahasiswa non reguler?"),
    ("Q2b", "Kalau begitu, berapa lama jangka waktu penyelesaian pendaftaran wisuda tersebut?"),
    ("Q3", "Kapan Ujian Akhir Semester (UAS) Semester Gasal 2026/2027 dilaksanakan?"),
    ("Q4", "Ringkas dokumen Standar Pelayanan Pembuatan Surat Keterangan Mahasiswa Aktif."),
    ("Q4lc", "surat keterangan mahasiswa aktif"),
]


def log(*a):
    print(time.strftime("%H:%M:%S"), *a, flush=True)


def all_datasets():
    out, page = [], 1
    while True:
        r = con("GET", f"/datasets?page={page}&limit=100")
        out += r["data"]
        if not r.get("has_more"):
            return out
        page += 1


def target_ok(qid, doc_name, content):
    """Grading rules from the trial spec (case-insensitive substring on doc name and content)."""
    dn, c = (doc_name or "").lower(), (content or "").lower()
    if qid == "Q1":
        return "daftar-legalisir-ijazah" in dn and ("biaya" in c or "tidak dipungut" in c)
    if qid == "Q2":
        return "spp-pendaftaran-wisuda" in dn and "650" in c
    if qid == "Q2b":
        return "spp-pendaftaran-wisuda" in dn and "bulan" in c
    if qid == "Q3":
        return "revisi-kalender-akademik-2026-2027" in dn and "desember 2026" in c and ("uas" in c or "ujian akhir" in c)
    if qid in ("Q4", "Q4lc"):
        return "standar-pelayanan-pembuatan-surat-keterangan-mahasiswa-aktif" in dn
    raise KeyError(qid)


def get_or_create_kb(name):
    """Reuse the KB if this trial already created it (exact name, 0 or 4 docs); never touch other KBs."""
    for d in all_datasets():
        if d["name"] == name:
            log("reusing trial KB", repr(name), d["id"], "docs", d.get("document_count"))
            return d["id"], d.get("document_count") or 0
    # Dify 1.19 POST /datasets ignores embedding fields (DatasetCreatePayload has none) and falls back to the
    # workspace default embedding model, which is unset. Create economy, then PATCH to high_quality.
    ds = con("POST", "/datasets", json={"name": name, "indexing_technique": "economy",
                                        "description": "Embedding trial 2026-11-30 (800/100, separator \\n\\n)"})
    log("KB created", repr(name), ds["id"])
    return ds["id"], 0


def switch_to_semantic(dsid):
    body = {"indexing_technique": "high_quality", "embedding_model": EMB_MODEL,
            "embedding_model_provider": PROVIDER,
            "retrieval_model": {"search_method": "semantic_search", "reranking_enable": False,
                                "top_k": TOP_K, "score_threshold_enabled": False}}
    ds = con("PATCH", f"/datasets/{dsid}", json=body)
    log("KB switched", dsid, ds.get("indexing_technique"), ds.get("embedding_model"), ds.get("embedding_model_provider"))


def index_docs(dsid, technique, retrieval_model):
    ids = []
    for fn in FILES:
        with open(os.path.join(DOCS, fn), "rb") as fh:
            ids.append(con("POST", "/files/upload?source=datasets", files={"file": (fn, fh, "application/pdf")})["id"])
    cfg = {"indexing_technique": technique, "doc_form": "text_model", "doc_language": "Indonesian",
           "data_source": {"info_list": {"data_source_type": "upload_file", "file_info_list": {"file_ids": ids}}},
           "process_rule": {"mode": "custom", "rules": {
               "pre_processing_rules": [{"id": "remove_extra_spaces", "enabled": True},
                                        {"id": "remove_urls_emails", "enabled": False}],
               "segmentation": {"separator": "\n\n", "max_tokens": 800, "chunk_overlap": 100}}},
           "retrieval_model": retrieval_model}
    r = con("POST", f"/datasets/{dsid}/documents", json=cfg)
    log("documents submitted", dsid, "batch", r.get("batch"))


def poll(dsid, deadline_s=1500):
    t0 = time.time()
    while True:
        docs = con("GET", f"/datasets/{dsid}/documents?page=1&limit=100")["data"]
        states = [(d["name"], d["indexing_status"]) for d in docs]
        log("indexing", dsid[:8], [(n[:24], s) for n, s in states])
        if len(docs) == len(FILES) and all(d["indexing_status"] in ("completed", "error") for d in docs):
            break
        if time.time() - t0 > deadline_s:
            log("poll timeout; recording current state")
            break
        time.sleep(10)
    result = []
    for d in con("GET", f"/datasets/{dsid}/documents?page=1&limit=100")["data"]:
        st = con("GET", f"/datasets/{dsid}/documents/{d['id']}/indexing-status")
        err = {k: v for k, v in d.items() if "error" in k.lower() and v}
        err.update({k: v for k, v in st.items() if "error" in k.lower() and v})
        result.append(dict(
            document=d["name"], doc_id=d["id"], status=st.get("indexing_status", d.get("indexing_status")),
            chunks=st.get("total_segments"), completed_segments=st.get("completed_segments"),
            error=st.get("error") or d.get("error"), error_fields=err,
        ))
    return result


def hit(dsid, query, method):
    body = {"query": query[:250], "retrieval_model": {"search_method": method, "reranking_enable": False,
                                                       "top_k": TOP_K, "score_threshold_enabled": False}}
    r = con("POST", f"/datasets/{dsid}/hit-testing", json=body)
    out = []
    for i, rec in enumerate(r.get("records", []), 1):
        seg = rec["segment"]
        out.append(dict(rank=i, document=seg["document"]["name"], score=rec.get("score"),
                        content160=(seg.get("content") or "")[:160].replace("\n", " "),
                        content_full=seg.get("content") or ""))
    return out


def grade(qid, hits):
    for h in hits:
        if target_ok(qid, h["document"], h["content_full"]):
            return dict(found=True, rank=h["rank"])
    return dict(found=False, rank=None)


def main():
    ensure_login()
    emb = con("GET", f"/workspaces/current/model-providers/{PROVIDER}/models")["data"]
    names = [m["model"] for m in emb]
    log("gemini models visible:", [n for n in names if "embed" in n.lower()])
    if EMB_MODEL not in names:
        raise SystemExit(f"{EMB_MODEL} not in {PROVIDER} model list")

    kbs = {}
    kid, n = get_or_create_kb(KB_KEYWORD)
    if n == 0:
        index_docs(kid, "economy", {"search_method": "keyword_search", "reranking_enable": False,
                                    "top_k": TOP_K, "score_threshold_enabled": False})
    kbs["keyword"] = dict(name=KB_KEYWORD, id=kid, technique="economy", method="keyword_search")

    sid, n = get_or_create_kb(KB_SEMANTIC)
    if n == 0:
        switch_to_semantic(sid)
        index_docs(sid, "high_quality", {"search_method": "semantic_search", "reranking_enable": False,
                                         "top_k": TOP_K, "score_threshold_enabled": False})
    kbs["semantic"] = dict(name=KB_SEMANTIC, id=sid, technique="high_quality", method="semantic_search",
                           embedding_model=EMB_MODEL, embedding_model_provider=PROVIDER)

    indexing = {}
    for key in ("keyword", "semantic"):
        indexing[key] = poll(kbs[key]["id"])
        log(key, json.dumps(indexing[key], ensure_ascii=False)[:600])

    hits, grades = {}, {}
    for key, method in (("keyword", "keyword_search"), ("semantic", "semantic_search")):
        hits[key] = {}
        grades[key] = {}
        for qid, q in QUERIES:
            hs = hit(kbs[key]["id"], q, method)
            hits[key][qid] = hs
            grades[key][qid] = grade(qid if qid != "Q4lc" else "Q4lc", hs)
            log(key, qid, grades[key][qid], [h["document"][:28] for h in hs])

    raw = dict(top_k=TOP_K, kbs=kbs, indexing=indexing, queries=[dict(id=q, text=t) for q, t in QUERIES],
               hits=hits, grades=grades)
    json.dump(raw, open(os.path.join(HERE, "retrieval.json"), "w"), ensure_ascii=False, indent=1)

    L = ["# Embedding trial phase 2: retrieval (hit-testing, no LLM)", "",
         f"top_k {TOP_K}, chunking custom separator \\n\\n, 800 tokens, overlap 100, default pre-processing.", "",
         f"- Keyword KB: `{KB_KEYWORD}` id `{kbs['keyword']['id']}` (economy, keyword_search)",
         f"- Semantic KB: `{KB_SEMANTIC}` id `{kbs['semantic']['id']}` (high_quality, {PROVIDER} / {EMB_MODEL}, semantic_search)", "",
         "## Summary", "", "| query | keyword: found? rank | semantic: found? rank |", "|---|---|---|"]

    def cell(g):
        return f"{'yes' if g['found'] else 'no'}, rank {g['rank']}" if g["found"] else "no"
    for qid, _ in QUERIES:
        L.append(f"| {qid} | {cell(grades['keyword'][qid])} | {cell(grades['semantic'][qid])} |")
    L += ["", "## Indexing results", ""]
    for key in ("keyword", "semantic"):
        L += [f"### {kbs[key]['name']}", "", "| document | status | chunks | error |", "|---|---|---|---|"]
        for d in indexing[key]:
            err = d["error"] or ("; ".join(f"{k}={v}" for k, v in d["error_fields"].items()) if d["error_fields"] else "-")
            L.append(f"| {d['document']} | {d['status']} | {d['chunks']} | {str(err)[:300]} |")
        L.append("")
    L += ["## Hits (rank, document, score, first 160 chars)", ""]
    for qid, q in QUERIES:
        L.append(f"**{qid}**: {q}")
        for key in ("keyword", "semantic"):
            L.append(f"- {key}:")
            for h in hits[key][qid]:
                L.append(f"  - {h['rank']}. {h['document']} | score {h['score']} | {h['content160']}")
        L.append("")
    open(os.path.join(HERE, "retrieval.md"), "w").write("\n".join(L) + "\n")
    log("wrote retrieval.json and retrieval.md")


if __name__ == "__main__":
    main()
