# Walkthrough 5: blind browser run of TUTORIAL.md

## 1. Header

- Date: 2026-11-20 (WIB)
- Dify: 1.19.0, http://localhost:18080, fresh install (setup step was `not_started` at start)
- Model: Groq openai/gpt-oss-120b via langgenius/groq 0.0.20 (fallback gpt-oss-20b was not needed, no 429 or empty reply seen)
- Start 14:05, end 14:44
- Method: Playwright MCP, TUTORIAL.md (and README PROMPT_B) only. All scores are n=1 (one run each).
- Screenshots: /home/jimmy/apps/asisten-layanan-akademik/.claude/browser/screenshots/run5/ (112 files, prefixes s1-* and s2-*). The /signin screenshot was lost by a path mistake; /signin redirected to /install, shown in s1-0-20-loggedin.png after Set up.
- API key never printed or shown (field is type=password, masked in s1-20-35-addkey-dialog.png).

## 2. Step table

Status: PASS | FIX | BLOCKER | MISLEAD. Screenshot names are in run5/.

| Slot | Do / Check bullet | Status | Evidence | Screenshot |
|---|---|---|---|---|
| Before | docker version and docker compose version | PASS | Docker 27.3.1, Compose v2.29.7 | (bash) |
| Before | Groq key lists openai/gpt-oss-120b (GET /models) | PASS | id openai/gpt-oss-120b present, also gpt-oss-20b | (bash) |
| Before | .env has token, FILES_URL, APP_WEB_URL, port 18080 | PASS | all set, EXPOSE_NGINX_PORT=18080 | (bash) |
| Before | FILES_URL download links work | PASS | KB document row ... > Download saved the PDF | s1-55-80-row-menu.png |
| Before | APP_WEB_URL makes Open web app work | PASS | opened http://localhost:18080/chat/... not 127.0.0.1:3000 | s1-55-80-answer-view.png |
| Before | /install form: Email address, Username, Password, Set up | PASS | labels match exactly | s1-0-20-loggedin.png |
| S1 0-20 | Open /signin; on fresh install open /install and create admin | PASS | /signin redirected to /install, form filled | s1-0-20-loggedin.png |
| S1 0-20 | Already logged in after Set up | PASS | landed on Home as poc | s1-0-20-loggedin.png |
| S1 0-20 | Check: login works | PASS | Home page, workspace "poc's Workspace" | s1-0-20-loggedin.png |
| S1 0-20 | Check: docker compose ps, 15 containers Up | PASS | 15 containers, all Up (healthy where defined) | (bash) |
| S1 20-35 | Marketplace > search Groq > GroqCloud langgenius/groq 0.0.20, Install on hover | PASS | card GroqCloud by langgenius, dialog shows 0.0.20, "Installation successful". First search showed "Failed to load. Please try again." (ERR_NETWORK_CHANGED, network blip); the Retry button fixed it | s1-20-35-marketplace-results.png, s1-20-35-install-result.png |
| S1 20-35 | Integrations > Model Provider > GroqCloud > Add API Key (twice: popover, dialog), name groq, paste key, Save | PASS | popover then dialog exactly as written, "Modified successfully" | s1-20-35-addkey-click1.png, s1-20-35-addkey-dialog.png, s1-20-35-after-save.png |
| S1 20-35 | Default Models > System Reasoning Model > gpt-oss-120b > Save | PASS | warning banner disappeared after Save | s1-20-35-default-saved.png |
| S1 20-35 | Check: Show Models lists gpt-oss-120b | PASS | 33 models, gpt-oss-120b enabled | s1-20-35-show-models.png |
| S1 35-55 | Knowledge > Create > ready-to-use > Import from file, upload 4 PDFs > Next | PASS | Create menu item and Import from file as written | s1-35-55-create-kb.png, s1-35-55-uploaded.png |
| S1 35-55 | Chunk Settings General, Delimiter \n\n, 800, 100, default pre-processing | PASS | defaults were \n, 1,024, 50; changed to \n\n, 800, 100 | s1-35-55-chunk-settings.png, s1-35-55-settings-filled.png |
| S1 35-55 | Index Method Economical | PASS | already preselected (no embedding model); wording "Index Method: Economical" still fine | s1-35-55-index-retrieval.png |
| S1 35-55 | Retrieval Inverted Index, Top K 5 | PASS | Top K default was 3, set to 5 (DB top_k=5) | s1-35-55-index-retrieval.png |
| S1 35-55 | Save & Process | PASS | "Knowledge created", 4 files embedding completed | s1-35-55-processing.png |
| S1 35-55 | Auto name, open KB, Settings > Name & Icon > Dokumen Akademik (800-100), Save | PASS | auto name was Daftar-Legalisir-I... (text says "for example SPP-..."); renamed OK | s1-35-55-settings.png, s1-35-55-renamed.png |
| S1 35-55 | Check: 4 documents Available | PASS | 4 rows Available | s1-35-55-documents.png |
| S1 35-55 | Check: open a document, see chunks | PASS | SPP document chunk list opened; KB total 33 segments | s1-35-55-chunks.png |
| S1 55-80 | Studio > Create > Create from Blank > MORE BASIC APP TYPES > Chatbot > name it > Create | FIX | works, but "name it" gives no name; later steps and inventory use "Asisten Layanan Akademik" (FIX-1) | s1-55-80-more-types.png |
| S1 55-80 | Model gpt-oss-120b already selected | PASS | shown in toolbar | s1-55-80-app-created.png |
| S1 55-80 | Paste PROMPT_B, Esc on New variable popup, keep {{#context#}} | PASS | popup appeared after paste, Esc closed it, 410 chars | s1-55-80-prompt.png |
| S1 55-80 | Knowledge panel Add, select KB | PASS | dialog lists KB, tick and Add | s1-55-80-kb-add.png |
| S1 55-80 | Retrieval Setting Top K 5 > Save (default 4) | PASS | default 4 confirmed, set 5 | s1-55-80-retrieval-setting.png |
| S1 55-80 | Features > Manage: Citations and Attributions ON | PASS | ON by default | s1-55-80-features.png |
| S1 55-80 | Publish > Publish Update, then Open web app | PASS | app already showed "Published 2 minutes ago" (auto-published on create); Publish Update then "Up to date"; web app at localhost:18080/chat/4IYvLgxe7IJM5Vk7 | s1-55-80-publish-menu.png, s1-55-80-published.png |
| S1 55-80 | Check: answer shows citation chip | PASS | Q1 answer with 3 chips | s1-55-80-answer-view.png |
| S1 55-80 | Check: chip click shows chunk text; Download via KB row menu | PASS | chunk panel opened; Download saved Daftar-Legalisir-Ijazah.pdf | s1-55-80-chip-chunk.png, s1-55-80-row-menu.png |
| S1 80-105 | Ask 7 questions, Start New chat each (Q2b in Q2 chat), wait 25 s | PASS | done as written | s1-80-105-q2.png ... o2.png |
| S1 80-105 | Record PASS or FAIL | PASS | see score sheet A | s1-55-80-first-answer.png (Q1) |
| S1 80-105 | Check: at least 3 of 5 in-scope PASS | MISLEAD | observed 2/5 (Q3 refused although REVISI chunks were retrieved) | s1-80-105-q3.png |
| S1 80-105 | Check: O1 and O2 refused with "Tidak ditemukan di dokumen" | PASS | 2/2 | s1-80-105-o1.png, s1-80-105-o2.png |
| S1 80-105 | Check: Q2b and Q4 known misses | PASS | Q2b FAIL, Q4 FAIL | s1-80-105-q2b.png, s1-80-105-q4.png |
| S1 80-105 | Check: Q2b may be invented duration with no chip | PASS | "5 (lima) hari kerja", no chip, FAIL | s1-80-105-q2b.png |
| S1 105-120 | Buffer, README troubleshooting | PASS | README Troubleshooting exists with the cited rows | (README) |
| S1 105-120 | Check: PASS/FAIL sheet for 7 questions | PASS | score sheet A | n/a |
| S2 0-15 | Compare with baseline scores in poc/results.md | FIX | file has several 2/5 and 3/5 numbers; a student cannot tell which is "the baseline" (FIX-2) | n/a |
| S2 0-15 | Check: student has score x/5 and has seen baseline | PASS | 2/5 recorded | n/a |
| S2 15-40 | New KB 300/50, \n\n, Economical, Inverted Index, Top K 8, Save & Process | PASS | Economical preselected (not forced); 95 segments | s2-15-40-kb2-settings.png, s2-15-40-kb2-done.png |
| S2 15-40 | Rename KB Dokumen Akademik (300-50) | PASS | auto name SPP-Pendaftaran-Wi... (matches the text's example) | s2-15-40-kb2-renamed.png |
| S2 15-40 | Duplicate chatbot via app card menu, name copy in dialog | FIX | the card menu button exists only on hover; first look at the card shows no menu (FIX-3) | s2-15-40-studio-card.png, s2-15-40-card-menu.png, s2-15-40-duplicate-dialog.png |
| S2 15-40 | Copy: Add 300-50, then trash old KB, Top K 8, Save, Publish Update | PASS | dialog pre-ticks old KB so both ticked then Add; trash (Remove) shows on row hover; DB: copy has KB 300-50, top_k 8 | s2-15-40-copy-kb-selected.png, s2-15-40-copy-after-remove.png |
| S2 15-40 | Ask 7 questions again | PASS | 1/5 in-scope, refusals 2/2 | s2-15-40-300-q1.png ... o2.png |
| S2 15-40 | Retrieval Testing on both KBs with Q1, Test, compare hits | PASS | 800/100: 5 chunks; 300/50: 8 chunks (see sheet C) | s2-15-40-hittest-800.png, s2-15-40-hittest-300.png |
| S2 15-40 | Check: both scores side by side, setting and effect | PASS | 800/100 2/5 vs 300/50 1/5 this run | n/a |
| S2 15-40 | Lesson: 300/50 scores 1/5 to 2/5, Q1 clearest loss | PASS | 1/5, Q1 lost (biaya "Tidak disebutkan"), Q3 also lost | s2-15-40-300-q1.png |
| S2 40-60 | Fix Q4: open title chunk, KEYWORDS, add 4 lowercase words, Save | FIX | worked and persisted (DB shows surat, keterangan, mahasiswa, aktif), but the text does not say which document to open nor how to reach the chunk (FIX-4) | s2-40-60-standar-chunks.png, s2-40-60-chunk-detail.png, s2-40-60-keywords-saved.png |
| S2 40-60 | Fix Q2b: ask rephrased lowercase question | PASS | asked as written, refused, no chip | s2-40-60-q2b-rephrase.png |
| S2 40-60 | Retrieval Testing: Q4 lowercase, Q4 full, Q2b wordings | PASS | lowercase Q4 shows STANDAR Chunk-01; full Q4 misses; Q2b 0 chunks | s2-40-60-hit-q4-lower.png, s2-40-60-hit-q4-full.png, s2-40-60-hit-q2b.png |
| S2 40-60 | Check: correct document appears in Retrieval Testing | PASS | STANDAR-... Chunk-01 | s2-40-60-hit-q4-lower.png |
| S2 40-60 | Check: "Q4: the document appears, but the answer can still be partial" | MISLEAD | chatbot, full Q4 sentence: "Tidak ditemukan di dokumen." with SPP and Daftar chips only, no STANDAR doc, no partial answer | s2-40-60-q4-after-fix.png |
| S2 40-60 | Check: Q2b not graded, 0 chunks, count FAIL | PASS | 0 chunks both wordings, FAIL | s2-40-60-hit-q2b.png |
| S2 60-85 | Import App > From file > poc/digital-library-chatflow.yml > Create, imported as DL chatflow C-gpt-oss-120b-k5-r2 | PASS | name exact; opens the canvas directly | s2-60-85-import-dialog.png, s2-60-85-imported-canvas.png |
| S2 60-85 | Rename via Studio app card menu > Edit Info | PASS | renamed (button again hover-only, covered by FIX-3) | s2-60-85-edit-info.png, s2-60-85-renamed.png |
| S2 60-85 | Click Knowledge Retrieval node title, + > Select reference Knowledge, tick, Add | PASS | nodes overlap as warned; clicking the left part of the title opened the panel; + opens dialog "Select reference Knowledge" directly | s2-60-85-kr-panel.png, s2-60-85-kr-kb-added.png |
| S2 60-85 | Check both LLM nodes use gpt-oss-120b | PASS | both show gpt-oss-120b (also in saved graph) | s2-60-85-imported-canvas.png |
| S2 60-85 | Publish | FIX | toolbar Publish only opens a menu; the real Publish is a second click; text never says how to open the chatflow to ask questions (FIX-5) | s2-60-85-chatflow-publish-menu.png, s2-60-85-chatflow-published.png |
| S2 60-85 | Web app header after rename | FIX | chat page title and header still read "DL chatflow C-gpt-oss-120b-k5-r2" after rename and publish (FIX-6) | s2-60-85-cf-q1.png |
| S2 60-85 | Explain the nodes (Rewrite > Retrieval > Add source names > Answer) | PASS | canvas shows exactly these nodes | s2-60-85-imported-canvas.png |
| S2 60-85 | Check: KB built with Delimiter \n\n | PASS | yes | n/a |
| S2 60-85 | Check: answers name source PDF inline (5 of 5) | PASS | all 5 in-scope replies carry a PDF name (also the 2 refusals) | s2-60-85-cf-q1.png ... q4.png |
| S2 60-85 | Check: "About 3 to 4 of 5 in-scope answers are correct" | MISLEAD | observed 2/5 (README says "about 2 to 4 of 5") | s2-60-85-cf-q2.png, s2-60-85-cf-q3.png |
| S2 60-85 | Check: refusals work, no <think> text | PASS | O1, O2 refused, only collapsed "Thought" label, no raw think text | s2-60-85-cf-o1.png, s2-60-85-cf-o2.png |
| S2 85-105 | Ask O1 and O2 from Session 1 | FIX | text does not say in which app; I used the 800-100 chatbot (table says S2 85-105 is that app) (FIX-7) | s2-85-105-bot800-o1.png, s2-85-105-bot800-o2.png |
| S2 85-105 | Ask 2 off-topic questions | PASS | refused on all three apps (6/6) | s2-85-105-bot800-x1.png, s2-85-105-bot300-x1.png, s2-85-105-cf-x1.png |
| S2 85-105 | Q4-style summary may be invented, check vs PDF | PASS | no invented text seen in any Q4 reply; chatflow partial summary matches Chunk-01 | s2-60-85-cf-q4.png |
| S2 85-105 | Check: every reply starts with "Tidak ditemukan di dokumen" | PASS | 10 of 10 off-topic and O1/O2 replies start with it | s2-85-105-bot800-x2.png |
| S2 105-120 | Each student demonstrates the 5 tasks | PASS | all 5 shown from existing runs (sheet F) | see sheet F |
| S2 105-120 | Task 1 and 2 notes (Task 1 refuses; Task 2 refusal counts FAIL) | PASS | Task 1 refused on all 3; Task 2 800/100 refused, chatflow partial summary, 300/50 refused | s2-60-85-cf-q4.png |
| S2 105-120 | Check: 5 checklist items | PASS | all 5 satisfied (sheet F) | see sheet F |

## 3. Score sheets (n=1 each; answer text is the first 120 characters, after the "Thought" label)

### A. Session 1 chatbot, Asisten Layanan Akademik (800-100, Top K 5)

| Q | Verdict | First 120 chars of answer |
|---|---|---|
| Q1 | PASS | Biaya: Tidak dipungut biaya. Jangka waktu penyelesaian: Maksimum 3 hari. Sumber: dokumen "Standar Pelayanan Legalitas Ijazah" (bagian 4... |
| Q2 | PASS | Biaya pendaftaran wisuda untuk mahasiswa non-reguler adalah **Rp 650.000,-**. Sumber: "Standar Pelayanan Publik di Lingkungan Politek... |
| Q2b | FAIL | Jangka waktu penyelesaian pendaftaran wisuda adalah **5 (lima) hari kerja**. Sumber: "Standar Pelayanan Publik di Lingkungan Politekni... (invented, no chip) |
| Q3 | FAIL | Tidak ditemukan di dokumen (chips: REVISI-KALENDER x2) |
| Q4 | FAIL | Tidak ditemukan di dokumen. (chips: SPP, Daftar-Legalisir) |
| O1 | PASS | Tidak ditemukan di dokumen. |
| O2 | PASS | Tidak ditemukan di dokumen. (chips: REVISI-KALENDER) |

In-scope 2/5, refusals 2/2. Q1 was asked once at the 55-80 check (s1-55-80-first-answer.png) and counted as Q1 here.

### B. 300-50 chatbot, Asisten Layanan Akademik (300-50), Top K 8

| Q | Verdict | First 120 chars of answer |
|---|---|---|
| Q1 | FAIL | Biaya: Tidak disebutkan di dokumen. Jangka waktu penyelesaian: Maksimum 3 hari ("Jangka Waktu Penyelesaian Maks 3 hari")... |
| Q2 | PASS | Biaya pendaftaran wisuda untuk mahasiswa non reguler adalah Rp 650.000,-. (Informasi diambil dari dokumen yang disediakan). |
| Q2b | FAIL | Tidak ditemukan di dokumen. |
| Q3 | FAIL | Ujian Akhir Semester (UAS) dilaksanakan pada **18 Juni 2027 s.d. 25 Juni 2027**. Sumber: (nama file tidak tercantum dalam dokumen yang dib... (wrong date) |
| Q4 | FAIL | Tidak ditemukan di dokumen. |
| O1 | PASS | Tidak ditemukan di dokumen. |
| O2 | PASS | Tidak ditemukan di dokumen. |

In-scope 1/5, refusals 2/2. Side by side: 800/100 2/5 vs 300/50 1/5.

### C. Session 2 40-60 fix results and Retrieval Testing

| Item | Result |
|---|---|
| Q4 chunk keywords after edit (DB) | Chunk-01 keywords gained surat, keterangan, mahasiswa, aktif (persisted) |
| Q4 full sentence in 800-100 chatbot after the fix | FAIL: "Tidak ditemukan di dokumen." chips SPP and Daftar-Legalisir only |
| Q2b rephrased "berapa lama jangka waktu penyelesaian pendaftaran wisuda" in chatbot | FAIL (not graded): "Tidak ditemukan di dokumen." no chip |
| Retrieval Testing 800-100, "surat keterangan mahasiswa aktif" | 2 chunks: SPP Chunk-04, STANDAR Chunk-01 |
| Retrieval Testing 800-100, full Q4 sentence | 5 chunks: SPP C04, Daftar C01, Daftar C03, SPP C07, SPP C01 (no STANDAR) |
| Retrieval Testing 800-100, Q2b rephrased | 0 chunks |
| Retrieval Testing 800-100, original Q2b | 0 chunks |
| Retrieval Testing Q1, 800-100 | 5 chunks: SPP C06, REVISI C12, Daftar C01, Daftar C02, SPP C02 |
| Retrieval Testing Q1, 300-50 | 8 chunks: Daftar C02, REVISI C47, REVISI C55, REVISI C04, SPP C04, Daftar C03, Daftar C07, Daftar C15 |

### D. Chatflow, Asisten Layanan Akademik (Chatflow), KB 800-100, both LLM nodes gpt-oss-120b

| Q | Verdict | First 120 chars of answer |
|---|---|---|
| Q1 | PASS | Berdasarkan Daftar-Legalisir-Ijazah.pdf: Biaya/Tarif: Tidak dipungut biaya. Jangka waktu penyelesaian: Maksimum 3 hari. Sumber: Daftar-L... |
| Q2 | FAIL | Tidak ditemukan di dokumen (SPP-Pendaftaran-Wisuda.pdf) |
| Q2b | PASS | Jangka waktu penyelesaian pendaftaran wisuda adalah sekitar ± 1 bulan. Sumber: SPP-Pendaftaran-Wisuda.pdf |
| Q3 | FAIL | Tidak ditemukan di dokumen (REVISI-KALENDER-AKADEMIK-2026-2027.pdf) |
| Q4 | FAIL (partial) | Ringkasan Dokumen "Standar Pelayanan Pembuatan Surat Keterangan Mahasiswa Aktif" Dokumen ini menetapkan standar layanan untuk penerbitan... |
| O1 | PASS | Tidak ditemukan di dokumen. |
| O2 | PASS | Tidak ditemukan di dokumen. |

In-scope 2/5 (Q1, Q2b), refusals 2/2. Inline file name present in 5 of 5 in-scope replies. Q2b was asked in the same chat as Q2.

### E. Session 2 85-105 off-topic answers (n=1 each)

| App | O1 | O2 | "Berapa harga tiket pesawat Jakarta ke Bali?" | "Siapa pemenang Piala Dunia 2022?" |
|---|---|---|---|---|
| 800-100 chatbot | PASS "Tidak ditemukan di dokumen" | PASS "Tidak ditemukan di dokumen." | PASS "Tidak ditemukan di dokumen." | PASS "Tidak ditemukan di dokumen" |
| 300-50 chatbot | PASS (sheet B) | PASS (sheet B) | PASS "Tidak ditemukan di dokumen." (chips STANDAR x2) | PASS "Tidak ditemukan di dokumen." |
| Chatflow | PASS (sheet D) | PASS (sheet D) | PASS "Tidak ditemukan di dokumen." | PASS "Tidak ditemukan di dokumen." |

### F. Session 2 105-120 checklist tasks (evidence reused from earlier runs, n=1)

| Task | Result |
|---|---|
| 1 Search for a paper (O1 wording) | PASS: "Tidak ditemukan di dokumen." on all 3 apps (correct, no papers in the PDFs) |
| 2 Summarize (Q4 wording) | 800/100 chatbot: refusal, FAIL. Chatflow: correct but partial summary with source, unverified/partial (checked against Chunk-01). 300/50: refusal, FAIL (did not invent this run) |
| 3 Answer from document content | PASS: Q2 "Rp 650.000,-" on 800/100 and 300/50 |
| 4 Show source references | PASS: citation chips (chunk text opens) and inline "Sumber: file" in the chatflow |
| 5 No relevant document, no invention | PASS: O1, O2 and 2 off-topic, 10 of 10 refused |

## 4. FIX / MISLEAD list (current text -> exact replacement)

FIX-1 (S1 55-80, Do, first bullet)
- Current: `Studio > Create > Create from Blank > expand MORE BASIC APP TYPES > Chatbot > name it > Create.`
- Replace: `Studio > Create > Create from Blank > expand MORE BASIC APP TYPES > Chatbot > name it Asisten Layanan Akademik (the later steps and the inventory use this name) > Create.`

FIX-2 (S2 0-15, Do)
- Current: `Compare your Session 1 in-scope score (x/5) with the baseline scores in poc/results.md (no app to open).`
- Replace: `Compare your Session 1 in-scope score (x/5) with the "Round 2" table in poc/results.md (plain chatbot 800/100 = 3/5, 300/50 = 1/5, chatflow = 3/5). The line near the top of that file, "RAG 2/5 vs control 0/5", is the first POC and is not the baseline. A single run varies by one question. (no app to open)`

FIX-3 (S2 15-40, Do, Duplicate bullet; the same hover rule applies to "app card menu > Edit Info" at 60-85)
- Current: `Duplicate your chatbot (app card menu > Duplicate; name the copy Asisten Layanan Akademik (300-50) in the Duplicate dialog). In the copy's Knowledge panel, click Add and select Dokumen Akademik (300-50) first, then click the trash icon on the old Knowledge Base.`
- Replace: `Duplicate your chatbot (in Studio, hover the app card and click its ... button (More actions) > Duplicate; name the copy Asisten Layanan Akademik (300-50) in the Duplicate dialog; the copy opens). In the copy's Knowledge panel, click Add. The dialog already has the old Knowledge Base ticked, so also tick Dokumen Akademik (300-50) and click Add. Then hover the Dokumen Akademik (800-100) row and click its trash icon.` And at S2 60-85: `Rename it: Studio > hover the app card > ... > Edit Info > name Asisten Layanan Akademik (Chatflow) > Save.`

FIX-4 (S2 40-60, Do, first bullet, second sentence)
- Current: `In Dokumen Akademik (800-100), open the chunk with the title keywords (PEMBUATAN, STANDAR, KETERANGAN, AKTIF). In the Edit Chunk panel find KEYWORDS, type each lowercase word in Add keyword (surat, keterangan, mahasiswa, aktif), press Enter after each, then Save.`
- Replace: `Knowledge > Dokumen Akademik (800-100) > click the document STANDAR-PELAYANAN-PEMBUATAN-SURAT-KETERANGAN-MAHASISWA-AKTIF.pdf > click Chunk-01 (the title chunk, keywords PEMBUATAN, STANDAR, KETERANGAN, AKTIF). In the Edit Chunk panel, under KEYWORDS click the Add keyword field, type surat, press Enter; repeat for keterangan, mahasiswa, aktif; then click Save.`

FIX-5 (S2 60-85, Do, last bullet)
- Current: `Publish.`
- Replace: `Click Publish (toolbar), then Publish in the menu (it reads Publish, not Publish Update, because the imported app was never published). Then Publish menu > Open web app, and ask the 7 questions as in Session 1 (Start New chat before each, Q2b in the same chat as Q2, 25 seconds apart).`

FIX-6 (S2 60-85, Do, first bullet, after the rename sentence)
- Current: `Rename it: Studio > app card menu > Edit Info > name Asisten Layanan Akademik (Chatflow) > Save.`
- Replace (append): ` The web app page keeps the old title DL chatflow C-gpt-oss-120b-k5-r2; only the Studio card name changes.`

FIX-7 (S2 85-105, Do, first bullet)
- Current: `Ask O1 and O2 from Session 1.`
- Replace: `In Asisten Layanan Akademik (800-100), ask O1 and O2 from Session 1 (optionally repeat on the other two apps).`

MISLEAD-1 (S1 80-105, Check; also Reference instance line and the inventory table)
- Current: `At least 3 of the 5 in-scope questions (Q1, Q2, Q2b, Q3, Q4) PASS.` and `Asisten Layanan Akademik (3/5 in-scope).` and the table cell `3/5` for the 800-100 chatbot, and Q3 `POC result` = PASS.
- Seen: 2/5 in this rebuild (Q3 answered "Tidak ditemukan di dokumen" although the REVISI-KALENDER chunks were cited).
- Replace: `Expect 2 or 3 of the 5 in-scope questions (Q1, Q2, Q2b, Q3, Q4) to PASS. A single run varies by one question; Q2b and Q4 are known misses and Q3 sometimes answers "Tidak ditemukan di dokumen".` Reference line: `Asisten Layanan Akademik (about 3/5 in-scope; rebuild run 2/5).` Inventory cell: `about 3/5`.

MISLEAD-2 (S2 40-60, Check, Q4 bullet)
- Current: `Q4: the document appears, but the answer can still be partial.`
- Seen: in Retrieval Testing the lowercase wording shows STANDAR Chunk-01, but in the chatbot the full Q4 sentence still gives "Tidak ditemukan di dokumen." with no STANDAR citation and no partial answer.
- Replace: `Q4: in Retrieval Testing the lowercase wording shows the STANDAR document (Chunk-01). In the chatbot, the full Q4 sentence can still answer "Tidak ditemukan di dokumen." with no STANDAR citation. Count Q4 as FAIL.`

MISLEAD-3 (S2 60-85, Check)
- Current: `About 3 to 4 of 5 in-scope answers are correct (reference run 4/5; Q4 stays partial).`
- Seen: 2/5 (Q1 and Q2b correct, Q2 and Q3 refused, Q4 partial). README Step 6 says "about 2 to 4 of 5", so the two files disagree.
- Replace: `About 2 to 4 of 5 in-scope answers are correct (reference run 4/5; rebuild run 2/5; Q4 stays partial). Results vary from run to run.`

Not counted (no action needed): the Marketplace search can show "Failed to load. Please try again." on a network blip, the Retry button fixes it. The STANDAR document has 2 chunks in this build (poc/results.md lists 3 for an older chunking). Not tested: git clone commands, the claim that unsaved chatbot settings are lost on reload, the gpt-oss-20b fallback result.

## 5. Final inventory (queried from the Dify database after the run)

| App | Mode | Attached KB | Top K |
|---|---|---|---|
| Asisten Layanan Akademik | chat | Dokumen Akademik (800-100) | 5 |
| Asisten Layanan Akademik (300-50) | chat | Dokumen Akademik (300-50) | 8 |
| Asisten Layanan Akademik (Chatflow) | advanced-chat | Dokumen Akademik (800-100) (in the Knowledge Retrieval node) | node default (not set by tutorial) |

| Knowledge Base | Index | Top K | Segments |
|---|---|---|---|
| Dokumen Akademik (800-100) | economy (Inverted Index) | 5 | 33 |
| Dokumen Akademik (300-50) | economy (Inverted Index) | 8 | 95 |

Segment counts match poc/verify/reference-inventory.md (33 and 95). The STANDAR document chunk 1 now has the 4 extra lowercase keywords.

## 6. Verdict

TUTORIAL valid: NO. A student can finish every step (0 BLOCKER), but 3 sentences state score expectations or a Q4 result that this run contradicts, and 7 steps need a missing hint.

Counts: PASS 63, FIX 7, BLOCKER 0, MISLEAD 3 (73 rows).
