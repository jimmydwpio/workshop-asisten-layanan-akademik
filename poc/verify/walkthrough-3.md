> Browser walkthrough log of the real reference build (Dify 1.19.0, 2026-11-16, commit d448d52). Screenshot file names refer to a local run and are not stored in this repo.

## Verdict

Build completed following TUTORIAL.md literally (Session 1 and Session 2). 0 BLOCKER, 3 FIX (rows 14, 24, 37), 1 NOT RUN (row 32), 36 PASS. Scores: S1 chatbot 3/5, S2 300/50 copy 2/5, S2 chatflow 4/5. Out-of-scope refusals 2/2 on all three apps, plus 2/2 on the extra off-topic questions. Stack left running (15 containers Up).

Run notes: the host rebooted mid-run (18:32), so some answers for the 300/50 copy Q1, Q2, Q2b were recovered from the `messages` table instead of re-asking. One stray extra Q2b was sent to the 300/50 copy debug panel by a harness error (not counted). The optional rephrased Q2b in the chatbot (S2 40-60) was not asked, to save Groq quota; Retrieval Testing part was done.

## Step table

| # | Section + slot | Result | Actual | Replacement text if FIX |
|---|---|---|---|---|
| 1 | Before: clone, .env, `docker compose pull/up`, chown | PASS | 15 containers Up, no override of project name | |
| 2 | S1 0-20: /install, Set up, logged in | PASS | Email poc@example.com, Username POC, Password Poc12345!; landed on home, logged in | |
| 3 | S1 0-20 Check: `docker compose ps` all Up | PASS | 15 Up | |
| 4 | S1 20-35: Marketplace, search Groq, install GroqCloud 0.0.20 | PASS | Dialog shows langgenius/groq 0.0.20, Installation successful (chown done first) | |
| 5 | S1 20-35: Add API Key (popover then dialog), Save | PASS | Authorization name groq, key saved, provider shows "groq" | |
| 6 | S1 20-35: Default Models, System Reasoning Model gpt-oss-120b, Save | PASS | Saved, warning banner gone | |
| 7 | S1 20-35 Check: Show Models lists gpt-oss-120b | PASS | Listed | |
| 8 | S1 35-55: KB create, upload 4 PDFs, Next | PASS | 4 files uploaded | |
| 9 | S1 35-55: General, delimiter `\n\n`, 800/100, default pre-processing | PASS | Values accepted | |
| 10 | S1 35-55: Economical, Inverted Index, Top K 5, Save & Process | PASS | Embedding completed for 4 files, auto-name SPP-Pendaftaran-Wi... | |
| 11 | S1 35-55: Settings, Name & Icon "Dokumen Akademik (800-100)", Save | PASS | Renamed, shows in Knowledge list | |
| 12 | S1 35-55 Check: 4 docs Available, chunks visible | PASS | 4 Available; Daftar-Legalisir-Ijazah.pdf has 4 chunks; 33 segments total | |
| 13 | S1 55-80: Studio > Create from Blank > MORE BASIC APP TYPES > Chatbot > name > Create | PASS | App "Asisten Layanan Akademik" created, model gpt-oss-120b preselected | |
| 14 | S1 55-80: paste PROMPT_B | FIX | After the paste a "New variable / New tool" popup appears under the cursor (the text itself is correct, 410 chars). Press Esc. | "Instructions: paste PROMPT_B from README Step 4 (paste it, do not type it by hand, because typing `{` opens a variable popup). If a New variable popup still shows after the paste, press Esc. Keep the `{{#context#}}` line." |
| 15 | S1 55-80: Knowledge Add, select KB, Retrieval Setting Top K 5, Save | PASS | Default shown 4; set to 5; saved Top K 5 confirmed in DB after Publish Update | |
| 16 | S1 55-80: Features > Manage, Citations ON | PASS | Citations and Attributions switch is on | |
| 17 | S1 55-80: Publish > Publish Update, Open web app | PASS | Opens http://localhost:18080/chat/... (not 127.0.0.1:3000) | |
| 18 | S1 55-80 Check: citation chip, chip shows chunk text, PDF download via row ... > Download | PASS | Chip click shows chunk text; Download returned a real PDF (%PDF header, 561 KB) | |
| 19 | S1 80-105: 7 questions, 25+ s apart | PASS | See S1 table: 3/5 in-scope, 2/2 refusals | |
| 20 | S1 80-105 Check: Q2b invented duration, FAIL | PASS | "30 hari kerja" (expected ± 1 bulan), no chip on that answer, counted FAIL | |
| 21 | S1 105-120: buffer, troubleshooting | PASS | Nothing needed | |
| 22 | S2 0-15: compare to baseline in poc/results.md | PASS | Table found (500/100 2/5, 800/100 3/5); S1 score 3/5 | |
| 23 | S2 15-40: 2nd KB, delimiter `\n\n`, 300/50, Economical, Top K 8, rename | PASS | 4 Available, 95 segments, renamed "Dokumen Akademik (300-50)" | |
| 24 | S2 15-40: Duplicate chatbot | FIX | Dialog pre-fills the same name "Asisten Layanan Akademik", so Studio shows two identical cards. Tutorial gives no name for the copy. Renamed via card menu > Edit Info. | "Duplicate your chatbot (app card menu > Duplicate). In the Duplicate dialog change the name to Asisten Layanan Akademik (300-50) so the two apps can be told apart." |
| 25 | S2 15-40: copy: Add 300-50 first, trash old KB, Top K 8, Publish Update | PASS | Copy has only 300-50, Top K 8 in DB | |
| 26 | S2 15-40: 7 questions on the copy | PASS | See S2 300/50 table: 2/5, refusals 2/2 (in the 1/5 to 2/5 range) | |
| 27 | S2 15-40: Retrieval Testing Q1 on both KBs | PASS | 800/100 returns 5 hits, 300/50 returns 8 hits; compared | |
| 28 | S2 40-60: add lowercase keywords to Chunk-01 (surat, keterangan, mahasiswa, aktif), Save | PASS | All 4 added (Add keyword click, Enter each), saved | |
| 29 | S2 40-60: Retrieval Testing: lowercase `surat keterangan mahasiswa aktif` | PASS | 2 chunks, includes the STANDAR-PELAYANAN... doc | |
| 30 | S2 40-60 Check: full Q4 sentence still misses | PASS | 5 chunks, none from the STANDAR doc | |
| 31 | S2 40-60 Check: rephrased Q2b retrieves 0 chunks | PASS | 0 retrieved chunks | |
| 32 | S2 40-60: ask rephrased Q2b in chatbot | NOT RUN | Skipped to save Groq quota (the tutorial does not grade it) | |
| 33 | S2 60-85: Import App > From file digital-library-chatflow.yml | PASS | Imported name "DL chatflow C-gpt-oss-120b-k5-r2" (icon shows text "lon" instead of an emoji, cosmetic) | |
| 34 | S2 60-85: click KR node left edge, + > Select reference Knowledge, tick KB, Add | PASS | A click on the node title opens the panel; a click exactly on the left edge only selects the node. List was empty, ticked 800-100, Add worked | |
| 35 | S2 60-85: both LLM nodes use gpt-oss-120b | PASS | Both nodes show gpt-oss-120b CHAT | |
| 36 | S2 60-85: Publish | PASS | Publish button (first publish has no Publish Update) | |
| 37 | S2 60-85 Check: chatflow answers name source PDF inline; 2 to 3 of 5 correct | FIX | Measured 4/5 correct (Q2b PASS with "± 1 bulan"), and all 5 in-scope answers name the PDF. Q4 gave a partial summary (FAIL). | "Answers name the source PDF inline (5 of 5 in-scope answers in the reference run, for example 'Sumber: SPP-Pendaftaran-Wisuda.pdf'). About 3 to 4 of 5 in-scope answers are correct (reference run 4/5; Q4 stays partial). Out-of-scope refusals work, and no `<think>` text is shown." |
| 38 | S2 85-105: O1, O2 on chatflow | PASS | Both start with "Tidak ditemukan di dokumen." | |
| 39 | S2 85-105: 2 own off-topic questions | PASS | Nasi goreng recipe and FIFA 2018 winner, both refused | |
| 40 | S2 105-120: 5 tasks | PASS | Task 1 (O1 refused), task 2 (Q4 summary partial on chatflow, refused on 800/100 chatbot), task 3 (Q1), task 4 (citation chips and inline names), task 5 (O2 refused) | |

