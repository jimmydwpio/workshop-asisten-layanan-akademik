# Workshop Tutorial: Asisten Layanan Akademik (Dify 1.19.0 + Groq)

This tutorial follows the time slots in rundown.md (two sessions, 120 minutes each).
Each step lists **Do** (UI actions, with labels as written in README.md), **Reference in POC** (a finished app or Knowledge Base at http://localhost:18080 to compare against), and **Check** (what success looks like).
Login for the POC stack: poc@example.com / Poc12345! (POC only; change the password before sharing the machine).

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

- Install Docker Engine and Docker Compose, then verify the Docker daemon works.
- Download the workshop starter files.
- Verify the internet connection.
- Obtain your own Groq API key from https://console.groq.com/keys. Each participant needs their own key, because the limit is 8K tokens/min per key.
- Check that your key lists openai/gpt-oss-120b (GET https://api.groq.com/openai/v1/models). The curl command is in README Step 2.
- Clone Dify 1.19.0, set `DIFY_AGENT_LOCAL_SANDBOX_AUTH_TOKEN` in `.env`, run `docker compose pull` before the workshop (about 8 GB of images, about 40 min on a slow link), then run `docker compose up -d`. The commands are in README Step 1.
- Set `FILES_URL` in `.env` to your Dify URL, so citation links work. The README Step 1 comment and README Troubleshooting explain why.
- Open the Dify web interface. On a fresh install, use /install and create the admin account.

## Session 1: Build (120 min)

### 0-20 min

**Do**
- Open http://localhost:18080/signin (or http://localhost/signin if your install uses port 80). On a fresh install, open /install and create the admin account.
- Log in.

**Reference in POC**
- http://localhost:18080/signin (the POC stack).

**Check**
- Login works.
- Run `docker compose ps` in the Dify folder. All containers show Up (15 in the POC).

### 20-35 min

**Do**
- Marketplace (left navigation): search Groq, then install it. The POC used plugin langgenius/groq 0.0.20. If install fails with permission denied, run the fix in README Step 2 and retry.
- Integrations > Model Provider > Groq: paste your API key.
- Default Models (on the Model Provider page): set the default LLM to openai/gpt-oss-120b.

**Reference in POC**
- Integrations > Model Provider shows Groq configured.

**Check**
- The model list shows openai/gpt-oss-120b.

### 35-55 min

**Do**
- Knowledge, then the create button. Upload the 4 sample PDFs from `sample-docs/`.
- Chunk Settings: General. Maximum chunk length 800 characters. Chunk overlap 100 characters.
- Index Method: Economical. Groq has no embedding model, so keyword search is the only option.
- Retrieval: Inverted Index. Top K 5.
- Click **Save & Process**.

**Reference in POC**
- Knowledge > Dokumen Akademik (800-100).

**Check**
- All 4 documents show status Available (completed).
- Open a document and see its chunks.

### 55-80 min

**Do**
- Studio > Create from Blank > Chatbot.
- Model: openai/gpt-oss-120b.
- Instructions: paste PROMPT_B from README Step 4. Keep the `{{#context#}}` line.
- Knowledge panel: click +, then select your Knowledge Base (Dokumen Akademik (800-100) in the POC).
- Features: turn on Citations and Attributions.
- Publish, then Launch.

**Reference in POC**
- Asisten Layanan Akademik. Open it and compare its instructions and settings with yours.

**Check**
- The answer shows a citation chip.
- Clicking the chip downloads the PDF. This needs `FILES_URL` (README Troubleshooting).

### 80-105 min

**Do**
- Ask the 7 questions below. Ask Q2 first, then Q2b in the same chat, because Q2b is a follow-up.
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

### 105-120 min

**Do**
- Buffer time. Use it for fixes and for the troubleshooting table in README.

**Reference in POC**
- README Troubleshooting.

**Check**
- Every student has a PASS/FAIL sheet for the 7 questions.

## Session 2: Improve (120 min)

### 0-15 min

**Do**
- Compare your Session 1 scores with the POC baseline.

**Reference in POC**
- Demo Baseline 500-100 (2/5) vs Asisten Layanan Akademik (3/5).

**Check**
- Every student has an in-scope score out of 5 for both chatbots.

### 15-40 min

**Do**
- Knowledge: create a second Knowledge Base named Dokumen Akademik (300-50). Upload the same 4 sample PDFs.
- Chunk Settings: General. Maximum chunk length 300 characters. Chunk overlap 50 characters.
- Index Method: Economical. Retrieval: Inverted Index. Top K 8.
- Duplicate your chatbot (app card menu > Duplicate). In the copy's Knowledge panel, replace the Knowledge Base with Dokumen Akademik (300-50) and set Top K 8.
- Ask the 7 questions again, in the same order as Session 1.
- Open **Retrieval Testing** (left menu inside the Knowledge Base) on Dokumen Akademik (800-100) and on Dokumen Akademik (300-50), ask Q1 in each, and compare the hits.

**Reference in POC**
- Dokumen Akademik (300-50) and Demo Chunk Kecil 300-50 (1/5).

**Lesson**
- Smaller chunks cut table rows apart from their headers, so in-scope accuracy dropped from 3/5 to 1/5 (poc/results.md).

**Check**
- Both scores are recorded side by side.
- Each student can name the setting that changed and the effect on the score.

### 40-60 min

**Do**
- Fix Q4 (keyword search is case-sensitive, and the chunk keywords of the Standar Pelayanan Pembuatan Surat Keterangan Mahasiswa Aktif document were uppercase only). In Dokumen Akademik (800-100), open the chunk with the title keywords (PEMBUATAN, STANDAR, KETERANGAN, AKTIF). Edit KEYWORDS and add lowercase forms: surat, keterangan, mahasiswa, aktif. Save.
- Fix Q2b (the follow-up drops the topic word). Ask this rephrased question instead of the follow-up: `berapa lama jangka waktu penyelesaian pendaftaran wisuda`
- Open Retrieval Testing on Dokumen Akademik (800-100) and run the Q4 and Q2b wordings.

**Reference in POC**
- Dokumen Akademik (800-100), with the edited chunk.

**Check**
- The correct document appears in Retrieval Testing.
- Q4: the document appears, but the answer can still be partial. In the POC, Q4 stayed FAIL after the keyword edit, because the chunk with the online.mis.pens.ac.id link has no usable keywords.
- Q2b: not graded in the POC. The POC found that the wisuda document is retrieved, but the chunk with "Jangka Waktu Penyelesaian ± 1 bulan" is not in the top 5 (poc/results.md).

### 60-85 min

**Do**
- Studio > Import from DSL > From DSL file. Choose poc/digital-library-chatflow.yml.
- Open the Knowledge Retrieval node and reselect your Knowledge Base (Dokumen Akademik (800-100)).
- Check that both LLM nodes use your Groq model (openai/gpt-oss-120b).
- Publish.

**Explain the nodes**
- Rewrite LLM > Knowledge Retrieval > Template ([Sumber: file]) > answer LLM.
- The rewrite node turns the question into search keywords.
- The template node adds `[Sumber: file]`, so the answer names the source file.

**Reference in POC**
- Asisten Layanan Akademik (Chatflow).

**Check**
- Answers name the PDF inline. In the POC, 3 to 5 of 5 in-scope answers named the file, vs 0 of 5 for the plain chatbot. Accuracy was the same, 3/5.
- If `<think>` text appears in an answer, set reasoning format to "separated" on the LLM node (README Troubleshooting).

### 85-105 min

**Do**
- Ask O1 and O2 from Session 1.
- Ask 2 off-topic questions that you write yourself.

**Reference in POC**
- O1 and O2 were refused 2/2 in the POC, with no invented content.

**Check**
- Each reply is "Tidak ditemukan di dokumen", with no invented content.

### 105-120 min

**Do**
- Each student demonstrates the 5 tasks below, then fills in the checklist.
- Summaries may be partial (README Known limits).

**Reference in POC**
- Asisten Layanan Akademik and Asisten Layanan Akademik (Chatflow), for comparison.

**Check** (checklist, from rundown §9)
- Search for a paper or thesis on a given research topic.
- Summarize a retrieved document (key points).
- Answer a question using document content.
- Show source references.
- Handle a question with no relevant document without inventing an answer.

## Which POC items to keep

| Decision | Items |
|---|---|
| Keep | Asisten Layanan Akademik; Asisten Layanan Akademik (Chatflow); Knowledge Base Dokumen Akademik (800-100) |
| Optional (keep for teaching demos) | Demo Baseline 500-100 and Knowledge Base Dokumen Akademik (500-100) (S2 0-15 baseline); Demo Chunk Kecil 300-50 and Knowledge Base Dokumen Akademik (300-50) (S2 15-40) |
| Delete (safe) | DL chatflow C-gpt-oss-120b-k8; DL chatflow C-gpt-oss-120b-k5; DL chatflow C-gpt-oss-120b-k5-r1 (not used by any step; scores kept in poc/results.md) |

Delete from Studio > app card menu > Delete. Deleting is permanent.
