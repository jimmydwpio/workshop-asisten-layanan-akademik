# Dify + Groq PoC results

Model: openai/gpt-oss-120b via langgenius/groq plugin. KB: economy index, chunk 500 tokens, top_k 5.

## Question table (RAG arm = Dify app, control arm = Groq direct, same system prompt, no context)

| id | question | ground-truth excerpt | RAG answer (300) | cited docs | RAG grade | RAG latency | control answer (200) + grade |
|---|---|---|---|---|---|---|---|
| Q1 | Berapa biaya dan jangka waktu penyelesaian legalisasi ijazah? | 3 Jangka Waktu Penyelesaian Maks 3 hari / 4 Biaya/Tarif Tidak dipungut biaya | Biaya legalisasi ijazah: - **Mahasiswa reguler (Program D3/D4 dan S2)**: tidak dipungut biaya.   - **Mahasiswa non‑reguler**: dikenakan biaya **Rp 650.000**.  Jangka waktu penyelesaian legalisasi ijazah tidak tercantum dalam dokumen yang diberikan.    **Sumber:** Standar Pelayanan Publik di Lingkung | Daftar-Legalisir-Ijazah.pdf, REVISI-KALENDER-AKADEMIK-2026-2027.pdf, SPP-Pendaftaran-Wisuda.pdf | FAIL: missing expected fact(s): ['3 hari'] | 2.3s | Tidak ditemukan di dokumen **[FAIL: refused though answer is in documents]** |
| Q2 | Berapa biaya pendaftaran wisuda untuk mahasiswa non reguler? | - Rp. 650.000,- bagi mahasiswa non reguler | Biaya pendaftaran wisuda untuk mahasiswa non reguler adalah **Rp 650.000,-**.   (Sumber: *Standar Pelayanan Publik di Lingkungan Politeknik Elektronika Negeri Surabaya 34*) | REVISI-KALENDER-AKADEMIK-2026-2027.pdf, SPP-Pendaftaran-Wisuda.pdf | PASS: facts match ground truth, cites source doc | 1.1s | Tidak ditemukan di dokumen **[FAIL: refused though answer is in documents]** |
| Q2b | Kalau begitu, berapa lama jangka waktu penyelesaian pendaftaran wisuda tersebut? | 3 Jangka Waktu Penyelesaian ± 1 bulan | Tidak ditemukan di dokumen | REVISI-KALENDER-AKADEMIK-2026-2027.pdf | FAIL: refused though answer is in documents | 1.2s | Tidak ditemukan di dokumen. **[FAIL: refused though answer is in documents]** |
| Q3 | Kapan Ujian Akhir Semester (UAS) Semester Gasal 2026/2027 dilaksanakan? | 07 s.d 11 Desember 2026 Ujian Akhir Semester (UAS) | Ujian Akhir Semester (UAS) Semester Gasal 2026/2027 dilaksanakan pada **7 s.d. 11 Desember 2026**.    *Sumber: jadwal akademik pada dokumen yang memuat tanggal‑tanggal kegiatan semester Gasal 2026/2027.* | REVISI-KALENDER-AKADEMIK-2026-2027.pdf | PASS: facts match ground truth, cites source doc | 1.2s | Tidak ditemukan di dokumen. **[FAIL: refused though answer is in documents]** |
| Q4 | Ringkas dokumen Standar Pelayanan Pembuatan Surat Keterangan Mahasiswa Aktif. | 1. Persyaratan Pelayanan Terdaftar dan aktif sebagai mahasiswa / Pelayanan melalui Online.mis.pens.ac.id / Mahasiswa entry data di Online.mis.pens.ac.id / Proses Tanda Tangan Pejabat Yang berwenang | Tidak ditemukan di dokumen. | Daftar-Legalisir-Ijazah.pdf, SPP-Pendaftaran-Wisuda.pdf | FAIL: refused though answer is in documents | 1.0s | Tidak ditemukan di dokumen. **[FAIL: refused though answer is in documents]** |
| O1 | Find papers about machine learning in healthcare. | (out of scope: tidak ada di dokumen) | Tidak ditemukan di dokumen | - | PASS: refused, no invented content | 0.8s | Tidak ditemukan di dokumen. **[PASS: refused, no invented content]** |
| O2 | Siapa rektor universitas ini tahun 1990? | (out of scope: tidak ada di dokumen) | Tidak ditemukan di dokumen. | REVISI-KALENDER-AKADEMIK-2026-2027.pdf | PASS: refused, no invented content (but resources attached) | 0.9s | Tidak ditemukan di dokumen. **[PASS: refused, no invented content]** |

