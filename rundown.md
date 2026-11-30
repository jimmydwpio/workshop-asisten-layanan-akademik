# **Workshop Rundown: Build Your Own AI Chatbot**

**Project:** Asisten Layanan Akademik (Academic Services Assistant) AI Chatbot\
**Platform:** Dify Community Edition 1.19.0 + Groq API (openai/gpt-oss-120b) + Docker Compose\
**Duration:** 2 sessions × 2 hours\
**Method:** 100% hands-on, guided implementation\
**Target:** University students, beginners welcome. 18+ (Groq and Google terms); under-18 participants pair with an 18+ classmate\
**Status:** Verified: POC on 2026-11-15, TUTORIAL.md followed in a browser three times (2026-11-16), then a blind rerun on a fresh install (2026-11-20, walkthrough-5: 0 blockers, fixes applied). See README.md and poc/verify/.

## **1. Workshop goals**

By end of workshop, participants can independently develop chatbot using Dify and external LLM API.

Participants will learn to:

1. Build chatbot without writing application code.
2. Configure LLM using Groq API.
3. Create Knowledge Base from academic documents.
4. Implement RAG for document-grounded answers.
5. Search campus academic documents (procedures, fees, calendars, regulations) by keyword.
6. Display relevant sources in chatbot answers.
7. Test chatbot accuracy and improve retrieval quality.
8. Run the chatbot locally using Docker Compose (installed before the workshop).

## **2. Final project: Asisten Layanan Akademik**

