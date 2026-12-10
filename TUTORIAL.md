# Workshop Tutorial: Asisten Layanan Akademik (Dify 1.19.0 + Groq)

This tutorial follows the time slots in rundown.md (two sessions, 120 minutes each).
Each step lists **Do** (UI actions, with labels as written in README.md). It also lists **Reference instance** (a finished app or Knowledge Base at http://localhost:18080 to compare against) and **Check** (what success looks like).
Login for the reference instance: poc@example.com / Poc12345! (change the password before sharing the machine).

**Reference instance** lines point to the instructor's instance built by following this tutorial (poc/verify/reference-inventory.md). On a student machine, your own apps are the reference.

## Big picture

In this workshop you build a chatbot for campus academic services. A student types a question, for example "Berapa biaya pendaftaran wisuda?". The chatbot answers from four real campus PDFs.

You build it with **Dify**. Dify is an open-source platform. You make AI apps with clicks, and you write no app code. Dify runs on your own laptop inside Docker (a tool that runs programs in isolated boxes called containers).

The "brain" is an **LLM** (large language model). An LLM is a program that writes text. Here it is gpt-oss-120b. It runs on **Groq**, a cloud service. Dify sends each question to Groq over the internet. Your API key (a secret password) tells Groq that the question is yours.

The LLM never read our campus PDFs. If you ask it about the wisuda fee, it guesses. A confident wrong answer is called a **hallucination**.

**RAG** (retrieval-augmented generation) fixes this. It works like an open-book exam. The chatbot first finds the right pages in the PDFs. Then the LLM reads only those pages and answers.

The path of one question:

1. You type a question.
2. Dify does a keyword search in the Knowledge Base (your PDFs, cut into small pieces).
3. Dify picks the 5 best pieces (chunks).
4. Dify sends the instructions and the 5 chunks to Groq.
5. Groq writes the answer. Dify shows it with a citation (the source).

`Question -> keyword search in Knowledge Base -> top 5 chunks -> instructions + chunks -> Groq LLM -> answer + citation`

Session 1 uses keyword search. Session 2 adds meaning-based search (vector search) with Google Gemini embeddings.

## Key terms

### Tools

- **Docker**: a tool that runs programs in isolated boxes (containers) on your laptop. Why it matters here: Dify runs as about 15 containers (web page, API, database, worker, plugin runner, sandbox and others). Example: `docker compose ps` shows all containers as Up.
- **Dify**: an open-source platform to build AI apps with clicks. Why it matters here: you build the chatbot and the chatflow in its Studio. You do not write app code.
- **Token**: a small piece of text that the LLM counts, about 3 to 4 letters. Why it matters here: Groq limits you by tokens. One question with Top K 5 uses about 1,700 tokens. That is why you wait 25 seconds between questions.
- **Groq**: a cloud service that runs the LLM gpt-oss-120b. Why it matters here: Dify sends each question to Groq over the internet. Groq has no embedding model. The free tier gives each account 8K tokens per minute and 200K tokens per day.
- **API key**: a secret text that proves the request comes from your Groq account. Why it matters here: without it, Groq refuses Dify. Keep it private. Example: you paste it in Model Provider > GroqCloud > Add API Key.
- **Plugin**: an add-on that teaches Dify something new. Why it matters here: the GroqCloud plugin teaches Dify how to talk to Groq. Install it before you add the key.

### AI basics

- **LLM**: a program that writes text, trained on very large amounts of text. Why it matters here: it writes the final answer. It does not know our campus PDFs. Example: gpt-oss-120b.
- **Prompt (instructions)**: the text that tells the LLM how to behave. Why it matters here: our instructions say "answer only from the documents" and "if the answer is not there, say Tidak ditemukan di dokumen".
- **Hallucination**: an answer that sounds right but is invented. Why it matters here: our whole design tries to stop it. Example: the LLM says "12 minggu" for the wisuda duration. The PDF says about 1 bulan.
- **Embedding**: a list of numbers that stands for the meaning of a text. Why it matters here: meaning-based search needs an embedding model. Groq has none, so Session 2 uses Google's gemini-embedding-2.
- **System Reasoning Model**: the default model Dify uses for new apps and for its own helper tasks. Why it matters here: we set it to gpt-oss-120b, so every new app picks it automatically.

### Documents

- **Knowledge Base**: Dify's store of your uploaded PDFs, cut into chunks and indexed. Why it matters here: the chatbot searches it for every question. Example: Dokumen Akademik (800-100).
- **Chunk**: a small piece of a document. Why it matters here: search returns chunks, not whole files. Example: one chunk holds the heading "4 Biaya/Tarif" and the fee lines.
- **`\n` (line break) and delimiter**: `\n` means "start a new line". `\n\n` means a blank line, so a new paragraph. The delimiter is the mark where Dify may cut the text into chunks. Why it matters here: the default `\n` cuts at every line and makes tiny chunks without headings. We use `\n\n`.
- **Maximum chunk length**: the largest size of one chunk, in characters. Why it matters here: it must be big enough to keep a table row with its heading. We use 800.
- **Chunk overlap**: the number of characters repeated at the end of one chunk and the start of the next. Why it matters here: a sentence on the cut line is not lost. We use 100.
- **800/100 and 300/50**: short for "maximum chunk length / chunk overlap". 800/100 gives bigger chunks. 300/50 gives smaller chunks. Why it matters here: the two settings give different scores, and you compare them in Session 2.
- **Index (Economical vs High Quality)**: the way Dify makes your chunks searchable. Economical is a keyword index. It stores about 10 keywords per chunk. It matches exact words, and upper and lower case are different. High Quality is meaning-based search (vector search). It uses an embedding model and is not case-sensitive. Why it matters here: Session 1 uses Economical because Groq has no embedding model. In Session 2 you build a High Quality Knowledge Base with Google's gemini-embedding-2. The Economical keywords are picked automatically, and some can be noise. Example: the keyword "SURAT" does not match "surat".
- **Vector Search**: a search that compares the meaning of the question with the meaning of each chunk (their embeddings) and returns the closest chunks. Why it matters here: it finds a chunk even when the words or the capitals are different. Example: the full Q4 sentence finds the STANDAR document.
- **Top K**: the number of chunks Dify sends to the LLM for each question. Why it matters here: too few chunks, and the answer may be missing. Too many, and you use more tokens and add noise. The default is 4. We use 5.

### Apps

- **Studio**: the part of Dify where you create and edit your apps. Example: Studio > Create from Blank.
- **Chatbot**: a simple app set up on one screen: instructions, model and Knowledge Base. Why it matters here: it is the first app you build.
- **Chatflow**: an app made of connected steps (nodes) that you can see as a diagram. Why it matters here: ours first rewrites the question, then searches, then answers.
- **Node**: one step in a chatflow. Example: the Knowledge Retrieval node searches your Knowledge Base.
- **Publish**: the button that makes your edits live. Why it matters here: edits are only a draft. The web app uses the last published version. After each change, click **Publish Update**.

### Testing

- **In-scope / out-of-scope**: an in-scope question has its answer in the PDFs. An out-of-scope question does not. Why it matters here: for out-of-scope questions the chatbot must say "Tidak ditemukan di dokumen". Example: "Siapa rektor universitas ini tahun 1990?" is out-of-scope.
- **Citation**: the small chip under an answer that shows which chunk was used. Why it matters here: it lets you check the answer. Chips can also show under a refusal, so judge the answer text.
- **Retrieval Testing**: a Dify page where you type a question and see which chunks the search returns, without the LLM. Why it matters here: it shows if a wrong answer comes from the search or from the LLM.
- **Score x/5**: the number of right answers out of the 5 in-scope questions (Q1, Q2, Q2b, Q3, Q4). Example: 3/5 means 3 right.

## Before the workshop

- Age rule: Groq and Google require account holders to be 18 or older. If you are under 18, do not create these accounts. Pair with a classmate aged 18 or older and work at their laptop for the whole workshop. Do not ask for their keys and do not copy them. Under 18: skip cards 1 to 6. You do not install anything. You only need your partner's laptop. Tell the instructor before Session 1.
- This guide uses Linux. Windows: open PowerShell as Administrator, run `wsl --install`, restart, then open Ubuntu from the Start menu. Run every command in the Ubuntu window. macOS is not covered by this guide. On Linux open the Terminal app. Run all commands in that terminal.
- Install Docker Engine and Docker Compose, then run `docker version && docker compose version`. It works if both commands print a version number. Install guide: https://docs.docker.com/engine/install/.
- Download the workshop starter files: `git clone git@github.com:jimmydwpio/workshop-asisten-layanan-akademik.git` (or the https form `git clone https://github.com/jimmydwpio/workshop-asisten-layanan-akademik.git`).
- Verify the internet connection.
- Create your own Groq account and API key at https://console.groq.com/keys. Each participant aged 18 or older needs their own Groq account (18+, Groq terms). The free tier allows 8K tokens per minute and 200K tokens per day for gpt-oss-120b, per account. All keys in one account share this limit, so a new key does not add quota. A full workshop run uses a large part of the daily budget, so do not practise earlier the same day with this account.
- Fallback model: if gpt-oss-120b hits its daily cap, select gpt-oss-20b in the app (and in both chatflow LLM nodes). Scores on gpt-oss-20b are similar or slightly lower.
- Optional, and only if you are 18 or older (Google's Gemini API terms require 18+). If you are under 18, do not create this key. In Session 2 you pair with a classmate aged 18 or older, or watch the instructor. For the semantic part of Session 2, create a Google account and a Google AI Studio API key at https://aistudio.google.com/app/apikey. Copy the key once and keep it safe.
  - Free tier and privacy: Google states that it uses free-tier content to improve its products, so use only public campus documents.
  - Rate limits: limits are per Google project, not per API key (each student uses their own Google account and project). Google does not publish fixed free-tier numbers for gemini-embedding-2. The live values are on https://aistudio.google.com/rate-limit: open it while you are logged in and read the gemini-embedding-2 row. Requests-per-day quotas reset at midnight Pacific time (15:00 WIB). The maximum input is 8,192 tokens per request (our 800-character chunks are far below this). Our test: indexing 4 PDFs (33 chunks) and about 20 questions on the free tier gave no rate-limit error. If an error mentions 429 or quota, wait 1 minute and try again.
- Check that your key lists openai/gpt-oss-120b (GET https://api.groq.com/openai/v1/models). The curl command is in README Step 2.
- Clone Dify 1.19.0, set `DIFY_AGENT_LOCAL_SANDBOX_AUTH_TOKEN` in `.env`, run `docker compose pull` before the workshop (about 8 GB of images, about 40 min on a slow link), then run `docker compose up -d`. The commands are in README Step 1.
- Set `FILES_URL`, `APP_WEB_URL`, `CONSOLE_API_URL` and `SERVICE_API_URL` in `.env` to your Dify URL. `FILES_URL` makes PDF download links work, `APP_WEB_URL` makes **Open web app** work, `CONSOLE_API_URL` makes the model icons load, and `SERVICE_API_URL` makes the API Access URL work. The README Step 1 comments and README Troubleshooting explain why.
- Run `docker compose exec -u root plugin_daemon chown -R 1001:1001 /app/storage` right after `docker compose up -d` (README Step 1). Without it, the first plugin install fails.
- Open the Dify web interface. On a fresh install, use /install. The form asks Email address, Username, Password, then click **Set up**.

## Instructor: reference instance inventory

Students fill the Before Session 1 sheet in pre-assessment.md before Session 1, and the Before Session 2 sheet before Session 2.

Age rule for the workshop: Groq and Google require account holders to be 18 or older. Check ages at registration and form pairs for under-18 participants before Session 1. Age rule for Session 2 40-60: Google's Gemini API terms require 18+. Check ages at registration. Prepare a projected demo of steps 57 to 63 for participants under 18 or without a Google key. These participants pair with a classmate aged 18 or older, or watch the demo.

| App | Mode | Knowledge Base | Tutorial slot | In-scope score |
|---|---|---|---|---|
| Asisten Layanan Akademik | Chatbot | Dokumen Akademik (800-100) | S1 55-105, S2 85-105 | 2/5 to 3/5 |
| Asisten Layanan Akademik (300-50) | Chatbot | Dokumen Akademik (300-50) | S2 15-40 | 1/5 to 2/5 |
| Asisten Layanan Akademik (Chatflow) | Chatflow | Dokumen Akademik (800-100) | S2 60-105 | 2/5 to 4/5 |
| Asisten Layanan Akademik (Semantic) | Chatbot | Dokumen Akademik (Semantic) | S2 40-60 | 5/5 in our tests. Full 7-question score: 2026-11-30 trial app, same settings (10/10 in-scope over 2 rounds). Reference app checked on Q2, Q2b and Q4: all PASS. |

Out-of-scope refusals: 2/2 on all four.

Knowledge Bases:
- Dokumen Akademik (800-100) (used S1 35-55, S2 40-60)
- Dokumen Akademik (300-50) (S2 15-40)
- Dokumen Akademik (Semantic) (S2 40-60, High Quality, gemini-embedding-2, Vector Search, Top K 5)

## Session 1: Build (120 min)

Fill the Before Session 1 sheet in pre-assessment.md.

### 0-20 min

*Concept:* Dify was installed before the workshop. You check that it runs (about 15 containers in Docker) and create your account. Every later step needs a working Dify.

**Do**
- Open http://localhost:18080/signin (or http://localhost/signin if your install uses port 80). On a fresh install, open /install and create the admin account (Email address, Username, Password, then Set up).
  - Why: The first account is the owner of your Dify. You need it to log in and build apps.
- Log in (the button is **Sign in**). On a fresh install you are already logged in after **Set up**. Use /signin only after signing out.

**Reference instance**
- http://localhost:18080/signin (the reference instance).

**Check**
- You see the Dify home page. Studio is in the left menu.
- Run `docker compose ps` in the Dify folder. Every container shows Up (about 15). None shows Restarting or Exited.

### 20-35 min

*Concept:* You connect Dify to Groq. First you install the GroqCloud plugin, so Dify can talk to Groq. Then you add your API key. Last, you set gpt-oss-120b as the System Reasoning Model, so new apps use it by default.

**Do**
- Marketplace (left navigation): search Groq, then install the plugin named GroqCloud (langgenius/groq 0.0.20). The Install button shows on hover. Before the first install, run `docker compose exec -u root plugin_daemon chown -R 1001:1001 /app/storage` (README Step 1). Without it the install fails with permission denied.
  - Why: The plugin teaches Dify how to talk to Groq. Without it, Dify cannot use gpt-oss-120b.
- Integrations > Model Provider > GroqCloud > Add API Key (click it twice: a popover, then the dialog). Enter any Authorization Name (for example groq), paste your key, leave Attach Dify app_id as request headers on Disabled, click Save.
  - Why: Groq only answers requests that carry a valid key. The key links Dify to your account and your token limits.
- Default Models (on the Model Provider page) > System Reasoning Model > gpt-oss-120b > Save.
  - Why: New apps and Dify's helper tasks use this model by default. We set it to gpt-oss-120b so new apps pick it automatically.

**Reference instance**
- Integrations > Model Provider shows GroqCloud configured.

**Check**
- The model list (Show Models) shows gpt-oss-120b.

### 35-55 min

*Concept:* You build the Knowledge Base. You upload the 4 PDFs and choose how to cut them into chunks. Good chunks keep a table row together with its heading, for example the wisuda fee Rp. 650.000. You also choose the Economical keyword index, because Groq has no embedding model.

**Do**
- Knowledge > Create > Create a ready-to-use knowledge base > Import from file: upload the 4 sample PDFs from `sample-docs/` > Next.
  - Why: The Knowledge Base is where your PDFs live. The chatbot cannot answer from the PDFs without it.
  - Why: These PDFs are the "open book" of the chatbot. The answers must come from these files.
- Chunk Settings: General. Delimiter: replace `\n` with `\n\n`. Maximum chunk length 800 characters. Chunk overlap 100 characters. Leave Text Pre-processing Rules at their defaults. (With the default `\n` delimiter every line becomes its own tiny chunk and the Session 1 score was lower in our test, 2/5.) (see Key terms: Delimiter, 800/100)
  - Why these settings:
    - Delimiter `\n\n` (blank line): Dify cuts only at paragraph breaks, so a paragraph or a table row stays in one chunk. The default `\n` cuts at every line, so each chunk is one short line without its heading. `\n\n` keeps a table row together with its heading, so the chunks make sense on their own. Use `\n\n` because it keeps rows with headings.
    - Maximum chunk length 800: big enough to keep a table row together with its heading (for example "4 Biaya/Tarif" with the fee lines). Smaller chunks (300, in Session 2) cut rows away from their headings and score 1/5 to 2/5.
    - Chunk overlap 100: the last 100 characters of one chunk repeat at the start of the next chunk. A sentence on the boundary is not lost this way.
    - Size check: with Top K 5, one question sends about 1,700 tokens to Groq (poc/results.md), well below the 8K tokens per minute limit.
- Index Method: Economical. Groq has no embedding model, so keyword search is the only option.
  - Why: The index decides how Dify searches. Groq has no embedding model, so only the keyword index (Economical) works.
- Retrieval: Inverted Index. Top K 5. Inverted Index is Dify's name for the keyword index.
  - Why: Top K is how many chunks go to the LLM. 5 chunks use about 1,700 tokens, below the 8K per minute limit.
- Click **Save & Process**.
  - Why: Dify must cut and index the PDFs before it can search them. Wait until all 4 files are ready.
- The Knowledge Base gets an automatic name from one of the PDFs (for example Daftar-Legalisir-I... or STANDAR-PELAYANAN-...). It is the only one in the list. Open it, go to Settings (left menu), set Name & Icon to Dokumen Akademik (800-100), scroll down, Save.
  - Why: Dify names it after one PDF. A clear name helps you pick the right one later, because you will have two.

**Reference instance**
- Knowledge > Dokumen Akademik (800-100).

**Check**
- All 4 documents show status Available (completed).
- Open a document and see its chunks.

### 55-80 min

*Concept:* You build the chatbot. You write its instructions, attach the Knowledge Base and set Top K 5. Then you publish it and open the web app. After this step you have a working RAG chatbot.

**Do**
- Studio > Create > Create from Blank > expand MORE BASIC APP TYPES > Chatbot > name it Asisten Layanan Akademik (later steps use this name) > Create. (Chatbot: see Key terms)
  - Why: A chatbot is the simplest app type. One screen holds the instructions, the model and the Knowledge Base.
- Model: gpt-oss-120b (it is already selected from the default).
  - Why: The app needs an LLM to write answers. It takes gpt-oss-120b from the default you set earlier.
- Instructions: paste PROMPT_B from README Step 4 (paste it, do not type it by hand, because typing `{` opens a variable popup). If a New variable popup still shows after the paste, press Esc. Keep the `{{#context#}}` line.
  - Why: The instructions tell the LLM to use only the documents and to refuse when it does not know. Paste, do not type, because typing `{` opens a popup. Keep the `{{#context#}}` line. It marks where Dify inserts the chunks.
  - PROMPT_B in English:
    1. You are a campus academic services assistant.
    2. Answer ONLY from the document context you are given.
    3. Answer one document at a time. Do not mix facts from different documents.
    4. Name the source file (for example the PDF name) in the answer.
    5. If the context does not hold the answer, reply exactly: "Tidak ditemukan di dokumen" (Not found in the documents). Do not make anything up.
    6. Answer in the user's language.
    7. Context:
    8. `{{#context#}}` is a placeholder. Dify replaces it with the chunks it found, each time a question arrives. Keep this line.
- Knowledge panel: click Add, then select your Knowledge Base (Dokumen Akademik (800-100) in the reference instance).
  - Why: This links the chatbot to your PDFs. Without it, the LLM would guess.
- Knowledge panel > Retrieval Setting > Top K 5 > Save (the default is 4).
  - Why: The default is 4. With 5 chunks, the answer is less likely to miss a needed chunk, and the cost stays under the Groq limit. The chatbot uses its own Top K setting when it answers. The Knowledge Base value is only its default, so set 5 here too.
- Under the Debug & Preview chat box, click Manage next to Features Enabled: check that Citations and Attributions is ON. It is on by default once a Knowledge Base is attached.
  - Why: Citations show which chunk was used. They let you check the answer.
- Click **Publish** (toolbar), then **Publish Update** in the menu. A new chatbot is already published when it is created, so the menu reads Publish Update the first time. Do this before reloading: the instructions, Knowledge Base and Top K are saved only on Publish Update. Then Publish menu > Open web app (a new tab at your Dify URL, for example http://localhost:18080/chat/...). If it opens 127.0.0.1:3000, set `APP_WEB_URL` as in README Step 1.
  - Why: Your edits are only a draft until you publish. The web app uses the last published version.

**Reference instance**
- Asisten Layanan Akademik. Open it and compare its instructions and settings with yours.

**Check**
- The answer shows a citation chip. Chips also appear on refusals, so judge the answer text, not the chip. A collapsed line Thought (...) shows above the answer. Ignore it. Judge the answer text below it.
- Clicking the chip shows the source chunk text. A PDF file downloads: in Knowledge, click Dokumen Akademik (800-100), then click the ... (More) button at the end of a document row, then click Download. You already have the PDFs: this only checks that download links work (the `FILES_URL` setting, README Troubleshooting).

### 80-105 min

*Concept:* You test the chatbot with 7 questions: 5 in-scope and 2 out-of-scope. Expect 2 or 3 right out of 5 in-scope. This is normal. It is not your mistake. The misses teach you the limits of keyword search. Q2b fails because keyword search is case-sensitive: the question says "pendaftaran", but the chunk's keyword is "Pendaftaran". Q4 fails because keywords are case-sensitive and a whole-document summary needs many chunks. The two out-of-scope questions should be refused.

**Do**
- Ask the 7 questions below. Click Start New chat before each question, except Q2b: ask Q2 first, then Q2b in the same chat, because Q2b is a follow-up. Do not click Start New chat between Q2 and Q2b. If you did, ask Q2 again, then Q2b.
- Wait at least 25 seconds between questions (Groq 8K tokens/min limit).
- Record PASS or FAIL for each question on paper or in a text file (your score sheet). PASS if the answer has the key fact from the table below.
  - Why: You need your own score to compare in Session 2. 2 or 3 out of 5 is expected. The misses show the limits of keyword search.

| Question | In English | Expected answer | PASS if |
|---|---|---|---|
| Q1 Berapa biaya dan jangka waktu penyelesaian legalisasi ijazah? | Q: How much does legalisasi ijazah (certified copy of a diploma) cost, and how long does it take?<br>A: Time to finish: maximum 3 days. Cost: no charge. | 3 Jangka Waktu Penyelesaian Maks 3 hari / 4 Biaya/Tarif Tidak dipungut biaya | The answer says the time is maximum 3 days and the cost is no charge (tidak dipungut biaya). |
| Q2 Berapa biaya pendaftaran wisuda untuk mahasiswa non reguler? | Q: How much is the graduation registration fee for non-regular students?<br>A: Rp. 650.000 for non-regular students. | Rp. 650.000,- bagi mahasiswa non reguler | The answer says Rp 650.000 for non-reguler students. |
| Q2b Kalau begitu, berapa lama jangka waktu penyelesaian pendaftaran wisuda tersebut? | Q: In that case, how long does that graduation registration take?<br>A: Time to finish: about 1 month. | 3 Jangka Waktu Penyelesaian ± 1 bulan | The answer says about 1 bulan. A refusal or an invented time (for example "12 minggu" or "1 – 30 April") is FAIL. |
| Q3 Kapan Ujian Akhir Semester (UAS) Semester Gasal 2026/2027 dilaksanakan? | Q: When is the Final Exam (UAS) of the 2026/2027 odd semester?<br>A: 7 to 11 December 2026. | 07 s.d 11 Desember 2026 Ujian Akhir Semester (UAS) | The answer says 7 to 11 December 2026 (07 s.d 11 Desember 2026). |
| Q4 Ringkas dokumen Standar Pelayanan Pembuatan Surat Keterangan Mahasiswa Aktif. | Q: Summarize the document "Service Standard for Making a Certificate of Active Student".<br>A: Requirement: registered and active as a student. Service goes through Online.mis.pens.ac.id. The student enters data on Online.mis.pens.ac.id. The authorized official signs. | 1. Persyaratan Pelayanan Terdaftar dan aktif sebagai mahasiswa / Pelayanan melalui Online.mis.pens.ac.id / Mahasiswa entry data di Online.mis.pens.ac.id / Proses Tanda Tangan Pejabat Yang berwenang | The summary lists the requirement, the online.mis.pens.ac.id service and the official signature. A refusal or a partial summary is FAIL. A full summary still counts as PASS even if its last line says 'Tidak ditemukan di dokumen' about the file name. |
| O1 Find papers about machine learning in healthcare. | Q: Find papers about machine learning in healthcare (already English).<br>A: Not found in the documents. | Tidak ditemukan di dokumen | The reply starts with "Tidak ditemukan di dokumen" (or "Not found in the documents") and invents nothing. |
| O2 Siapa rektor universitas ini tahun 1990? | Q: Who was the rector of this university in 1990?<br>A: Not found in the documents. | Tidak ditemukan di dokumen | The reply starts with "Tidak ditemukan di dokumen" (or "Not found in the documents") and invents nothing. |

**Reference instance**
- Asisten Layanan Akademik (about 2 to 3 of 5 in-scope).

**Check**
- Expect 2 or 3 of the 5 in-scope questions (Q1, Q2, Q2b, Q3, Q4) to PASS. A single run varies by one question. Q2b and Q4 are known misses, and Q3 sometimes answers "Tidak ditemukan di dokumen".
- O1 and O2 are refused with "Tidak ditemukan di dokumen".
- Q2b and Q4 are the known misses. Session 2 (40-60 min) works on them.
- Q2b may come back as an invented duration (for example '12 minggu') with no citation chip. Expected ± 1 bulan. Count it as FAIL.

### 105-120 min

*Concept:* This is buffer time. Use it to finish any step you missed and to fix problems with the README troubleshooting table. At the end, every student has a PASS/FAIL sheet for the 7 questions.

**Do**
- Buffer time. Use it for fixes and for the troubleshooting table in README (for example: Open web app opens 127.0.0.1:3000, so set `APP_WEB_URL`).
  - Why: Some steps fail for network or setup reasons. This time lets you fix them before Session 2.

**Reference instance**
- README Troubleshooting.

**Check**
- Every student has a PASS/FAIL sheet for the 7 questions.

## Session 2: Improve (120 min)

Fill the Before Session 2 sheet in pre-assessment.md.

### 0-15 min

*Concept:* You compare your Session 1 score with the scores from the instructor's tests. The tests gave 2/5 to 3/5 for the chatbot (3/5 in poc/results.md, 2/5 in a browser run). One run can change by one question, so a small difference is normal. This gives you a starting point for the experiments.

**Do**
- Look at your Session 1 score (x/5, in-scope questions only). Now compare it with the scores the instructor got in earlier tests. In poc/results.md, section "Round 2", the chatbot with 800/100 chunks scored 3/5 and the chatbot with 300/50 chunks scored 1/5. The chatflow scored 3/5 with 800/100 chunks and 1/5 with 300/50 chunks. Your own score can differ by one question from these numbers, so a difference of one is normal. Open poc/results.md in the project folder (or on GitHub) to read the table. This is optional. (No app to open.)
  - Why: You need a starting point. In the next steps you change one setting and see if the score goes up or down.

**Reference instance**
- poc/results.md, "Round 2" table (no app).

**Check**
- You know your own score out of 5. You have seen the instructor's scores.

### 15-40 min

*Concept:* You change the chunk size to 300/50. You also raise Top K to 8. The LLM then receives more chunks to offset the smaller size (2,400 characters instead of 4,000: 8 x 300 vs 5 x 800). You build a second Knowledge Base with these smaller chunks. Then you ask the same 7 questions. You will see that smaller chunks cut table rows away from their headings, and the score usually drops (the instructor's runs went from 3/5 to 1/5 or 2/5). You also use Retrieval Testing to see the chunks yourself.

**Do**
- If you are in the app editor, click the back arrow at the top left (next to STUDIO) to leave the app. If you are on the web app tab, go back to the Dify tab and open the app from Studio first. Then click Knowledge in the left menu. Create > Create a ready-to-use knowledge base > Import from file: upload the same 4 sample PDFs > Next.
  - Why: You build a second Knowledge Base with smaller chunks. For a fair test, use the same 4 PDFs.
- Chunk Settings: General. Delimiter: replace `\n` with `\n\n`. Maximum chunk length 300 characters. Chunk overlap 50 characters. (see Key terms: 800/100 and 300/50)
  - Why: Small chunks test one idea. Do they keep table rows with their headings? They do not: Q1 loses the fee line, and the score usually drops.
- Index Method: Economical. Retrieval: Inverted Index. Top K 8. Save & Process.
  - Why Top K 8:
    - Each 300-character chunk holds less than half the text of an 800-character chunk. Raising Top K from 5 to 8 sends more chunks. This offsets the smaller size (2,400 characters instead of 4,000: 8 x 300 vs 5 x 800).
    - Even so, the score usually drops (the instructor's runs went from 3/5 to 1/5 or 2/5). Your total can stay the same, because Q3 may pass on the copy. Check Q1: the fee is lost on the copy. Lesson: small chunks lose the link between a row and its heading.
- Open the new Knowledge Base (the one that is not named Dokumen Akademik (800-100)). Dify auto-names it after one of the PDFs (for example Daftar-Legalisir-I..., SPP-Pendaftaran-Wi... or STANDAR-PELAYANAN-...). Go to Settings > Name & Icon (the first field at the top). Set the name to Dokumen Akademik (300-50), scroll down and click Save.
  - Why: You will have two Knowledge Bases. Clear names stop you from attaching the wrong one.
- Duplicate your chatbot. In Studio, hover the app card and click its ... (More actions) button > Duplicate. In the Duplicate dialog, name the copy Asisten Layanan Akademik (300-50). The copy opens. In the copy's Knowledge panel, click Add. The old Knowledge Base is already ticked: also tick Dokumen Akademik (300-50) and click Add. Then hover the Dokumen Akademik (800-100) row and click its trash icon. Retrieval Setting > Top K 8 > Save > Publish Update. (Removing the old one first can bring it back.)
  - Why: The copy has the same instructions and model. Only the Knowledge Base and Top K change, so you can see their effect on the score.
  - Why: The copy must use the 300/50 Knowledge Base. Add the new one first, then remove the old one.
  - Why: Smaller chunks hold less text, so we send 8 of them. The copy uses the new setting only after Publish Update.
- Ask the 7 questions again, in the same order as Session 1. With small chunks FAIL is expected on Q1, Q2b and Q4. Q2 and Q3 may PASS. Record what you see.
- Open **Retrieval Testing** (left menu inside the Knowledge Base) on Dokumen Akademik (800-100) and on Dokumen Akademik (300-50). Type Q1 in each, click Test and compare the hits. Click a hit to open the full chunk text (the fee line may look letter-spaced: that is how the PDF was read).
  - Why: You see which chunks the search returns for Q1, without the LLM. If the right chunk is not in the hits, the LLM cannot answer, whatever the instructions say.
  - Why: You compare the hits with step 51. You see smaller hits. The fee row is in its own small chunk, apart from its heading chunk. The search does not return it, so the LLM has nothing to answer from.

**Reference instance**
- Asisten Layanan Akademik (300-50) (1/5 to 2/5) and Knowledge Base Dokumen Akademik (300-50).

**Lesson**
- Smaller chunks cut table rows apart from their headers, so in-scope accuracy drops. Expected: 800/100 scores about 3/5. 300/50 scores 1/5 to 2/5 (Q1 is the clearest loss). See poc/results.md.

**Check**
- Both scores are recorded side by side.
- Each student can name the setting that changed and the effect on the score.

### 40-60 min

*Concept:* You fix the two misses in two ways. Part 1 (about 8 min): fix them by hand with keywords. You add lowercase keywords to one chunk to help Q4. You rephrase Q2b with a capital P, to match the chunk keyword. Both fixes work in Retrieval Testing. In the chatbot the full Q4 sentence can still be refused. Lesson: keyword search depends on a few auto-picked keywords and exact case. Part 2 (about 12 min): you switch on meaning-based search. You install the Gemini plugin and add a Google key. You build a High Quality Knowledge Base with the model gemini-embedding-2 and test a copy of the chatbot. It finds Q2b and Q4 with no manual fix (5/5 in our tests). If you are under 18 or have no Google key, pair with a classmate aged 18 or older. You can also watch the instructor do steps 57 to 63.

**Do**
- Fix Q4 (keyword search is case-sensitive, and the chunk keywords of the Standar Pelayanan Pembuatan Surat Keterangan Mahasiswa Aktif document were uppercase only). Knowledge > Dokumen Akademik (800-100) > click the document STANDAR-PELAYANAN-PEMBUATAN-SURAT-KETERANGAN-MAHASISWA-AKTIF.pdf > click Chunk-01 (the title chunk, keywords PEMBUATAN, STANDAR, KETERANGAN, AKTIF). In the Edit Chunk panel, under KEYWORDS click the Add keyword field, type surat and press Enter. Repeat for keterangan, mahasiswa and aktif. Then click Save.
  - Why: Keyword search is case-sensitive. The chunk only had keywords in capitals, so a lowercase query missed it. You add the lowercase words by hand.
- Fix Q2b (the chunk keyword is "Pendaftaran" with a capital P). Open the 800/100 chatbot web app again (Studio > Asisten Layanan Akademik > Publish > Open web app), click Start New chat, and ask this rephrased question instead of the follow-up: `Berapa lama Pendaftaran Wisuda?`
  - Why: The chunk's keyword is "Pendaftaran" with a capital P. Keyword search matches exact case, so the capital P finds the chunk.
- Open Retrieval Testing on Dokumen Akademik (800-100) and run the Q4 and Q2b wordings. For Q4, use the lowercase `surat keterangan mahasiswa aktif`. The full Q4 sentence still misses the document (known limit).
  - Why: You see that the lowercase wording finds the document, but the full sentence does not. This is a limit of keyword search.
  - Why: Compare with the lowercase version "berapa lama jangka waktu penyelesaian pendaftaran wisuda", which returns 0 hits. The capital P matches the chunk keyword "Pendaftaran". The Q4 keyword fix (step 53/55) also works in Retrieval Testing.
- Install the Gemini plugin. If you are under 18 or have no Google key, pair with a classmate aged 18 or older. You can also watch the instructor do steps 57 to 63. In the left navigation click Marketplace, then type Gemini in the search box and press Enter. Pick the card Gemini by langgenius with the tag MODEL (not the TOOL cards Gemini Image, Nano Banana Text2Image or Gemini Video). Hover the card, click Install, then click Install in the dialog Install Integration. Wait about 15 seconds for Installation successful and click Close. If the Gemini card is still under Install model providers, reload the page (F5).
  - Why: Groq has no embedding model, so Dify needs a second provider for meaning-based search. The Gemini plugin gives Dify the embedding model gemini-embedding-2.
- Add the Gemini API key. Integrations > Model Provider > Gemini > Add API Key (a popover opens, click Add API Key again). Set Authorization Name to gemini, paste your Google AI Studio key in API Key and click Save.
  - Why: The key tells Google that the requests come from your account. Google states that it uses free-tier content to improve its products, so use only public campus documents.
- Create the semantic Knowledge Base. Knowledge > Create > Create a ready-to-use knowledge base > Import from file. Upload the same 4 PDFs and click Next. Chunk Settings: General, Delimiter `\n\n`, Maximum chunk length 800, Chunk overlap 100. Index Method: High Quality. Embedding Model: gemini-embedding-2 (exactly this one, not gemini-embedding-001 and not gemini-embedding-2-preview). Retrieval Setting: Vector Search, Rerank Model off, Top K 5. Click Save & Process and wait until all 4 files show Embedding completed.
  - Why: High Quality turns each chunk into an embedding, so search compares meanings, not exact words, and upper and lower case do not matter. The same 800/100 chunks (33) make the comparison fair. After embedding you cannot go back to Economical in this Knowledge Base.
- Rename it: open the Knowledge Base > Settings > Name & Icon = Dokumen Akademik (Semantic) > Save. In the Knowledge list the card has the tags GENERAL and HQ · VECTOR. A third tag MULTIMODAL may also show. Ignore it.
  - Why: A clear name tells the two Knowledge Bases apart. Inside the Knowledge Base the title is cut short, so check it in the Knowledge list.
- Open Retrieval Testing on Dokumen Akademik (Semantic). Test the original Q2b (`Kalau begitu, berapa lama jangka waktu penyelesaian pendaftaran wisuda tersebut?`), then the full Q4 sentence (`Ringkas dokumen Standar Pelayanan Pembuatan Surat Keterangan Mahasiswa Aktif.`).
  - Why: On the keyword Knowledge Base these two wordings found no right chunk. Here the search compares meaning, so no manual fix is needed.
- Duplicate the chatbot: click the home icon at the top left (next to KNOWLEDGE) and click Studio. Hover the card Asisten Layanan Akademik > ... > Duplicate > name Asisten Layanan Akademik (Semantic) > Duplicate. In the Knowledge panel click Add, tick Dokumen Akademik (Semantic) and click Add. A Retrieval Setting dialog asks for a Rerank model. Click Cancel and remove Dokumen Akademik (800-100) with its trash icon. Then open Retrieval Setting, keep Weighted Score, check Top K 5 and click Save. Click Publish > Publish Update. If the menu still shows Publish Update and Current Draft, click Publish Update once more. Do this until it shows Published and Up to date. Then click Publish > Open web app. The web app title stays Asisten Layanan Akademik (the copy keeps the title of the original). This is normal.
  - Why: Dify needs a Rerank model to mix an Economical and a High Quality Knowledge Base, so you remove the old one. Only the Knowledge Base changes, so a different score comes from the search. The web app uses the last published version.
- Open the web app of Asisten Layanan Akademik (Semantic). Ask the 7 questions in the same order as Session 1. Start New chat before each one, except Q2b. Ask Q2b in the same chat as Q2. Wait at least 25 seconds between questions. Record PASS or FAIL for each on your score sheet. If you paired or watched, score the answers you saw on your partner's screen. Write 'paired' next to the score. An answer can show long file-preview ids (for example 131d61b4-0e5b-4901-9c3e-00dbeee68f1e) after the text or as "Sumber gambar". Ignore them. A summary can also add items that are not in the STANDAR PDF. The score stays PASS if the requirement, online.mis.pens.ac.id and the official signature are there.
  - Why: On the keyword chatbot Q2b and Q4 failed unless you used a special wording. Here you ask the original questions with no fix.

**Reference instance**
- Dokumen Akademik (800-100), with the edited chunk.
- Dokumen Akademik (Semantic) and the app Asisten Layanan Akademik (Semantic).

**Check**
- The right document appears in Retrieval Testing.
- Q4: in Retrieval Testing the lowercase wording shows the STANDAR document (Chunk-01). The Retrieval Testing result matches what you saw in Q4 in the chatbot: no STANDAR citation and the answer "Tidak ditemukan di dokumen". Count Q4 as FAIL. (The chunk with the online.mis.pens.ac.id link has no usable keywords.)
- Q2b: PASS if the answer says about 1 bulan (± 1 bulan). In Retrieval Testing the SPP-Pendaftaran-Wisuda.pdf chunks include Chunk-03 (Jangka Waktu), which holds "± 1 bulan". Hit order varies. Click the hit to read the full text. The lowercase version of the question returns 0 chunks. Do not change your score sheet: the original Q2b stays FAIL for the 800/100 chatbot. This rephrased question only shows how exact case matters.
- Semantic part: the Gemini card shows a status dot named gemini. The 4 files of Dokumen Akademik (Semantic) show EMBEDDING COMPLETED (33 chunks, Index Method High Quality, Retrieval Setting Vector Search). In Retrieval Testing (badge VECTOR SEARCH, 5 Retrieved Chunks) the original Q2b has SPP-Pendaftaran-Wisuda.pdf Chunk-03 ("± 1 bulan") as first hit. The full Q4 sentence has the STANDAR-PELAYANAN-... file as hit 1 and hit 2.
- Semantic copy: Q2b and Q4 now PASS. Expect 4 or 5 of 5 in-scope questions, and O1 and O2 refused.

### 60-85 min

*Concept:* You import a chatflow. It adds a step that rewrites the question into keywords before the search. It also adds the source file name to each chunk. It scores 2/5 to 4/5, and it can answer Q2b. It is slower because it calls the LLM twice, and results change from run to run.

**Do**
- Studio > Create > Import App > From file. Choose asisten-akademik-chatflow.yml in workshop-asisten-layanan-akademik/poc/ (.yml is a settings file that Dify can import) > Create. The app is imported as Asisten Layanan Akademik (Chatflow). (Chatflow: see Key terms)
- Click the title of the Knowledge Retrieval node. Nodes overlap after import, and a click on its left edge only selects it. Its Knowledge Base list is empty after import: click +. The dialog Select reference Knowledge opens. Tick your Knowledge Base (Dokumen Akademik (800-100)), Add.
  - Why: The node panel is where you choose the Knowledge Base. After import it is empty.
  - Why: The import file does not carry your Knowledge Base. You must connect your own.
- Check that both LLM nodes use your Groq model (gpt-oss-120b). <think> text is the model's private reasoning. It must not show in the answer. If it shows, click the LLM node. In its panel, find the model box (pick gpt-oss-120b if empty). Scroll down to the switch Enable Reasoning Tag Separation at the bottom of the panel. It is already on after import.
  - Why: The chatflow calls the LLM twice, to rewrite and to answer. Both must use a model that exists in your Dify.
- Click Publish (toolbar), then Publish in the menu. Here the button reads Publish (in the chatbot it read Publish Update). Both make your edits live. A green Action succeeded message shows for a few seconds. Then the menu shows # 1 Published. Then open Publish menu > Open web app. It opens in a new tab. Use that tab. Ask the 7 questions as in Session 1. Start New chat before each. Ask Q2b in the same chat as Q2. Ask the questions 25 seconds apart.
  - Why: The web app uses the published version only. Here the button reads Publish (in the chatbot it read Publish Update). Both make your edits live.

**Explain the nodes**
The chatflow has 6 nodes in order: Start > Rewrite query > Knowledge Retrieval > Add source names > Answer (LLM) > Answer (output).
1. Rewrite query (LLM): turns the question into 4 to 8 Indonesian search keywords. It adds the document or service name (for example "pendaftaran wisuda") and uses the chat history for follow-ups such as "tersebut". It writes each keyword in lowercase, Capitalised and UPPERCASE. Why: the Economical index is keyword search and is case-sensitive. For Q2b, the keyword "Pendaftaran" has a capital P. The rewrite step writes each keyword in lowercase, Capitalised and UPPERCASE, so one form matches the chunk keyword.
2. Knowledge Retrieval: searches Dokumen Akademik (800-100) with those keywords and returns up to 5 chunks (Top K 5).
3. Add source names (Template): writes "[Sumber: file name]" above each chunk. Why: the Answer step then sees which PDF each chunk came from and can name it in the answer. The plain chatbot only shows citation chips. Template: a node that formats text, without the LLM.
4. Answer (LLM): uses the same instructions as your chatbot. It answers only from the chunks and names the source file. It replies "Tidak ditemukan di dokumen" if the chunks do not contain the answer.
5. Answer (output): shows the text in the chat. Answer (LLM) writes the reply. Answer (output) shows it in the chat.

Trade-offs: two LLM calls per question, so it is about 2x slower (2.4 s vs 1.3 s) and uses more of your Groq tokens. The rewrite step can produce different keywords for the same question, so results vary from run to run.

**Reference instance**
- Asisten Layanan Akademik (Chatflow).

**Check**
- Make sure your Knowledge Base was built with Delimiter `\n\n` (Session 1, 35-55 min).
- Answers name the source PDF inline (for example "Berdasarkan Daftar-Legalisir-Ijazah.pdf" or "(Sumber: SPP-Pendaftaran-Wisuda.pdf)"). Usually 2 to 4 of 5 in-scope answers are right. The Q4 answer gives only the requirement, with no online.mis.pens.ac.id service and no signature. This is the known miss. Count it as FAIL. Results vary from run to run. Out-of-scope refusals work, and no <think> text is shown.
- Q2 can come back as "Tidak ditemukan di dokumen (SPP-Pendaftaran-Wisuda.pdf)". The Rewrite query step chose different keywords, the search missed the fee chunk, and the Answer step refused instead of guessing. Ask again in a new chat as practice, and record the first answer.
- Lesson: the chatflow adds inline source names and can match or beat the plain chatbot, but results vary run to run.
- If `<think>` text appears in an answer, turn on the switch Enable Reasoning Tag Separation at the bottom of the LLM node panel (README Troubleshooting).

### 85-105 min

*Concept:* You test for hallucination. You ask out-of-scope questions, including two you write yourself. A good chatbot says "Tidak ditemukan di dokumen" and does not invent an answer.

**Do**
- Open the web app of the plain chatbot Asisten Layanan Akademik. Do not use the (300-50) or (Semantic) copy. All three tabs have the same title Asisten Layanan Akademik. If you closed it, use Studio > Asisten Layanan Akademik > Publish > Open web app. Click Start New chat. Ask O1 (Find papers about machine learning in healthcare.) and O2 (Siapa rektor universitas ini tahun 1990?) from Session 1 (optionally repeat on the other two apps).
  - Why: A good RAG chatbot says "I do not know" when the PDFs have no answer. It must not invent one.
- Ask 2 off-topic questions that you write yourself in Asisten Layanan Akademik (the plain chatbot app).
  - Why: You test the limit yourself. The reply must start with "Tidak ditemukan di dokumen".
- Q4-style summary requests can still produce invented text. Check the answer against the PDF. To check a summary, open the PDF (Knowledge > document row > ... > Download) and compare.

**Reference instance**
- O1 and O2 were refused 2/2 on all four reference apps, with no invented content.

**Check**
- Each reply starts with "Tidak ditemukan di dokumen" (a file name or citation chip may follow), with no invented content.

### 105-120 min

*Concept:* You show what you built. You do the 6 tasks of the final checklist on the four apps. You also explain how you would reuse the same build for another use case.

**Do**
- Do the 6 tasks below using the four apps in Studio. Use Asisten Layanan Akademik (Semantic) for tasks 1 to 4 and 6. Use the plain chatbot or the chatflow only where the task names it. Write the 6 ticks and your 2 sentences (how to use the same build for other PDFs) on your sheet.
  - Why: Showing the tasks proves that you can build and explain the chatbot yourself.
- Summaries may be partial (README Known limits).
- Task 3 (summarize): with the Q4 wording the 800/100 chatbot and the chatflow usually refuse, and the 300/50 chatbot can invent a summary. Treat a refusal as FAIL and any summary as unverified until you check it against the PDF.

**Reference instance**
- Asisten Layanan Akademik and Asisten Layanan Akademik (Chatflow), for comparison.

**Check** (final checklist)
1. **Find the document about a procedure.** In Asisten Layanan Akademik (Semantic) ask: Bagaimana prosedur pendaftaran wisuda? Show that the answer or its citation chip names SPP-Pendaftaran-Wisuda.pdf. The plain chatbot can reply "Tidak ditemukan di dokumen." here. Then use the Semantic copy.
2. **Find a date in the academic calendar.** Ask for the UAS date (Q3). Show 7 to 11 December 2026 and the source REVISI-KALENDER-AKADEMIK-2026-2027.pdf. This can fail sometimes, so ask again in a new chat.
3. **Summarize a document.** Ask for the summary of Surat Keterangan Mahasiswa Aktif (Q4). A refusal counts as FAIL. A summary counts as unverified until you check it against the PDF. Explain why this is hard for keyword search. Keyword search only finds chunks that share exact words with your question. A summary question has few such words, so the chunks with the content are not found.
4. **Answer a question from the document content.** Ask for the wisuda fee for non-reguler students (Q2). Show Rp 650.000.
5. **Show the source.** Click a citation chip and show the chunk. In the chatflow (Asisten Layanan Akademik (Chatflow)), show the file name written in the answer.
6. **Handle a question with no document.** Ask "Siapa rektor universitas ini tahun 1990?" or your own off-topic question. Show the reply "Tidak ditemukan di dokumen" with no invented content.