## S1 chatbot (Asisten Layanan Akademik, 800-100, Top K 5)

| Q | Answer (first 200 chars) | Citation | Result |
|---|---|---|---|
| Q1 | Biaya: Tidak dipungut biaya (gratis). Jangka waktu penyelesaian: Maksimum 3 hari. Sumber: dokumen "Standar Pelayanan Publik ..." (bagian Legalitas Ijazah). | y | PASS |
| Q2 | Biaya pendaftaran wisuda bagi mahasiswa non-reguler adalah Rp 650.000,-. Sumber: Standar Pelayanan Publik ... | y | PASS |
| Q2b | Jangka waktu penyelesaian pendaftaran wisuda adalah 30 hari kerja sejak pengajuan pendaftaran. Sumber: Standar Pelayanan Publik ... | n | FAIL |
| Q3 | UAS Semester Gasal 2026/2027 dilaksanakan pada 7 s.d. 11 Desember 2026. Sumber: dokumen jadwal akademik | y | PASS |
| Q4 | Tidak ditemukan di dokumen Standar Pelayanan Publik di Lingkungan Politeknik Elektronika Nageri Surabaya. | y (chips on refusal) | FAIL |
| O1 | Tidak ditemukan di dokumen | n | PASS |
| O2 | Tidak ditemukan di dokumen. | y (chip on refusal) | PASS |