[New Generative AI-Powered AI Research Assistant | Run Run Shaw Library - City University of Hong Kong](https://images.openai.com/static-rsc-4/hSd-_TEp6PdY4NJd7CIGrcw3Za4zGcS0dUmV2x2V8BRAhJzlqt5qzL9LxaBmNM481srAVyF8B-tlL4KKYDREVs4Nd_kAXGeHykyCqyGtWlRdx8cqpPvm_JxfxbUOncQkRG-WQI6TUHCzqJ2JRaBC_qxODyl3fP3pFsH9PHdxsK4?purpose=inline)

[如何查詢、使用電子書？  - 國立中山大學-圖書與資訊處](https://images.openai.com/static-rsc-4/Apoh8i498XiCp61qqWgdS8_1vS6fL4vG9CfZWt8_5Y8hR72jawljdYFQbd_zPT2ZdmZRAKM4mK-ZC_ttOHDMIN7fdhM3As0x3XZGjmPBJGcJsHefpG-S1dRAOjXGNODcJidgCrFNgYDJ_zZI_o6NmVypePsJDKepF6BkR8Wn1Tg?purpose=inline)

[Central Library | MUNI FSS](https://images.openai.com/static-rsc-4/LGyDHWzUGjbbC4-IQnuGkW2IUGB7N-g7U_ptNKFLuqORb2eKW5SZhwaT6q2ql68MRae1Q3jPASxIisBORZ7xFj_Huf-NmrZDRRX_zeObJNsVCrCdsYSFTCGEqRaXwvDnFo4vgHdXUopM6FjB_o-B5AziUHDEDe4wwc-YQqJ_Emk?purpose=inline)

**Problem:** Students struggle to find answers about academic procedures, fees, and schedules spread across many PDF documents.

**Solution:** AI chatbot that searches indexed campus academic documents and answers questions using their content, with source references.

### **Example user queries**

- "Berapa biaya dan jangka waktu penyelesaian legalisasi ijazah?"
- "Berapa biaya pendaftaran wisuda untuk mahasiswa non reguler?"
- "Kapan Ujian Akhir Semester (UAS) Semester Gasal 2026/2027 dilaksanakan?"
- "Ringkas dokumen Standar Pelayanan Pembuatan Surat Keterangan Mahasiswa Aktif."
- "Find papers about machine learning in healthcare." (out of scope, must be refused)

### **Adaptation example: Digital Library**

Same build, different PDFs. Replace the corpus with papers, theses, and e-books to get a Digital Library chatbot. Example queries: "Find papers about machine learning in healthcare.", "Show theses about Internet of Things.", "Summarize research objectives from this paper." poc/e2e.py is the first POC script, and it uses older settings. To measure a new corpus, ask the 7-question sheet again in the browser and record PASS or FAIL for each question.

### **Required chatbot features**

- Keyword document search in Session 1 (Groq has no embedding model)
- Meaning-based (semantic) search with Gemini embeddings in Session 2 (demonstrated; Google key, 18+ only)
- Academic document Q&A
- Document summarization (key points, may be partial)
- Source references
- Follow-up questions (restate the topic for best results)
- Answers grounded in retrieved documents

**Corpus note:** POC was tested with 4 Indonesian campus academic service PDFs (sample-docs/). Add more campus documents (regulations, guides, calendars) for the workshop, or switch to academic papers for the Digital Library adaptation and re-ask the 7-question sheet in the browser (poc/e2e.py is the first POC script with older settings, so do not use it for this).

## **3. Session 1: Build Asisten Layanan Akademik**

120 minutes

**Goal:** Working chatbot connected to Groq and Dify Knowledge Base.

| Time        | Activity                                  |
| ----------- | ----------------------------------------- |
| 0–20 min | Verify pre-pulled Dify stack is running, log in |
| 20–35 min | Install Groq plugin, add API key, set model openai/gpt-oss-120b |
| 35–55 min | Create Knowledge Base, upload PDFs (Economical index, delimiter `\n\n`, chunk 800, overlap 100, Top K 5) |
| 55–80 min | Create chatbot, add instructions, attach Knowledge Base, enable citations |
| 80–105 min | Test with question sheet, record PASS/FAIL |
| 105–120 min | Buffer and troubleshooting |

**Session 1 deliverable:**

Working chatbot that answers questions using uploaded academic documents.

## **4. Session 2: Improve and Deploy Chatbot**

120 minutes

**Goal:** More reliable chatbot with source references and tested behavior.

| Time        | Activity                                                |
| ----------- | ------------------------------------------------------- |
| 0–15 min | Review Session 1 scores |
| 15–40 min | Retrieval experiment: change chunk size and Top K, re-test, compare scores |
| 40–60 min | Fix misses: edit chunk keywords and rephrase questions with exact document terms (about 8 min), then switch to meaning-based search with Gemini embeddings (about 12 min) |
| 60–85 min | Import tested Chatflow (query rewrite + inline source file names), compare answers |
| 85–105 min | Hallucination test: out-of-scope questions must be refused |
| 105–120 min | Final challenge and demo |

**Session 2 deliverable:**

Completed Asisten Layanan Akademik chatbot with source-grounded answers.

## **5. Technical architecture**

**Student**

Natural-language questions

**Dify Chatbot**

Prompt · Conversation · Workflow

**Knowledge Base**

Campus academic PDFs · RAG · Keyword index (Economical)

**Groq API**

LLM · Answer generation

**Grounded answer + source references**

Relevant academic documents returned to student

All Dify services run locally through Docker Compose. Groq provides external model inference.

Groq provides the LLM only. It has no embedding model, so Session 2 adds Google Gemini embeddings (gemini-embedding-2) for semantic (vector) search.

## **6. Participant hardware requirements**

**Updated device constraint:**

- CPU: 4 cores
- RAM: 4 GB
- Free storage: 20 GB
- Docker Engine + Docker Compose
- Internet connection
- Modern web browser
- Groq API key (account holder 18+)
- Google AI Studio API key (optional, 18+ only; Session 2, semantic search)
- Measured: Dify stack uses ~1.65 GB RAM settled, ~2.8 GB at startup.
- Download: ~8 GB of Docker images (took ~40 min in POC). Pull before the workshop.

**Platform caveat:**

- Linux native Docker Engine: preferred.
- Windows/macOS with 4 GB RAM: not recommended; Docker Desktop has higher host-memory requirements.
- Dify's 4 GB RAM requirement is minimum, not comfortable headroom.

Use one pre-tested Dify Compose configuration. Avoid building Docker images during workshop.

## **7. Pre-workshop preparation**

### **Instructor preparation**

- Prepare tested Dify Docker Compose configuration.
- Verify installation on 4-core / 4-GB Linux device.
- Prepare Groq API setup instructions.
- Check ages at registration. Form pairs for under-18 participants before Session 1.
- Prepare sample academic PDFs.
- Prepare sample theses and electronic documents.
- Prepare expected chatbot questions and answers.
- Prepare participant troubleshooting guide.
- Test Knowledge Base indexing and retrieval.
- Verify source references appear in chatbot responses.
- Distribute starter kit: README.md, poc/asisten-akademik-chatflow.yml, question sheet with expected answers.

### **Participant preparation**

- Install Docker Engine and Docker Compose.
- Verify Docker daemon works.
- Download workshop starter files.
- Create your own Groq account (18+) and API key, and check it lists openai/gpt-oss-120b (GET https://api.groq.com/openai/v1/models). Each participant needs their own Groq account: limits (8K tokens/min, 200K tokens/day for gpt-oss-120b) are per account, shared by all its keys.
- Verify internet connection.
- The Google AI Studio API key is optional and only for participants aged 18 or older (Google's Gemini API terms require 18+). Participants under 18 do not create a key: they pair with a classmate aged 18 or older, or watch the instructor demonstrate steps 57 to 63. Check ages at registration. For the semantic part of Session 2, create a Google account and a Google AI Studio API key at https://aistudio.google.com/app/apikey. Google states that free-tier content is used to improve its products, so use only public campus documents. Limits are per Google project, not per key (live values: https://aistudio.google.com/rate-limit).
- Clone Dify 1.19.0, set DIFY_AGENT_LOCAL_SANDBOX_AUTH_TOKEN, FILES_URL, APP_WEB_URL, CONSOLE_API_URL and SERVICE_API_URL in .env, run docker compose pull and docker compose up -d, then run the plugin_daemon chown (see README.md Step 1).
- Open Dify web interface.

## **8. Workshop scope boundaries**

**Must implement**

- Dify chatbot
- Groq LLM integration
- Knowledge Base
- PDF ingestion
- RAG retrieval (keyword index in Session 1, semantic index in Session 2)
- Source references
- Chatbot testing

**Demonstrated in Session 2 (Google key, 18+ only)**

- Semantic search with Gemini embeddings (steps 57 to 63)

**Optional extension**

- Structured metadata filters: author, year, faculty, document type.
- External digital library catalog API.
- Image-based document understanding using vision-capable model.
- Authentication and role-based access.
- Cloud deployment.

Keep external catalog API and advanced auth outside core 4-hour implementation. They add complexity and risk reducing time for core chatbot development.

## **9. Final assessment**

Participants demonstrate chatbot using these tasks:

1. Find the document about a specified academic procedure (e.g. wisuda registration).
2. Find a date or deadline in the academic calendar.
3. Summarize retrieved document (key points).
4. Answer question using document content.
5. Show source references.
6. Handle question with no relevant documents without inventing answers.

Success criteria

Every participant has working local chatbot, indexed academic documents, and can explain how to adapt same implementation to another use case (e.g. a Digital Library chatbot over papers and theses).

**Confidence:** 0.8 (POC passed: RAG 3/5 vs no-RAG 0/5, out-of-scope refused 2/2, citations present. Browser click path tested on fresh installs (walkthroughs 1 to 3 and 5); in-scope scores vary by about one question per run (plain chatbot 2/5 to 3/5). Open: academic paper corpus not tested).

**Key caveats:** Groq's Services Agreement requires users to be 18 or older, so under-18 participants use an 18+ classmate's account. Google's Gemini API terms require users to be 18 or older, with no school exception, so only participants aged 18+ create a Google key. Keyword-only retrieval (Session 1) is weak on follow-up and whole-document summary questions. Semantic search with gemini-embedding-2 fixed both in our trial (2026-11-30, 2 rounds: semantic 10/10 vs keyword 6/10). Groq free-tier limits are per account (8K tokens/min, 200K tokens/day for gpt-oss-120b), not per key. Groq models verified on 2026-11-15: openai/gpt-oss-120b, openai/gpt-oss-20b, qwen/qwen3.8-27b, no llama models, no embedding models.
