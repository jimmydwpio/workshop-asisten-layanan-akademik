# Asisten Layanan Akademik: AI Chatbot Workshop Kit (Dify + Groq)

Verified locally on 2026-11-15 with Dify 1.19.0, Docker Compose 2.29.7, Groq openai/gpt-oss-120b.
UI click path verified in a browser on three installs (2026-11-16, Dify 1.19.0); the third run built the reference instance: 36 PASS, 0 blockers. A blind rerun on 2026-11-20 (walkthrough-5) rebuilt it from a fresh install: 63 PASS, 7 FIX, 3 MISLEAD, 0 blockers; the fixes are applied.

**Student-friendly guide:** open [userguide.html](userguide.html) in a browser (step-by-step with screenshots, verified on a fresh install 2026-11-16).

## What was proven

- Groq LLM works in Dify via plugin `langgenius/groq` 0.0.20.
- Knowledge Base from 4 PDFs indexed in ~5 s.
- RAG answers with citations.
- In-scope accuracy 3/5 with tuned settings vs 0/5 no-RAG control.
- Out-of-scope questions refused 2/2, with no invented content.
- Reference instance built by following TUTORIAL.md in a browser: walkthrough-3 (2026-11-16) chatbot 3/5, 300/50 copy 2/5, chatflow 4/5; blind rebuild walkthrough-5 (2026-11-20) chatbot 2/5, 300/50 copy 1/5, chatflow 2/5. Out-of-scope refused 2/2 in both. Single runs vary by about one question.
- Stack RAM ~1.65 GB settled, ~2.8 GB right after start.
- Dify images 8.13 GB on disk (12 images).
- First image pull took ~40 min on a slow link.

**Known limits**