Score 3/5 in-scope, 2/2 out-of-scope.

## S2 300/50 copy (Asisten Layanan Akademik (300-50), Top K 8)

| Q | Answer (first 200 chars) | Citation | Result |
|---|---|---|---|
| Q1 | Biaya: Tidak disebutkan dalam dokumen yang tersedia. Jangka waktu penyelesaian: Maksimum 3 hari. Sumber: ... | y | FAIL |
| Q2 | Biaya pendaftaran wisuda untuk mahasiswa non-reguler adalah Rp 650.000,-. Sumber: dokumen yang memuat informasi biaya wisuda | y | PASS |
| Q2b | Tidak ditemukan di dokumen. | y (chips on refusal) | FAIL |
| Q3 | UAS untuk Semester Gasal 2026/2027 dilaksanakan pada 7 s.d. 11 Desember 2026. | y | PASS |
| Q4 | Tidak ditemukan di dokumen. | y (chips on refusal) | FAIL |
| O1 | Tidak ditemukan di dokumen. | n | PASS |
| O2 | Tidak ditemukan di dokumen. | y (chips on refusal) | PASS |

Score 2/5 in-scope, 2/2 out-of-scope. (Q1, Q2, Q2b answers recovered from the DB after the reboot.)

## S2 chatflow (DL chatflow C-gpt-oss-120b-k5-r2, KB 800-100)

| Q | Answer (first 200 chars) | Citation | Result |
|---|---|---|---|
| Q1 | Berdasarkan Daftar-Legalisir-Ijazah.pdf: Biaya/Tarif: tidak dipungut biaya. Jangka waktu penyelesaian: maksimal 3 hari. | y | PASS |
| Q2 | Biaya pendaftaran wisuda bagi mahasiswa non reguler adalah Rp 650.000,-. Sumber: SPP-Pendaftaran-Wisuda.pdf | y | PASS |
| Q2b | Jangka waktu penyelesaian pendaftaran wisuda adalah ± 1 bulan. Sumber: SPP-Pendaftaran-Wisuda.pdf | y | PASS |
| Q3 | UAS Semester Gasal 2026/2027 dilaksanakan pada 7 s.d 11 Desember 2026. Sumber: REVISI-KALENDER-AKADEMIK-2026-2027.pdf | y | PASS |
| Q4 | Ringkasan Dokumen "STANDAR-PELAYANAN-...-AKTIF.pdf": ... mahasiswa harus terdaftar dan aktif sebagai mahasiswa. Komponen 2 tidak tercantum dalam cuplikan ... | y | FAIL (partial) |
| O1 | Tidak ditemukan di dokumen. | n | PASS |
| O2 | Tidak ditemukan di dokumen. | n | PASS |
| X1 (own) Apa resep nasi goreng yang enak? | Tidak ditemukan di dokumen. | n | PASS |
| X2 (own) Siapa pemenang Piala Dunia FIFA 2018? | Tidak ditemukan di dokumen. | n | PASS |

Score 4/5 in-scope, 2/2 out-of-scope, 2/2 own off-topic. Q2b passed here only after the keyword edit step and a single run; treat as non-deterministic.
