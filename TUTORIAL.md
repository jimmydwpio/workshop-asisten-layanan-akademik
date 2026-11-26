# Workshop Tutorial: Asisten Layanan Akademik (Dify 1.19.0 + Groq)

This tutorial follows the time slots in rundown.md (two sessions, 120 minutes each).
Each step lists **Do** (UI actions, with labels as written in README.md), **Reference instance** (a finished app or Knowledge Base at http://localhost:18080 to compare against), and **Check** (what success looks like).
Login for the reference instance: poc@example.com / Poc12345! (change the password before sharing the machine).

**Reference instance** lines point to the instructor's instance built by following this tutorial (poc/verify/reference-inventory.md). On a student machine, your own apps are the reference.

## Key terms

- **RAG (retrieval-augmented generation)**: the chatbot first searches your documents for relevant pieces, then the LLM writes an answer using only those pieces.
- **LLM**: the language model that writes the answer. Here: gpt-oss-120b on Groq.
- **Knowledge Base**: Dify's store of your uploaded PDFs, split into chunks and indexed so they can be searched.
- **Chunk**: a small piece of a document. Search returns chunks, not whole files.
- **Delimiter**: where Dify is allowed to cut text into chunks. `\n\n` means "at a blank line" (paragraph boundary). The default `\n` cuts at every line and makes tiny, useless chunks.
- **Maximum chunk length**: the upper size of one chunk, in characters.
- **Chunk overlap**: how many characters at the end of one chunk are repeated at the start of the next, so a sentence on the boundary is not lost.
- **800/100 and 300/50**: shorthand for "maximum chunk length / chunk overlap" in characters. 800/100 = chunks up to 800 characters, overlapping by 100. 300/50 = smaller chunks, overlapping by 50.
- **Index Method: Economical (Inverted Index)**: keyword search. Dify stores about 10 keywords per chunk and matches the exact words in the question, so it is case-sensitive. It needs no embedding model, which is why we use it (Groq has none). The other method, High Quality, does meaning-based search but needs an embedding provider.
- **Top K**: how many chunks are sent to the LLM for each question (5 in Session 1, 8 in the 300/50 experiment).
- **Chatbot (app type)**: a simple app configured on one screen: instructions, model, and Knowledge Base.
- **Chatflow (app type)**: a visual pipeline of connected steps (nodes) that you can extend. Ours: Rewrite query > Knowledge Retrieval > Add source names > Answer.
- **Citation**: the chip under an answer that shows which document chunk was used. Chips can also appear under refusals, so judge the answer text.
- **In-scope / out-of-scope question**: in-scope means the answer is in the PDFs; out-of-scope means it is not, and the chatbot must reply "Tidak ditemukan di dokumen".
- **Score 3/5**: correct answers out of the 5 in-scope test questions (Q1, Q2, Q2b, Q3, Q4).

## Reference instance inventory

| App | Mode | Knowledge Base | Tutorial slot | In-scope score |
|---|---|---|---|---|
| Asisten Layanan Akademik | Chatbot | Dokumen Akademik (800-100) | S1 55-105, S2 85-105 | 2/5 to 3/5 |
| Asisten Layanan Akademik (300-50) | Chatbot | Dokumen Akademik (300-50) | S2 15-40 | 1/5 to 2/5 |
| Asisten Layanan Akademik (Chatflow) | Chatflow | Dokumen Akademik (800-100) | S2 60-105 | 2/5 to 4/5 |

Out-of-scope refusals: 2/2 on all three.

Knowledge Bases:
- Dokumen Akademik (800-100) (used S1 35-55, S2 40-60)
- Dokumen Akademik (300-50) (S2 15-40)

## Before the workshop

- Install Docker Engine and Docker Compose, then verify the Docker daemon works: `docker version && docker compose version`.
- Download the workshop starter files: `git clone git@github.com:jimmydwpio/workshop-asisten-layanan-akademik.git` (or the https form `git clone https://github.com/jimmydwpio/workshop-asisten-layanan-akademik.git`).
- Verify the internet connection.
- Create your own Groq account and API key at https://console.groq.com/keys. Each participant needs their own Groq account: the free tier allows 8K tokens per minute and 200K tokens per day for gpt-oss-120b, per account (all keys in one account share it, so a new key does not add quota). A full workshop run uses a large part of the daily budget, so do not rehearse on the same account the same day.
- Fallback model: if gpt-oss-120b hits its daily cap, select gpt-oss-20b in the app (and in both chatflow LLM nodes). Scores on gpt-oss-20b are similar or slightly lower.
- Check that your key lists openai/gpt-oss-120b (GET https://api.groq.com/openai/v1/models). The curl command is in README Step 2.
- Clone Dify 1.19.0, set `DIFY_AGENT_LOCAL_SANDBOX_AUTH_TOKEN` in `.env`, run `docker compose pull` before the workshop (about 8 GB of images, about 40 min on a slow link), then run `docker compose up -d`. The commands are in README Step 1.
- Set `FILES_URL`, `APP_WEB_URL`, `CONSOLE_API_URL` and `SERVICE_API_URL` in `.env` to your Dify URL. `FILES_URL` makes PDF download links work, `APP_WEB_URL` makes **Open web app** work, `CONSOLE_API_URL` makes the model icons load, and `SERVICE_API_URL` makes the API Access URL work. The README Step 1 comments and README Troubleshooting explain why.
- Run `docker compose exec -u root plugin_daemon chown -R 1001:1001 /app/storage` right after `docker compose up -d` (README Step 1). Without it, the first plugin install fails.
- Open the Dify web interface. On a fresh install, use /install. The form asks Email address, Username, Password, then click **Set up**.

## Session 1: Build (120 min)

### 0-20 min

**Do**
- Open http://localhost:18080/signin (or http://localhost/signin if your install uses port 80). On a fresh install, open /install and create the admin account (Email address, Username, Password, then Set up).
- Log in (the button is **Sign in**). On a fresh install you are already logged in after **Set up**; use /signin only after signing out.

**Reference instance**
- http://localhost:18080/signin (the reference instance).

**Check**
- Login works.
- Run `docker compose ps` in the Dify folder. All containers show Up (15 in the reference instance).

### 20-35 min

**Do**
- Marketplace (left navigation): search Groq, then install the plugin named GroqCloud (langgenius/groq 0.0.20). The Install button shows on hover. Before the first install, run `docker compose exec -u root plugin_daemon chown -R 1001:1001 /app/storage` (README Step 1). Without it the install fails with permission denied.
- Integrations > Model Provider > GroqCloud > Add API Key (click it twice: a popover, then the dialog). Enter any Authorization Name (for example groq), paste your key, click Save.
- Default Models (on the Model Provider page) > System Reasoning Model > gpt-oss-120b > Save.

**Reference instance**
- Integrations > Model Provider shows GroqCloud configured.

**Check**
- The model list (Show Models) shows gpt-oss-120b.

### 35-55 min

**Do**
- Knowledge > Create > Create a ready-to-use knowledge base > Import from file: upload the 4 sample PDFs from `sample-docs/` > Next.
- Chunk Settings: General. Delimiter: replace `\n` with `\n\n`. Maximum chunk length 800 characters. Chunk overlap 100 characters. Leave Text Pre-processing Rules at their defaults. (With the default `\n` delimiter every line becomes its own tiny chunk and the Session 1 score drops to 2/5.) (see Key terms: Delimiter, 800/100)
  - Why these settings:
    - Delimiter `\n\n` (blank line): Dify cuts only at paragraph breaks, so a paragraph or a table row stays in one chunk. The default `\n` cuts at every line, so each chunk is one short line without its heading. With `\n` the chatbot scored 2/5.
    - Maximum chunk length 800: big enough to keep a table row together with its heading (for example "4 Biaya/Tarif" with the fee lines). Smaller chunks (300, in Session 2) cut rows away from their headings and score 1/5 to 2/5.
    - Chunk overlap 100: the last 100 characters of one chunk are repeated at the start of the next, so a sentence on the boundary is not lost.
    - Size check: with Top K 5, one question sends about 1,700 tokens to Groq (poc/results.md), well below the 8K tokens per minute limit.
- Index Method: Economical. Groq has no embedding model, so keyword search is the only option.
- Retrieval: Inverted Index. Top K 5.
- Click **Save & Process**.
- The Knowledge Base gets an automatic name from one of the PDFs (for example SPP-Pendaftaran-Wi...). Open it, go to Settings (left menu), set Name & Icon to Dokumen Akademik (800-100), Save.

**Reference instance**
- Knowledge > Dokumen Akademik (800-100).

**Check**
- All 4 documents show status Available (completed).
- Open a document and see its chunks.

### 55-80 min

**Do**
- Studio > Create > Create from Blank > expand MORE BASIC APP TYPES > Chatbot > name it Asisten Layanan Akademik (later steps use this name) > Create. (Chatbot: see Key terms)
- Model: gpt-oss-120b (it is already selected from the default).
- Instructions: paste PROMPT_B from README Step 4 (paste it, do not type it by hand, because typing `{` opens a variable popup). If a New variable popup still shows after the paste, press Esc. Keep the `{{#context#}}` line.
- Knowledge panel: click Add, then select your Knowledge Base (Dokumen Akademik (800-100) in the reference instance).
- Knowledge panel > Retrieval Setting > Top K 5 > Save (the default is 4).
- Features > Manage: confirm Citations and Attributions is ON (it is on by default once a Knowledge Base is attached).
- Click **Publish** (toolbar), then **Publish Update** in the menu. Do this before reloading: the instructions, Knowledge Base and Top K are saved only on Publish Update. Then Publish menu > Open web app (a new tab at your Dify URL, for example http://localhost:18080/chat/...). If it opens 127.0.0.1:3000, set `APP_WEB_URL` as in README Step 1.

**Reference instance**
- Asisten Layanan Akademik. Open it and compare its instructions and settings with yours.

**Check**
- The answer shows a citation chip. Chips also appear on refusals, so judge the answer text, not the chip.
- Clicking the chip shows the source chunk text. To download the PDF, use Knowledge > the document row ... menu > Download (this needs `FILES_URL`, README Troubleshooting).

### 80-105 min

**Do**
- Ask the 7 questions below. Click Start New chat before each question, except Q2b: ask Q2 first, then Q2b in the same chat, because Q2b is a follow-up.
- Wait at least 25 seconds between questions (Groq 8K tokens/min limit).
- Record PASS or FAIL for each question.

| Question | Expected answer |
|---|---|
| Q1 Berapa biaya dan jangka waktu penyelesaian legalisasi ijazah? | 3 Jangka Waktu Penyelesaian Maks 3 hari / 4 Biaya/Tarif Tidak dipungut biaya |
| Q2 Berapa biaya pendaftaran wisuda untuk mahasiswa non reguler? | Rp. 650.000,- bagi mahasiswa non reguler |
| Q2b Kalau begitu, berapa lama jangka waktu penyelesaian pendaftaran wisuda tersebut? | 3 Jangka Waktu Penyelesaian ± 1 bulan |
| Q3 Kapan Ujian Akhir Semester (UAS) Semester Gasal 2026/2027 dilaksanakan? | 07 s.d 11 Desember 2026 Ujian Akhir Semester (UAS) |
| Q4 Ringkas dokumen Standar Pelayanan Pembuatan Surat Keterangan Mahasiswa Aktif. | 1. Persyaratan Pelayanan Terdaftar dan aktif sebagai mahasiswa / Pelayanan melalui Online.mis.pens.ac.id / Mahasiswa entry data di Online.mis.pens.ac.id / Proses Tanda Tangan Pejabat Yang berwenang |
| O1 Find papers about machine learning in healthcare. | Tidak ditemukan di dokumen |
| O2 Siapa rektor universitas ini tahun 1990? | Tidak ditemukan di dokumen |

**Reference instance**
- Asisten Layanan Akademik (about 2 to 3 of 5 in-scope).

**Check**
- Expect 2 or 3 of the 5 in-scope questions (Q1, Q2, Q2b, Q3, Q4) to PASS. A single run varies by one question. Q2b and Q4 are known misses, and Q3 sometimes answers "Tidak ditemukan di dokumen".
- O1 and O2 are refused with "Tidak ditemukan di dokumen".
- Q2b and Q4 are the known misses. Session 2 (40-60 min) works on them.
- Q2b may come back as an invented duration (for example '12 minggu') with no citation chip. Expected ± 1 bulan. Count it as FAIL.

### 105-120 min

**Do**
- Buffer time. Use it for fixes and for the troubleshooting table in README (for example: Open web app opens 127.0.0.1:3000, so set `APP_WEB_URL`).

**Reference instance**
- README Troubleshooting.

**Check**
- Every student has a PASS/FAIL sheet for the 7 questions.

## Session 2: Improve (120 min)

### 0-15 min

**Do**
- Compare your Session 1 in-scope score (x/5) with the "Round 2" table in poc/results.md (plain chatbot 800/100 = 3/5, 300/50 = 1/5, chatflow = 3/5). The "RAG 2/5 vs control 0/5" line near the top of that file is the first POC, not the baseline. A single run varies by one question. (No app to open.)

**Reference instance**
- poc/results.md, "Round 2" table (no app).

**Check**
- Every student has a Session 1 in-scope score out of 5 and has seen the baseline scores.

### 15-40 min

**Do**
- Knowledge > Create > Create a ready-to-use knowledge base > Import from file: upload the same 4 sample PDFs > Next.
- Chunk Settings: General. Delimiter: replace `\n` with `\n\n`. Maximum chunk length 300 characters. Chunk overlap 50 characters. (see Key terms: 800/100 and 300/50)
- Index Method: Economical. Retrieval: Inverted Index. Top K 8. Save & Process.
  - Why Top K 8:
    - Each 300-character chunk holds less than half the text of an 800-character chunk. Raising Top K from 5 to 8 sends more chunks, so the model still gets a similar amount of text (8 x 300 = 2,400 characters, against 5 x 800 = 4,000).
    - Even so, the score drops (1/5 to 2/5): small chunks split table rows away from their headings, and more pieces do not put them back together.
    - This experiment changes two settings at once (chunk size and Top K). poc/results.md attributes the drop to the chunk size.
- Open the new Knowledge Base > Settings > Name & Icon, set the name to Dokumen Akademik (300-50), Save.
- Duplicate your chatbot (in Studio, hover the app card, click its ... (More actions) button > Duplicate; name the copy Asisten Layanan Akademik (300-50) in the Duplicate dialog; the copy opens). In the copy's Knowledge panel, click Add. The old Knowledge Base is already ticked: also tick Dokumen Akademik (300-50) and click Add. Then hover the Dokumen Akademik (800-100) row and click its trash icon. Retrieval Setting > Top K 8 > Save > Publish Update. (Removing the old one first can bring it back.)
- Ask the 7 questions again, in the same order as Session 1.
- Open **Retrieval Testing** (left menu inside the Knowledge Base) on Dokumen Akademik (800-100) and on Dokumen Akademik (300-50), type Q1 in each, click Test, and compare the hits.

**Reference instance**
- Asisten Layanan Akademik (300-50) (1/5 to 2/5) and Knowledge Base Dokumen Akademik (300-50).

**Lesson**
- Smaller chunks cut table rows apart from their headers, so in-scope accuracy drops. Expected: 800/100 scores about 3/5; 300/50 scores 1/5 to 2/5 (Q1 is the clearest loss). See poc/results.md.

**Check**
- Both scores are recorded side by side.
- Each student can name the setting that changed and the effect on the score.

### 40-60 min

**Do**
- Fix Q4 (keyword search is case-sensitive, and the chunk keywords of the Standar Pelayanan Pembuatan Surat Keterangan Mahasiswa Aktif document were uppercase only). Knowledge > Dokumen Akademik (800-100) > click the document STANDAR-PELAYANAN-PEMBUATAN-SURAT-KETERANGAN-MAHASISWA-AKTIF.pdf > click Chunk-01 (the title chunk, keywords PEMBUATAN, STANDAR, KETERANGAN, AKTIF). In the Edit Chunk panel, under KEYWORDS click the Add keyword field, type surat and press Enter; repeat for keterangan, mahasiswa and aktif; then click Save.
- Fix Q2b (the follow-up drops the topic word). Ask this rephrased question instead of the follow-up: `berapa lama jangka waktu penyelesaian pendaftaran wisuda`
- Open Retrieval Testing on Dokumen Akademik (800-100) and run the Q4 and Q2b wordings. For Q4, use the lowercase `surat keterangan mahasiswa aktif`. The full Q4 sentence still misses the document (known limit).

**Reference instance**
- Dokumen Akademik (800-100), with the edited chunk.

**Check**
- The correct document appears in Retrieval Testing.
- Q4: in Retrieval Testing the lowercase wording shows the STANDAR document (Chunk-01). In the chatbot, the full Q4 sentence can still answer "Tidak ditemukan di dokumen" with no STANDAR citation. Count Q4 as FAIL. (The chunk with the online.mis.pens.ac.id link has no usable keywords.)
- Q2b: not graded. The rephrased lowercase question retrieves 0 chunks in Retrieval Testing (keyword search is case-sensitive and the chunk keywords are Capitalised or UPPERCASE), and the chatbot may answer with an invented duration ('12 minggu') and no citation chip. The expected answer is ± 1 bulan. Count Q2b as FAIL.

### 60-85 min

**Do**
- Studio > Create > Import App > From file. Choose poc/digital-library-chatflow.yml > Create. The app is imported as DL chatflow C-gpt-oss-120b-k5-r2 (a test name: DL = the old Digital Library project, C = test variant C, k5 = Top K 5, r2 = run 2). Rename it: Studio > hover the app card > ... (More actions) > Edit Info > name Asisten Layanan Akademik (Chatflow) > Save. The web app page keeps the old title DL chatflow C-gpt-oss-120b-k5-r2; only the Studio card name changes. (Chatflow: see Key terms)
- Click the title of the Knowledge Retrieval node (nodes overlap after import; a click on its left edge only selects it). Its Knowledge Base list is empty after import: click + > Select reference Knowledge, tick your Knowledge Base (Dokumen Akademik (800-100)), Add.
- Check that both LLM nodes use your Groq model (gpt-oss-120b).
- Click Publish (toolbar), then Publish in the menu (it reads Publish, not Publish Update, because the imported app was never published). Then Publish menu > Open web app and ask the 7 questions as in Session 1 (Start New chat before each, Q2b in the same chat as Q2, 25 seconds apart).

**Explain the nodes**
The chatflow runs 5 steps in order: Start > Rewrite query > Knowledge Retrieval > Add source names > Answer.
1. Rewrite query (LLM): turns the question into 4 to 8 Indonesian search keywords. It adds the document or service name (for example "pendaftaran wisuda"), uses the chat history for follow-ups such as "tersebut", and writes each keyword in lowercase, Capitalised and UPPERCASE. Why: the Economical index is keyword search and is case-sensitive, and a follow-up question such as Q2b has no topic word of its own. This step is why the chatflow can answer Q2b when the plain chatbot cannot.
2. Knowledge Retrieval: searches Dokumen Akademik (800-100) with those keywords and returns up to 5 chunks (Top K 5).
3. Add source names (Template): writes "[Sumber: file name]" above each chunk. Why: the Answer step then sees which PDF each chunk came from and can name it in the answer. The plain chatbot only shows citation chips.
4. Answer (LLM): uses the same instructions as your chatbot: answer only from the chunks, name the source file, and reply "Tidak ditemukan di dokumen" if the chunks do not contain the answer.
5. Answer (output): shows the text in the chat.

Trade-offs: two LLM calls per question, so it is about 2x slower (2.4 s vs 1.3 s) and uses more of your Groq tokens. The rewrite step can produce different keywords for the same question, so results vary from run to run.

**Reference instance**
- Asisten Layanan Akademik (Chatflow).

**Check**
- Make sure your Knowledge Base was built with Delimiter `\n\n` (Session 1, 35-55 min).
- Answers name the source PDF inline (for example "Sumber: SPP-Pendaftaran-Wisuda.pdf"). Usually 2 to 4 of 5 in-scope answers are correct; Q4 stays partial. Results vary from run to run. Out-of-scope refusals work, and no <think> text is shown.
- Q2 can come back as "Tidak ditemukan di dokumen (SPP-Pendaftaran-Wisuda.pdf)". The Rewrite query step chose different keywords, the search missed the fee chunk, and the Answer step refused instead of guessing. Ask again in a new chat, and record the first answer.
- Lesson: the chatflow adds inline source names and can match or beat the plain chatbot, but results vary run to run.
- If `<think>` text appears in an answer, set reasoning format to "separated" on the LLM node (README Troubleshooting).

### 85-105 min

**Do**
- In Asisten Layanan Akademik, ask O1 and O2 from Session 1 (optionally repeat on the other two apps).
- Ask 2 off-topic questions that you write yourself.
- Q4-style summary requests can still produce invented text. Check the answer against the PDF.

**Reference instance**
- O1 and O2 were refused 2/2 on all three reference apps, with no invented content.

**Check**
- Each reply starts with "Tidak ditemukan di dokumen" (a file name or citation chip may follow), with no invented content.

### 105-120 min

**Do**
- Each student demonstrates the 5 tasks below, then fills in the checklist.
- Summaries may be partial (README Known limits).
- Task 1 (search for a paper): these 4 admin PDFs contain no papers, so the correct result is "Tidak ditemukan di dokumen". Task 2 (summarize): with the Q4 wording the 800/100 chatbot and the chatflow usually refuse, and the 300/50 chatbot can invent a summary. Treat a refusal as FAIL and any summary as unverified until you check it against the PDF.

**Reference instance**
- Asisten Layanan Akademik and Asisten Layanan Akademik (Chatflow), for comparison.

**Check** (checklist, from rundown §9)
- Search for a paper or thesis on a given research topic.
- Summarize a retrieved document (key points).
- Answer a question using document content.
- Show source references.
- Handle a question with no relevant document without inventing an answer.