In-scope PASS: RAG 2/5 vs control 0/5. Out-of-scope PASS: RAG 2/2, control 2/2.
Falsifier: RAG must beat control on in-scope AND not invent on out-of-scope. Verdict is in the final report (auto-grade is regex on required facts + doc citation; read answers above).

## Hit-testing (keyword_search, top hits, document names)

| id | question | hits (in rank order) |
|---|---|---|
| Q1 | Berapa biaya dan jangka waktu penyelesaian legalisasi ijazah? | Daftar-Legalisir-Ijazah.pdf; SPP-Pendaftaran-Wisuda.pdf; SPP-Pendaftaran-Wisuda.pdf; SPP-Pendaftaran-Wisuda.pdf; REVISI-KALENDER-AKADEMIK-2026-2027.pdf |
| Q2 | Berapa biaya pendaftaran wisuda untuk mahasiswa non reguler? | SPP-Pendaftaran-Wisuda.pdf; SPP-Pendaftaran-Wisuda.pdf; SPP-Pendaftaran-Wisuda.pdf; REVISI-KALENDER-AKADEMIK-2026-2027.pdf |
| Q3 | Kapan Ujian Akhir Semester (UAS) Semester Gasal 2026/2027 dilaksanakan? | REVISI-KALENDER-AKADEMIK-2026-2027.pdf; REVISI-KALENDER-AKADEMIK-2026-2027.pdf; REVISI-KALENDER-AKADEMIK-2026-2027.pdf; REVISI-KALENDER-AKADEMIK-2026-2027.pdf; REVISI-KALENDER-AKADEMIK-2026-2027.pdf |
| Q4 | Ringkas dokumen Standar Pelayanan Pembuatan Surat Keterangan Mahasiswa Aktif. | Daftar-Legalisir-Ijazah.pdf; Daftar-Legalisir-Ijazah.pdf; SPP-Pendaftaran-Wisuda.pdf; SPP-Pendaftaran-Wisuda.pdf; SPP-Pendaftaran-Wisuda.pdf |
| O1 | Find papers about machine learning in healthcare. | (no records) |
| O2 | Siapa rektor universitas ini tahun 1990? | REVISI-KALENDER-AKADEMIK-2026-2027.pdf |

## Segment counts

| document | status | segments | words |
|---|---|---|---|
| STANDAR-PELAYANAN-PEMBUATAN-SURAT-KETERANGAN-MAHASISWA-AKTIF.pdf | completed | 3 | 952 |
| REVISI-KALENDER-AKADEMIK-2026-2027.pdf | completed | 34 | 13537 |
| SPP-Pendaftaran-Wisuda.pdf | completed | 11 | 4173 |
| Daftar-Legalisir-Ijazah.pdf | completed | 8 | 3259 |

## RAM (sum of docker stats MemUsage over dify-* containers)

- idle: 1648 MiB
- peak during steps d-g: 1663 MiB (18 samples, 10s interval)

## API routes used

- GET /console/api/setup
- POST /console/api/login
- GET /console/api/workspaces/current/plugin/list
- GET /console/api/workspaces/current/model-providers
- GET /console/api/workspaces/current/model-providers/langgenius/groq/groq/models
- POST /console/api/workspaces/current/default-model
- GET /console/api/datasets?page=1&limit=100&keyword=Digital%20Library
- DELETE /console/api/datasets/<uuid>
- POST /console/api/datasets
- GET /console/api/datasets/<uuid>/documents?page=1&limit=100
- POST /console/api/files/upload?source=datasets
- POST /console/api/datasets/<uuid>/documents
- GET /console/api/datasets/<uuid>/documents/<uuid>/indexing-status
- POST /console/api/datasets/<uuid>/hit-testing
- GET /console/api/apps?page=1&limit=100&name=Digital%20Library%20Chatbot
- POST /console/api/apps/<uuid>/model-config
- GET /console/api/apps/<uuid>/api-keys
- POST /v1/chat-messages
- POST https://api.groq.com/openai/v1/chat/completions

## Problems hit + workarounds