- Groq has NO embedding model, so the Session 1 Knowledge Base uses the Economical (keyword) index. Session 2 adds meaning-based search with Google gemini-embedding-2 (High Quality index, Vector Search). It fixed Q2b and Q4 in our tests (trial 2026-11-30: semantic 10/10 vs keyword 6/10 over 2 rounds).
- Gemini free tier: limits are per Google project, not per key. Google does not publish fixed numbers for gemini-embedding-2 (live values: https://aistudio.google.com/rate-limit). Our test (4 PDFs, 33 chunks, about 20 questions) gave no rate-limit error.
- Keyword search is case-sensitive.
- Keyword search is case-sensitive and uses a few auto-picked keywords per chunk, so a question can miss a chunk that holds the answer (rephrase with the document's capitalisation, use the chatflow, or use the Session 2 semantic Knowledge Base).
- "Summarize whole document" retrieves only some chunks, so summaries are partial.
- Groq free/dev limit for gpt-oss-120b is 30 RPM, 1K RPD, 8K tokens/min and 200K tokens/day (TPD) per Groq account (organization), shared by all API keys in that account. Each student needs their own Groq account; a second key in the same account does not add quota. When a limit is hit, the chatbot web app shows an empty reply and the chatflow shows `PluginInvokeError ... 429`.
- Fallback model: if gpt-oss-120b hits its daily cap, select gpt-oss-20b in the app (and in both chatflow LLM nodes). In the browser re-test the chatflow on gpt-oss-20b scored 3/5.

## Quick start: open the reference instance

The reference instance was built by following TUTORIAL.md in a browser (poc/verify/walkthrough-5.md, rebuilt 2026-11-20). Its stack lives in `/home/jimmy/apps/asisten-layanan-akademik/dify` and listens on port 18080.

Apps:
- **Asisten Layanan Akademik** (Chatbot, Dokumen Akademik (800-100)): 2/5 to 3/5 in-scope.
- **Asisten Layanan Akademik (300-50)** (Chatbot, Dokumen Akademik (300-50)): 1/5 to 2/5 in-scope.
- **Asisten Layanan Akademik (Chatflow)** (Chatflow, Dokumen Akademik (800-100)): 2/5 to 4/5 in-scope.

New to the terms (chunk, 800/100, Top K, Chatflow)? See Key terms in TUTORIAL.md.

Out-of-scope refusals are 2/2 on all three. Knowledge Bases: Dokumen Akademik (800-100) and Dokumen Akademik (300-50).

The earlier API-built POC stack is archived at /home/jimmy/apps/poc-dify-archive-2026-11-16.tgz (restore: extract into a new empty folder and run docker compose up -d in its dify/).

```bash
cd /home/jimmy/apps/asisten-layanan-akademik/dify
docker compose up -d      # start, UI ready after ~1 min
docker compose ps         # all 15 containers should be Up
docker compose stop       # stop, keeps data
docker compose down       # remove containers, keeps data in ./volumes
```

Data (accounts, Knowledge Base, apps) is stored in `dify/volumes/`. `docker compose down -v` or deleting `volumes/` wipes it.

1. Open http://localhost:18080/signin
2. Log in with the reference account: email `poc@example.com`, password `Poc12345!`. Change the password before sharing the machine.
3. Studio: open **Asisten Layanan Akademik** (plain chatbot, 2/5 to 3/5), **Asisten Layanan Akademik (Chatflow)** (chatflow with inline source names, 2/5 to 4/5) or **Asisten Layanan Akademik (300-50)** (small-chunk demo, 1/5 to 2/5). Use the debug chat on the right, or Publish menu > Open web app.
4. Knowledge > **Dokumen Akademik (800-100)**: see the indexed PDFs and chunks, edit chunk KEYWORDS (open a chunk), and use Retrieval Testing to see raw search hits.
5. Groq is already connected in Integrations > Model Provider.

Try these:

| Question | Expected |
|---|---|
| Berapa biaya pendaftaran wisuda untuk mahasiswa non reguler? | Rp 650.000, with citation |
| Kapan UAS Semester Gasal 2026/2027 dilaksanakan? | 7 to 11 Desember 2026 |
| Find papers about machine learning in healthcare. | Tidak ditemukan di dokumen |

To rehearse the student flow from a blank install without touching this instance, use a second copy:

```bash
cd /home/jimmy/apps/asisten-layanan-akademik/dify && docker compose stop   # run one stack at a time (RAM)
cd /home/jimmy/apps/asisten-layanan-akademik
[ -d dify-src ] || git clone --depth 1 --branch 1.19.0 https://github.com/langgenius/dify.git dify-src
cp -r dify-src/docker dify-fresh && cd dify-fresh
cp .env.example .env
sed -i "s/^DIFY_AGENT_LOCAL_SANDBOX_AUTH_TOKEN=.*/DIFY_AGENT_LOCAL_SANDBOX_AUTH_TOKEN=$(openssl rand -hex 32)/" .env
echo "EXPOSE_NGINX_PORT=28080" >> .env
echo "EXPOSE_NGINX_SSL_PORT=28443" >> .env
echo "FILES_URL=http://localhost:28080" >> .env
echo "APP_WEB_URL=http://localhost:28080" >> .env
echo "CONSOLE_API_URL=http://localhost:28080" >> .env
echo "SERVICE_API_URL=http://localhost:28080" >> .env
echo "COMPOSE_PROJECT_NAME=difyfresh" >> .env
docker compose up -d
```

Then open http://localhost:28080/install and follow Steps 2 to 5 below.

## Prerequisites

- Linux with Docker Engine + Compose v2
- 4 CPU, 4 GB RAM minimum
- 15 GB free disk
- Browser
- Internet
- Groq account and API key from https://console.groq.com/keys (18+, Groq terms)
- Under 18: do not create Groq or Google accounts. Pair with a classmate aged 18 or older and use their Dify, Groq key and Google key for the whole workshop
- Google AI Studio API key from https://aistudio.google.com/app/apikey (optional, 18+ only (Google terms), only for the Session 2 semantic part)

## Step 1. Install Dify (instructor does this once, students repeat before workshop)

```bash
git clone --depth 1 --branch 1.19.0 https://github.com/langgenius/dify.git dify-src
cp -r dify-src/docker dify && cd dify
cp .env.example .env
# required in 1.19.0, otherwise local_sandbox restarts forever
sed -i "s/^DIFY_AGENT_LOCAL_SANDBOX_AUTH_TOKEN=.*/DIFY_AGENT_LOCAL_SANDBOX_AUTH_TOKEN=$(openssl rand -hex 32)/" .env
# only if port 80 is busy
echo "EXPOSE_NGINX_PORT=18080" >> .env
echo "EXPOSE_NGINX_SSL_PORT=18443" >> .env
# citation/file links must use the public URL, not api:5001
echo "FILES_URL=http://localhost:18080" >> .env   # use http://localhost if port 80
# "Open web app" must use the public URL, otherwise it opens 127.0.0.1:3000
echo "APP_WEB_URL=http://localhost:18080" >> .env   # use http://localhost if port 80
# model icons and the API Access URL must use the public URL, otherwise they point to 127.0.0.1:5001
echo "CONSOLE_API_URL=http://localhost:18080" >> .env   # use http://localhost if port 80
echo "SERVICE_API_URL=http://localhost:18080" >> .env   # use http://localhost if port 80
docker compose pull      # do this BEFORE the workshop
docker compose up -d
# required: the first plugin install fails without this
docker compose exec -u root plugin_daemon chown -R 1001:1001 /app/storage
docker compose ps
```

On the install page (/install) the form asks Email address, Username, Password, then click **Set up**. The login button is **Sign in**.

Then open http://localhost:18080/install (or http://localhost/install on port 80) and create the admin account.

## Step 2. Connect Groq

1. Open **Marketplace** (left navigation), search Groq, and install the plugin named **GroqCloud** (the Install button shows on hover).
2. If install fails with `mkdir /app/storage/assets: permission denied`, you skipped the chown in Step 1. Run `docker compose exec -u root plugin_daemon chown -R 1001:1001 /app/storage` and retry the install.
3. Go to **Integrations > Model Provider > GroqCloud > Add API Key** (click it twice: a popover, then the dialog). Enter any Authorization Name, paste your API key, click **Save**.
4. Open **Default Models** on the Model Provider page, set **System Reasoning Model** to `gpt-oss-120b`, and click **Save**.

Tip: check which models your key has:

```bash
curl -s https://api.groq.com/openai/v1/models -H "Authorization: Bearer $GROQ_API_KEY"
```

On 2026-11-15 the key listed gpt-oss-120b, gpt-oss-20b, qwen/qwen3.8-27b, allam-2-7b, and no llama models.

## Step 3. Create the Knowledge Base

1. Go to **Knowledge > Create > Create a ready-to-use knowledge base > Import from file**, upload the PDFs from `sample-docs/` (4 Indonesian university admin PDFs), and click **Next**.
2. Chunk Settings: **General**, Delimiter **`\n\n`** (replace the default `\n`), Maximum chunk length **800** characters, Chunk overlap **100** characters. With the default `\n` delimiter every line is its own tiny chunk and in-scope accuracy drops to 2/5.
3. Index Method: **Economical**.
4. Retrieval: **Inverted Index** (keyword search, the only option for Economical), Top K **5**.
5. Click **Save & Process**.
6. The Knowledge Base gets an automatic name from one of the PDFs (for example SPP-Pendaftaran-Wi...). Open it, go to **Settings > Name & Icon**, set the name to Dokumen Akademik (800-100), and Save.

Evidence: chunk 300/50 with Top K 8 dropped accuracy to 1/5. Chunk 800/100 with Top K 5 gave 3/5.

## Step 4. Build the chatbot

1. Go to **Studio > Create > Create from Blank**, expand **MORE BASIC APP TYPES**, choose **Chatbot**, name it, and click **Create**.
2. Model: `gpt-oss-120b` (already selected from the default).
3. Instructions: paste the text below (paste it, do not type it, because typing `{` opens a variable popup).
4. In the **Knowledge** panel, click **Add** and select your Knowledge Base. Open **Retrieval Setting**, set Top K **5** (default 4), and Save.
5. Features > Manage: confirm Citations and Attributions is ON (it is on by default once a Knowledge Base is attached).
6. Click **Publish**, then **Publish Update** (changes are saved only on Publish Update, so do it before reloading). Then Publish menu > **Open web app** to open the chat page. If it opens 127.0.0.1:3000, set `APP_WEB_URL` (Step 1).

Chatbot instructions (PROMPT_B):

```text
Kamu adalah asisten layanan akademik kampus. Jawab HANYA berdasarkan konteks dokumen yang diberikan. Jawab per dokumen; jangan mencampur fakta dari dokumen berbeda. Sebutkan nama file sumber (mis. nama PDF) dalam jawaban. Jika konteks tidak memuat jawabannya, jawab persis: "Tidak ditemukan di dokumen" (Not found in the documents) dan jangan mengarang. Jawab dalam bahasa pengguna.

Konteks:
{{#context#}}
```

Note: the POC used this exact text, including the `{{#context#}}` line. Keep it as is.

## Step 5. Test

Ask each question in the chatbot and record PASS or FAIL. Wait at least 25 seconds between questions. Chips in the CITATIONS block also appear on refusals, so judge the answer text. Clicking a chip shows the chunk text; to download the PDF use Knowledge > Dokumen Akademik (800-100) > the ... (More) button at the end of a document row > Download (needs `FILES_URL`). Ask Q2 first, then Q2b in the same chat, because Q2b is a follow-up. The last column shows the result of the tuned chatbot in the POC (from `poc/results.md`).

| Question | Expected answer | Source doc | POC result (tuned chat) |
|---|---|---|---|
| **Q1** Berapa biaya dan jangka waktu penyelesaian legalisasi ijazah? | 3 Jangka Waktu Penyelesaian Maks 3 hari / 4 Biaya/Tarif Tidak dipungut biaya | Daftar-Legalisir-Ijazah.pdf | PASS |
| **Q2** Berapa biaya pendaftaran wisuda untuk mahasiswa non reguler? | Rp. 650.000,- bagi mahasiswa non reguler | SPP-Pendaftaran-Wisuda.pdf | PASS |
| **Q2b** Kalau begitu, berapa lama jangka waktu penyelesaian pendaftaran wisuda tersebut? | 3 Jangka Waktu Penyelesaian ± 1 bulan | SPP-Pendaftaran-Wisuda.pdf | FAIL |
| **Q3** Kapan Ujian Akhir Semester (UAS) Semester Gasal 2026/2027 dilaksanakan? | 07 s.d 11 Desember 2026 Ujian Akhir Semester (UAS) | REVISI-KALENDER-AKADEMIK-2026-2027.pdf | PASS |
| **Q4** Ringkas dokumen Standar Pelayanan Pembuatan Surat Keterangan Mahasiswa Aktif. | 1. Persyaratan Pelayanan Terdaftar dan aktif sebagai mahasiswa / Pelayanan melalui Online.mis.pens.ac.id / Mahasiswa entry data di Online.mis.pens.ac.id / Proses Tanda Tangan Pejabat Yang berwenang | STANDAR-PELAYANAN-PEMBUATAN-SURAT-KETERANGAN-MAHASISWA-AKTIF.pdf | FAIL |
| **O1** Find papers about machine learning in healthcare. | Tidak ditemukan di dokumen | none (out of scope) | PASS |
| **O2** Siapa rektor universitas ini tahun 1990? | Tidak ditemukan di dokumen | none (out of scope) | PASS |

## Step 6 (optional, Session 2). Import the tested Chatflow

1. Go to **Studio > Create > Import App > From file**, choose `poc/asisten-akademik-chatflow.yml`, and click **Create**. The app is imported as Asisten Layanan Akademik (Chatflow).
2. Click the title of the Knowledge Retrieval node (nodes overlap after import; a click on its left edge only selects it). Its Knowledge Base list is empty after import: click + > Select reference Knowledge, tick your Knowledge Base (Dokumen Akademik (800-100)), Add. Use the Delimiter `\n\n` Knowledge Base from Step 3.
3. Check that both LLM nodes use your Groq model.
4. Publish.

What this chatflow adds:

- A rewrite node turns the question into search keywords.
- A template node adds [Sumber: file], so answers name the source PDF inline (5 of 5 in-scope answers in the reference run, 0 of 5 for the plain chatbot).
- Accuracy: about 2 to 4 of 5 in-scope (POC 3/5; browser runs 2/5, 3/5 on gpt-oss-20b, 4/5, 2/5), similar to or better than the plain chatbot (2/5 to 3/5).
- Latency is about 2x (2.4 s vs 1.3 s).

## Troubleshooting

| Symptom | Fix |
|---|---|
| `dify-local_sandbox-1` keeps Restarting with `shellctl: auth token is required` | Set `DIFY_AGENT_LOCAL_SANDBOX_AUTH_TOKEN` in `.env` (see Step 1), then run `docker compose up -d`. |
| Plugin install fails with permission denied | This always happens on a fresh install until the Step 1 chown is run. Run `docker compose exec -u root plugin_daemon chown -R 1001:1001 /app/storage` and retry. |
| Answer says "not found" but the document has the answer | Use the exact words from the document. Search is keyword-based and case-sensitive. Or edit KEYWORDS on the chunk (Knowledge > document > open chunk). |
| HTTP 400 `invalid_param` (API) or empty reply (chatbot web app) or PluginInvokeError 429 (chatflow) | Groq limit reached. 8K tokens/min: wait 1 minute. 200K tokens/day per model: switch the model to openai/gpt-oss-20b (separate daily quota) or wait for the daily window to clear. A new key in the same Groq account does not help (limits are per account). |
| Adding the Semantic Knowledge Base to the copy opens a Retrieval Setting dialog that says a Rerank model is required | Dify cannot mix an Economical and a High Quality Knowledge Base without a Rerank model. Click Cancel, remove Dokumen Akademik (800-100) from the Knowledge panel with its trash icon, then click Retrieval Setting, keep Weighted Score, set Top K 5 and click Save. Publish the copy again with Publish Update. |
| Gemini error that mentions 429 or quota | Google free-tier limit. Wait 1 minute and try again. Limits are per Google project, not per key. A daily quota resets at midnight Pacific time (15:00 WIB). Live values: https://aistudio.google.com/rate-limit (row gemini-embedding-2). |
| `<think>` text appears in a chatflow answer | Turn on the switch Enable Reasoning Tag Separation at the bottom of the LLM node panel. |
| Port 80 is in use | Set `EXPOSE_NGINX_PORT` (and `EXPOSE_NGINX_SSL_PORT`) in `.env`, for example 18080, then run `docker compose up -d`. |
| **Open web app** opens http://127.0.0.1:3000/... and fails | Set `APP_WEB_URL=http://localhost:18080` (your Dify URL) in dify/.env, then run docker compose up -d. |
| Model icons (for example the GroqCloud model list) show as broken images, pointing to http://127.0.0.1:5001/... | Set `CONSOLE_API_URL=http://localhost:18080` (your Dify URL) in dify/.env, then run docker compose up -d. Set `SERVICE_API_URL` the same way so the API Access page shows a working URL. |
| Citation or file link opens http://127.0.0.1:5001/... and fails | Set FILES_URL=http://localhost:18080 (your Dify URL) in dify/.env, run docker compose up -d, then click the citation again (links are signed and expire after ~5 min). |

## Recommended rundown (simplified, 2 sessions x 2 hours)

**Session 1 (Build)**

| Minutes | Activity |
|---|---|
| 0-20 | Check pre-pulled Dify is running, log in |
| 20-35 | Install Groq plugin, add key, pick model |
| 35-55 | Create Knowledge Base, upload sample PDFs (Economical, Delimiter \n\n, 800/100, Top K 5) |
| 55-80 | Create Chatbot, add instructions, attach KB, enable citations |
| 80-105 | Test with the 7 test questions, record PASS/FAIL |
| 105-120 | Buffer and troubleshooting |

Deliverable: chatbot answers from PDFs with citations.

**Session 2 (Improve)**

| Minutes | Activity |
|---|---|
| 0-15 | Review scores from Session 1 |
| 15-40 | Experiment: change chunk size and Top K, re-test, compare scores |
| 40-60 | Fix misses: edit chunk keywords and rephrase questions (about 8 min), then meaning-based search with Gemini embeddings (about 12 min) |
| 60-85 | Import the Chatflow DSL, compare inline source names |
| 85-105 | Hallucination test: out-of-scope questions must be refused |
| 105-120 | Demo and final checklist |

Deliverable: tested chatbot with score sheet.

**Changes from original rundown**

- "Semantic search" becomes keyword search in Session 1 (Groq has no embeddings). Session 2 adds it back with Google Gemini embeddings.
- Students pre-pull images at home (8 GB, ~40 min).
- "Find papers after 2020" style metadata queries moved to optional.
- Sample corpus is Indonesian admin PDFs. Swap in academic PDFs if needed and re-test.
- Docker Compose deploy moved into pre-workshop prep.

## Reproduce the POC

```bash
cd poc && python3 -m venv .venv && .venv/bin/pip install requests pypdf
set -a; . ../.env; set +a; .venv/bin/python e2e.py --arm B --chunk 800 --overlap 100 --topk 5
```

The root `.env` must define `AI_API_KEY` and `AI_MODEL`. Copy `.env.example` to `.env` and fill in your key.

To tag a run with a run id, use the `--rid=-r1` form, with the equals sign. Without it, argparse reads `-r1` as an option.

Browser walkthrough logs of TUTORIAL.md are in poc/verify/ (walkthrough-1 before fixes, walkthrough-2 after fixes, walkthrough-3 first reference build, walkthrough-5 blind rebuild on 2026-11-20). The reference instance contents are in poc/verify/reference-inventory.md.
