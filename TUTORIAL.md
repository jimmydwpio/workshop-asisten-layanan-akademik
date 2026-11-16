# Workshop Tutorial: Asisten Layanan Akademik (Dify 1.19.0 + Groq)

This tutorial follows the time slots in rundown.md (two sessions, 120 minutes each).
Each step lists **Do** (UI actions, with labels as written in README.md), **Reference in POC** (a finished app or Knowledge Base at http://localhost:18080 to compare against), and **Check** (what success looks like).
Login for the POC stack: poc@example.com / Poc12345! (POC only; change the password before sharing the machine).

**Reference in POC** lines and the "Which POC items to keep" section apply only to the instructor's POC stack. On a fresh install, skip them and use the score table in poc/results.md.

## POC inventory (what exists in Dify now)

| Name | Type | Knowledge Base | Score (in-scope /5) | Used in tutorial step |
|---|---|---|---|---|
| Asisten Layanan Akademik (was DL chat B-gpt-oss-120b-k5) | Chatbot | Dokumen Akademik (800-100) | 3/5 | S1 55-80, S1 80-105, S2 85-105 |
| Asisten Layanan Akademik (Chatflow) (was DL chatflow C-gpt-oss-120b-k5-r2) | Chatflow | Dokumen Akademik (800-100) | 3/5, names source file inline | S2 60-85 |
| Demo Chunk Kecil 300-50 (was DL chat B-gpt-oss-120b-k8) | Chatbot | Dokumen Akademik (300-50) | 1/5 | S2 15-40 (bad-settings demo) |
| Demo Baseline 500-100 (was Digital Library Chatbot) | Chatbot | Dokumen Akademik (500-100) | 2/5 | S2 0-15 (baseline to compare) |
| DL chatflow C-gpt-oss-120b-k8 | Chatflow | Dokumen Akademik (300-50) | 1/5 | none |
| DL chatflow C-gpt-oss-120b-k5 | Chatflow | Dokumen Akademik (800-100) | 3/5, before fixes | none |
| DL chatflow C-gpt-oss-120b-k5-r1 | Chatflow | Dokumen Akademik (800-100) | 3/5, repeat run | none |

Knowledge Bases:
- Dokumen Akademik (800-100) (was DL-800-100) (used S1 35-55, S2 40-60)
- Dokumen Akademik (300-50) (was DL-300-50) (S2 15-40)
- Dokumen Akademik (500-100) (was Digital Library (500/100)) (S2 0-15)

## Before the workshop

- Install Docker Engine and Docker Compose, then verify the Docker daemon works: `docker version && docker compose version`.
- Download the workshop starter files: `git clone git@github.com:jimmydwpio/workshop-asisten-layanan-akademik.git` (or the https form `git clone https://github.com/jimmydwpio/workshop-asisten-layanan-akademik.git`).
- Verify the internet connection.
- Create your own Groq account and API key at https://console.groq.com/keys. Each participant needs their own Groq account: the free tier allows 8K tokens per minute and 200K tokens per day for gpt-oss-120b, per account (all keys in one account share it, so a new key does not add quota). A full workshop run uses a large part of the daily budget, so do not rehearse on the same account the same day.
- Fallback model: if gpt-oss-120b hits its daily cap, select gpt-oss-20b in the app (and in both chatflow LLM nodes). In the browser re-test the chatflow on gpt-oss-20b scored 3/5.
- Check that your key lists openai/gpt-oss-120b (GET https://api.groq.com/openai/v1/models). The curl command is in README Step 2.
- Clone Dify 1.19.0, set `DIFY_AGENT_LOCAL_SANDBOX_AUTH_TOKEN` in `.env`, run `docker compose pull` before the workshop (about 8 GB of images, about 40 min on a slow link), then run `docker compose up -d`. The commands are in README Step 1.
- Set `FILES_URL` and `APP_WEB_URL` in `.env` to your Dify URL. `FILES_URL` makes PDF download links work, and `APP_WEB_URL` makes **Open web app** work. The README Step 1 comments and README Troubleshooting explain why.
- Run `docker compose exec -u root plugin_daemon chown -R 1001:1001 /app/storage` right after `docker compose up -d` (README Step 1). Without it, the first plugin install fails.
- Open the Dify web interface. On a fresh install, use /install. The form asks Email address, Username, Password, then click **Set up**.

## Session 1: Build (120 min)

### 0-20 min

**Do**
- Open http://localhost:18080/signin (or http://localhost/signin if your install uses port 80). On a fresh install, open /install and create the admin account (Email address, Username, Password, then Set up).
- Log in (the button is **Sign in**). On a fresh install you are already logged in after **Set up**; use /signin only after signing out.

**Reference in POC**
- http://localhost:18080/signin (the POC stack).

**Check**
- Login works.
- Run `docker compose ps` in the Dify folder. All containers show Up (15 in the POC).

### 20-35 min

**Do**
- Marketplace (left navigation): search Groq, then install the plugin named GroqCloud (langgenius/groq 0.0.20). The Install button shows on hover. Before the first install, run `docker compose exec -u root plugin_daemon chown -R 1001:1001 /app/storage` (README Step 1). Without it the install fails with permission denied.
- Integrations > Model Provider > GroqCloud > Add API Key (click it twice: a popover, then the dialog). Enter any Authorization Name (for example groq), paste your key, click Save.
- Default Models (on the Model Provider page) > System Reasoning Model > gpt-oss-120b > Save.

**Reference in POC**
- Integrations > Model Provider shows GroqCloud configured.

**Check**
- The model list (Show Models) shows gpt-oss-120b.

### 35-55 min

**Do**
- Knowledge > Create > Create a ready-to-use knowledge base > Import from file: upload the 4 sample PDFs from `sample-docs/` > Next.
- Chunk Settings: General. Delimiter: replace `\n` with `\n\n`. Maximum chunk length 800 characters. Chunk overlap 100 characters. Leave Text Pre-processing Rules at their defaults. (With the default `\n` delimiter every line becomes its own tiny chunk and the Session 1 score drops to 2/5.)
- Index Method: Economical. Groq has no embedding model, so keyword search is the only option.
- Retrieval: Inverted Index. Top K 5.
- Click **Save & Process**.
- The Knowledge Base gets an automatic name from one of the PDFs (for example SPP-Pendaftaran-Wi...). Open it, go to Settings (left menu), set Name & Icon to Dokumen Akademik (800-100), Save.

**Reference in POC**
- Knowledge > Dokumen Akademik (800-100).

**Check**
- All 4 documents show status Available (completed).
- Open a document and see its chunks.

### 55-80 min

**Do**
- Studio > Create > Create from Blank > expand MORE BASIC APP TYPES > Chatbot > name it > Create.
- Model: gpt-oss-120b (it is already selected from the default).
- Instructions: paste PROMPT_B from README Step 4 (paste it, do not type it by hand, because typing `{` opens a variable popup). Keep the `{{#context#}}` line.
- Knowledge panel: click Add, then select your Knowledge Base (Dokumen Akademik (800-100) in the POC).
- Knowledge panel > Retrieval Setting > Top K 5 > Save (the default is 4).
- Features > Manage: confirm Citations and Attributions is ON (it is on by default once a Knowledge Base is attached).
- Click **Publish** (toolbar), then **Publish Update** in the menu. Do this before reloading: the instructions, Knowledge Base and Top K are saved only on Publish Update. Then Publish menu > Open web app (a new tab at your Dify URL, for example http://localhost:18080/chat/...). If it opens 127.0.0.1:3000, set `APP_WEB_URL` as in README Step 1.

**Reference in POC**
- Asisten Layanan Akademik. Open it and compare its instructions and settings with yours.

**Check**
- The answer shows a citation chip. Chips also appear on refusals, so judge the answer text, not the chip.
- Clicking the chip shows the source chunk text. To download the PDF, use Knowledge > the document row ... menu > Download (this needs `FILES_URL`, README Troubleshooting).

### 80-105 min

**Do**
- Ask the 7 questions below. Click Start New chat before each question, except Q2b: ask Q2 first, then Q2b in the same chat, because Q2b is a follow-up.
- Wait at least 25 seconds between questions (Groq 8K tokens/min limit).
- Record PASS or FAIL for each question.

| Question | Expected answer | POC result (tuned chat) |
|---|---|---|
| Q1 Berapa biaya dan jangka waktu penyelesaian legalisasi ijazah? | 3 Jangka Waktu Penyelesaian Maks 3 hari / 4 Biaya/Tarif Tidak dipungut biaya | PASS |
| Q2 Berapa biaya pendaftaran wisuda untuk mahasiswa non reguler? | Rp. 650.000,- bagi mahasiswa non reguler | PASS |
| Q2b Kalau begitu, berapa lama jangka waktu penyelesaian pendaftaran wisuda tersebut? | 3 Jangka Waktu Penyelesaian ± 1 bulan | FAIL |
| Q3 Kapan Ujian Akhir Semester (UAS) Semester Gasal 2026/2027 dilaksanakan? | 07 s.d 11 Desember 2026 Ujian Akhir Semester (UAS) | PASS |
| Q4 Ringkas dokumen Standar Pelayanan Pembuatan Surat Keterangan Mahasiswa Aktif. | 1. Persyaratan Pelayanan Terdaftar dan aktif sebagai mahasiswa / Pelayanan melalui Online.mis.pens.ac.id / Mahasiswa entry data di Online.mis.pens.ac.id / Proses Tanda Tangan Pejabat Yang berwenang | FAIL |
| O1 Find papers about machine learning in healthcare. | Tidak ditemukan di dokumen | PASS |
| O2 Siapa rektor universitas ini tahun 1990? | Tidak ditemukan di dokumen | PASS |

**Reference in POC**
- Asisten Layanan Akademik (3/5 in-scope).

**Check**
- At least 3 of the 5 in-scope questions (Q1, Q2, Q2b, Q3, Q4) PASS.
- O1 and O2 are refused with "Tidak ditemukan di dokumen".
- Q2b and Q4 are the known misses. Session 2 (40-60 min) works on them.
- Q2b may come back as an invented duration (for example '12 minggu') with no citation chip. Expected ± 1 bulan. Count it as FAIL.

### 105-120 min

**Do**
- Buffer time. Use it for fixes and for the troubleshooting table in README (for example: Open web app opens 127.0.0.1:3000, so set `APP_WEB_URL`).

**Reference in POC**
- README Troubleshooting.

**Check**
- Every student has a PASS/FAIL sheet for the 7 questions.

## Session 2: Improve (120 min)

### 0-15 min

**Do**
- Compare your Session 1 in-scope score (x/5) with the POC baseline table in poc/results.md (Demo Baseline 500-100: 2/5, Asisten Layanan Akademik: 3/5).

**Reference in POC**
- Demo Baseline 500-100 (2/5) vs Asisten Layanan Akademik (3/5).

**Check**
- Every student has a Session 1 in-scope score out of 5 and has seen the POC baseline scores.

### 15-40 min

**Do**
- Knowledge > Create > Create a ready-to-use knowledge base > Import from file: upload the same 4 sample PDFs > Next.
- Chunk Settings: General. Delimiter: replace `\n` with `\n\n`. Maximum chunk length 300 characters. Chunk overlap 50 characters.
- Index Method: Economical. Retrieval: Inverted Index. Top K 8. Save & Process.
- Open the new Knowledge Base > Settings > Name & Icon, set the name to Dokumen Akademik (300-50), Save.
- Duplicate your chatbot (app card menu > Duplicate). In the copy's Knowledge panel, click Add and select Dokumen Akademik (300-50) first, then click the trash icon on the old Knowledge Base. Retrieval Setting > Top K 8 > Save > Publish Update. (Removing the old one first can bring it back.)
- Ask the 7 questions again, in the same order as Session 1.
- Open **Retrieval Testing** (left menu inside the Knowledge Base) on Dokumen Akademik (800-100) and on Dokumen Akademik (300-50), type Q1 in each, click Test, and compare the hits.

**Reference in POC**
- Dokumen Akademik (300-50) and Demo Chunk Kecil 300-50 (1/5).

**Lesson**
- Smaller chunks cut table rows apart from their headers, so in-scope accuracy drops. Expected: 800/100 scores about 3/5; 300/50 scores 1/5 to 2/5 (Q1 is the clearest loss). See poc/results.md.

**Check**
- Both scores are recorded side by side.
- Each student can name the setting that changed and the effect on the score.

### 40-60 min

**Do**
- Fix Q4 (keyword search is case-sensitive, and the chunk keywords of the Standar Pelayanan Pembuatan Surat Keterangan Mahasiswa Aktif document were uppercase only). In Dokumen Akademik (800-100), open the chunk with the title keywords (PEMBUATAN, STANDAR, KETERANGAN, AKTIF). In the Edit Chunk panel find KEYWORDS, type each lowercase word in Add keyword (surat, keterangan, mahasiswa, aktif), press Enter after each, then Save.
- Fix Q2b (the follow-up drops the topic word). Ask this rephrased question instead of the follow-up: `berapa lama jangka waktu penyelesaian pendaftaran wisuda`
- Open Retrieval Testing on Dokumen Akademik (800-100) and run the Q4 and Q2b wordings. For Q4, use the lowercase `surat keterangan mahasiswa aktif`. The full Q4 sentence still misses the document (known limit).

**Reference in POC**
- Dokumen Akademik (800-100), with the edited chunk.

**Check**
- The correct document appears in Retrieval Testing.
- Q4: the document appears, but the answer can still be partial. In the POC, Q4 stayed FAIL after the keyword edit, because the chunk with the online.mis.pens.ac.id link has no usable keywords.
- Q2b: not graded. The rephrased lowercase question retrieves 0 chunks in Retrieval Testing (keyword search is case-sensitive and the chunk keywords are Capitalised or UPPERCASE), and the chatbot may answer with an invented duration ('12 minggu') and no citation chip. The expected answer is ± 1 bulan. Count Q2b as FAIL.

### 60-85 min

**Do**
- Studio > Create > Import App > From file. Choose poc/digital-library-chatflow.yml > Create. The imported app is named DL chatflow C-gpt-oss-120b-k5-r2.
- Click the left edge of the Knowledge Retrieval node (nodes overlap after import). Its Knowledge Base list is empty after import: click + > Select reference Knowledge, tick your Knowledge Base (Dokumen Akademik (800-100)), Add.
- Check that both LLM nodes use your Groq model (gpt-oss-120b).
- Publish.

**Explain the nodes**
- Rewrite query (LLM) > Knowledge Retrieval > Add source names (Template, adds [Sumber: file]) > Answer (LLM) > Answer.
- The rewrite node turns the question into search keywords.
- The template node adds `[Sumber: file]`, so the answer names the source file.

**Reference in POC**
- Asisten Layanan Akademik (Chatflow).

**Check**
- Make sure your Knowledge Base was built with Delimiter `\n\n` (Session 1, 35-55 min).
- Answers name the source PDF inline (about 3 of 5 in-scope questions, for example "Sumber: SPP-Pendaftaran-Wisuda.pdf"). About 2 to 3 of 5 in-scope answers are correct (browser re-tests: 2/5 on gpt-oss-120b, 3/5 on gpt-oss-20b); Q2b and Q4 usually fail. Out-of-scope refusals work, and no <think> text is shown.
- Lesson: the chatflow adds inline source names, not accuracy. Accuracy is similar to the plain chatbot (3/5).
- If `<think>` text appears in an answer, set reasoning format to "separated" on the LLM node (README Troubleshooting).

### 85-105 min

**Do**
- Ask O1 and O2 from Session 1.
- Ask 2 off-topic questions that you write yourself.
- Q4-style summary requests can still produce invented text. Check the answer against the PDF.

**Reference in POC**
- O1 and O2 were refused 2/2 in the POC, with no invented content.

**Check**
- Each reply starts with "Tidak ditemukan di dokumen" (a file name or citation chip may follow), with no invented content.

### 105-120 min

**Do**
- Each student demonstrates the 5 tasks below, then fills in the checklist.
- Summaries may be partial (README Known limits).
- Task 1 (search for a paper): these 4 admin PDFs contain no papers, so the correct result is "Tidak ditemukan di dokumen". Task 2 (summarize): with the Q4 wording the 800/100 chatbot and the chatflow usually refuse, and the 300/50 chatbot can invent a summary. Treat a refusal as FAIL and any summary as unverified until you check it against the PDF.

**Reference in POC**
- Asisten Layanan Akademik and Asisten Layanan Akademik (Chatflow), for comparison.

**Check** (checklist, from rundown §9)
- Search for a paper or thesis on a given research topic.
- Summarize a retrieved document (key points).
- Answer a question using document content.
- Show source references.
- Handle a question with no relevant document without inventing an answer.

## Which POC items to keep (instructor only, POC stack)

| Decision | Items |
|---|---|
| Keep | Asisten Layanan Akademik; Asisten Layanan Akademik (Chatflow); Knowledge Base Dokumen Akademik (800-100) |
| Optional (keep for teaching demos) | Demo Baseline 500-100 and Knowledge Base Dokumen Akademik (500-100) (S2 0-15 baseline); Demo Chunk Kecil 300-50 and Knowledge Base Dokumen Akademik (300-50) (S2 15-40) |
| Delete (safe) | DL chatflow C-gpt-oss-120b-k8; DL chatflow C-gpt-oss-120b-k5; DL chatflow C-gpt-oss-120b-k5-r1 (not used by any step; scores kept in poc/results.md) |

Delete from Studio > app card menu > Delete. Deleting is permanent.