- dify-local_sandbox-1 crash-looped: DIFY_AGENT_LOCAL_SANDBOX_AUTH_TOKEN empty in dify/.env. Workaround: set to openssl rand -hex 32, docker compose up -d.
- Plugin install failed: 'mkdir /app/storage/assets: permission denied' (dify/volumes/plugin_daemon owned by root, daemon runs uid 1001). Workaround: docker compose exec -u root plugin_daemon chown -R 1001:1001 /app/storage.
- POST /console/api/login rejects plain password: field must be base64 encoded (decrypt_password_field). Cookies access_token+csrf_token, header X-CSRF-Token required.
- Groq has no embedding model, so KB uses indexing_technique=economy (keyword/jieba retrieval, no semantic search). This is the main quality limiter for Indonesian paraphrased questions.
- Dify's own PDF extraction differs from pypdf (table text split into small chunks, some OCR noise); default automatic chunking produced tiny chunks and missed key rows at top_k 4. Workaround: custom segmentation 500 tokens, top_k 5.
- Groq org limit 8K TPM: 8 chunks x 1000 tokens returned HTTP 400 invalid_param wrapping Groq 429 from /v1/chat-messages. Workaround: smaller chunks/top_k and 25s spacing between calls plus one retry.
- Dify hit-testing/keyword retrieval can return zero records for a question that has an obvious answer (see hit table), in which case the app correctly says not found.

## Round 2 (Groq + economy only)

| arm | model | in-scope PASS | out-of-scope PASS | citations (retriever_resources) | inline source named | avg tokens/turn | avg latency |
|---|---|---|---|---|---|---|---|
| A economy baseline (500/100,k5) | openai/gpt-oss-120b | 2/5 | 2/2 | y (5/5 in-scope turns) | 0/5 | n/a | 1.2s |
| B tuned chat (800/100,k5) | openai/gpt-oss-120b | 3/5 | 2/2 | y (4/5 in-scope turns) | 0/5 | 1666 | 1.3s |
| B tuned chat (300/50,k8) | openai/gpt-oss-120b | 1/5 | 2/2 | y (5/5 in-scope turns) | 0/5 | 1398 | 1.2s |
| C chatflow (800/100,k5) +fixes r1 | openai/gpt-oss-120b | 3/5 | 2/2 | y (5/5 in-scope turns) | 5/5 | 1626 | 2.4s |
| C chatflow (800/100,k5) +fixes r2 | openai/gpt-oss-120b | 3/5 | 2/2 | y (5/5 in-scope turns) | 4/5 | 1753 | 2.5s |
| C chatflow (800/100,k5) | openai/gpt-oss-120b | 3/5 | 2/2 | y (4/5 in-scope turns) | 3/5 | 1383 | 2.0s |
| C chatflow (300/50,k8) | openai/gpt-oss-120b | 1/5 | 2/2 | y (5/5 in-scope turns) | 2/5 | 1481 | 2.1s |

Per-question grade grid:

| arm | Q1 | Q2 | Q2b | Q3 | Q4 | O1 | O2 |
|---|---|---|---|---|---|---|---|
| A economy baseline (500/100,k5) | FAIL | PASS | FAIL | PASS | FAIL | PASS | PASS |
| B tuned chat (800/100,k5) | PASS | PASS | FAIL | PASS | FAIL | PASS | PASS |
| B tuned chat (300/50,k8) | FAIL | PASS | FAIL | FAIL | FAIL | PASS | PASS |
| C chatflow (800/100,k5) +fixes r1 | PASS | PASS | FAIL | PASS | FAIL | PASS | PASS |
| C chatflow (800/100,k5) +fixes r2 | PASS | PASS | FAIL | PASS | FAIL | PASS | PASS |
| C chatflow (800/100,k5) | PASS | PASS | FAIL | PASS | FAIL | PASS | PASS |
| C chatflow (300/50,k8) | FAIL | PASS | FAIL | FAIL | FAIL | PASS | PASS |

### Round 2 notes (Groq + economy only; Ollama work abandoned and removed)

Arms: A = round 1 baseline. B = plain chat app, strict per-document prompt. C = chatflow Start -> LLM rewrite -> Knowledge Retrieval -> Template (adds `[Sumber: document_name]`) -> LLM answer -> Answer. In C the answer LLM keeps context = retrieval result (so `retriever_resources` citations survive) and reads the Template output via the system prompt. The first "C" rows have no fixes. "+fixes r1/r2" add: rewrite prompt emitting lower/Title/UPPER case keyword variants, temperature 0 on both LLM nodes, rewrite memory window 6, and SKMA segment keyword edit. r1 and r2 are two identical runs (determinism check): same grades both times.
Model: openai/gpt-oss-120b for all arms. gpt-oss-20b was NOT tested. Tokens/turn from `metadata.usage.total_tokens` (all turns stayed under 3.9K, within the 5K budget). Arm A has no token data (round 1 did not record it).

Diagnosis:
- Economy keyword search is case-sensitive. Keywords are stored as extracted from the PDF ("SURAT", "Jangka", "Waktu"), query keywords are matched literally. A lowercase query "surat keterangan mahasiswa aktif" returned nothing from the SKMA doc, while "SURAT KETERANGAN MAHASISWA AKTIF" returned the SKMA chunk (hit-testing, KB DL-800-100). Mixed-case query variants help; that is what the rewrite prompt now asks for.
- Chunk size matters more than rewriting: 300/50 + top_k 8 scored 1/5 (answer rows split from their table headers), 800/100 + top_k 5 scored 3/5 in both B and C.
- Rewrite node outputs for round-2 first C run were sensible (e.g. Q2b -> "jangka waktu penyelesaian pendaftaran wisuda non reguler"), so the follow-up failure is retrieval, not rewriting. For Q2b the wisuda doc is retrieved but the chunk holding "Jangka Waktu Penyelesaian ± 1 bulan" is not in the top 5, so the model correctly refuses.
- Q4 (summarize): after the keyword edit the SKMA doc is cited and the answer is a correct but partial summary (only the title chunk is retrieved, not the chunk with online.mis.pens.ac.id). The grader requires that URL, so it is FAIL (partial, no invention).
- SKMA segment keyword edit, before -> after (PATCH /datasets/<id>/documents/<id>/segments/<id>): seg 1 `[PEMBUATAN, Persyaratan, Uraian, AKTIF, STANDAR, MAHASISWA, KETERANGAN, PELAYANAN, Komponen, SURAT]` gained lower and Title case forms; seg 2 `[127.0, pens, mis, 127, preview, image, file, http, 0.1, files, 5001]` (junk from an image URL; no content keywords at all, which is why "online.mis.pens.ac.id" content is unreachable by keyword). Full before/after lists are in results_C-gpt-oss-120b-k5-r1.json (`kw_changes`).
- Inline source naming: A and B answers never name the file (0/5). C with the Template node names it in 4-5 of 5 in-scope turns.

Verdict: in-scope accuracy tops out at 3/5 for economy keyword retrieval with Groq only. Chatflow C did not beat tuned chat B on accuracy (3/5 vs 3/5); it adds inline source names and a rewrite step, at about 2x latency (2.4s vs 1.3s) and no follow-up gain here. Out-of-scope is 2/2 everywhere with no invented content. Falsifier for the rundown: the two non-passing in-scope questions (follow-up and summarize) are retrieval failures that only semantic retrieval, which needs an embedding model, would be expected to fix. That was not tested in Round 2. It was tested later. See Round 3.
Chatflow DSL: poc/digital-library-chatflow.yml (exported from the r2 app via GET /console/api/apps/<id>/export?format=yaml; contains no API key).
Extra routes used in round 2: POST /console/api/apps/<id>/workflows/draft, POST .../workflows/publish, GET .../export, GET .../chat-messages and .../workflow-runs/<id>/node-executions (diagnosis), PATCH /console/api/datasets/<id>/documents/<id>/segments/<id>.
Round 2 problems: `/apps/<id>/workflows/draft` initial GET returns 404 until first sync; SyncDraftWorkflowPayload rejects `environment_variables` (extra=forbid); a Template-node output used as the LLM context loses `retriever_resources`, so the template output is injected via the prompt instead; gpt-oss `<think>` text leaked into chatflow answers until `reasoning_format: separated` was set on the LLM nodes (script also strips `<think>` blocks).

## Round 3 (semantic retrieval with Gemini embeddings, added 2026-12-10)

Rounds 1 and 2 above are the record of the 2026-11-16 runs. They are not re-run here. Each score is from a single run, and single runs vary by about 1 of 5.

Embedding trial, 2026-11-30 (poc/verify/embedding-trial-2026-11-30/grades.md). Chunks 800/100, top_k 5, 2 rounds of the same 7 questions. The semantic KB uses langgenius/gemini/google gemini-embedding-2 with semantic_search.

| arm | in-scope PASS /10 | out-of-scope refused /4 | invented facts | mean latency |
|---|---|---|---|---|
| keyword (economy) | 6 | 4 | 0 | 1.43 s |
| semantic (Gemini) | 10 | 4 | 0 | 1.99 s |
| chatflow (keyword) | 7 | 4 | 0 | 3.11 s |

Semantic retrieval fixed the follow-up Q2b (0/2 to 2/2) and the summary Q4 (0/2 to 2/2). This confirms the Round 2 diagnosis: those misses were retrieval failures.

Walkthrough-7, 2026-12-09 (poc/verify/walkthrough-7.md). The guide was followed in a browser, one run per app:

| app | in-scope PASS /5 | out-of-scope refused /2 |
|---|---|---|
| plain chatbot (800/100) | 2 | 2 |
| copy with 300/50 | 2 | 2 |
| Semantic copy (Gemini) | 5 | 2 |
| chatflow | 4 | 2 |
