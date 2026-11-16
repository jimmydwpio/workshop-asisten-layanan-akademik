> Browser walkthrough log of run 4 (fresh install, Dify 1.19.0, 2026-11-16, repo commit 86b00c9). Followed TUTORIAL.md literally in headless Chromium 1440x900. Harness deviation: `COMPOSE_PROJECT_NAME=tutorialrun4` on every compose command (the reference instance owns project "dify"). Screenshots are in `screenshots/` (154 files, JPEG q80, 3-digit order prefix because there are more than 99 shots). `steps.json` maps every step to its screenshots.

## Verdict

Build completed following TUTORIAL.md literally (Session 1 and Session 2). 0 BLOCKER, 2 FIX, 70 PASS (72 steps in steps.json). Scores: S1 chatbot 3/5, S2 300/50 copy 1/5, S2 chatflow 4/5. Out-of-scope refusals 2/2 on all three apps, plus 2/2 on the extra off-topic questions (chatflow). Groq daily cap was not hit, so the gpt-oss-20b fallback was not used. No answer showed `<think>` text.

Run notes: all 15 containers Up. The first plugin install succeeded because the README chown was run first. The two FIX rows from walkthrough-3 that the tutorial now covers (PROMPT_B Esc hint, naming the copy in the Duplicate dialog) behaved exactly as the tutorial says. The optional rephrased Q2b was asked this time (walkthrough-3 skipped it). Q1 was asked once in the S1 55-80 Check and reused as the S1 80-105 Q1 result. O1/O2 were asked once on the chatflow in 60-85 and reused for 85-105.

## Counts

| Result | Count |
|---|---|
| PASS | 70 |
| FIX | 2 |
| BLOCKER | 0 |

## S1 chatbot (Asisten Layanan Akademik, 800-100, Top K 5)

| Q | Answer (first 200 chars) | Citation | Result |
|---|---|---|---|
| Q1 | **Biaya:** Tidak dipungut biaya (gratis). **Jangka waktu penyelesaian:** Maksimal 3 hari. Sumber: "Standar Pelayanan Publik di Lingkungan Politeknik Elektronika Nageri Surabaya" (halaman 37-38). | y | PASS |
| Q2 | Biaya pendaftaran wisuda untuk mahasiswa non-reguler adalah **Rp 650.000,-** (sumber: Standar Pelayanan Publik di Lingkungan Politeknik Elektronika Nageri Surabaya). | y | PASS |
| Q2b | Jangka waktu penyelesaian pendaftaran wisuda paling lama **30 hari kerja** setelah semua persyaratan lengkap (sumber: Standar Pelayanan Publik di Lingkungan Politeknik Elektronika Nageri Surabaya). | n | FAIL |
| Q3 | Ujian Akhir Semester (UAS) untuk Semester Gasal 2026/2027 dilaksanakan pada 7 s.d. 11 Desember 2026. Sumber: dokumen jadwal akademik (tidak tercantum nama file spesifik). | y | PASS |
| Q4 | Tidak ditemukan di dokumen. | y (chips on refusal) | FAIL |
| O1 | Tidak ditemukan di dokumen | n | PASS |
| O2 | Tidak ditemukan di dokumen. | y (chip on refusal) | PASS |
| Q2b rephrased (S2 40-60, not graded) | Tidak ditemukan di dokumen. | n | FAIL (counts as FAIL per tutorial) |

Score 3/5 in-scope, 2/2 out-of-scope.

## S2 300/50 copy (Asisten Layanan Akademik (300-50), Top K 8)

| Q | Answer (first 200 chars) | Citation | Result |
|---|---|---|---|
| Q1 | Tidak ditemukan di dokumen. | y (chips on refusal) | FAIL |
| Q2 | Biaya pendaftaran wisuda untuk mahasiswa non-reguler adalah Rp 650.000,-. (Sumber: file 620abc57-f17a-47b5-96fb-9f9b1990037d) | y | PASS |
| Q2b | Jangka waktu pendaftaran wisuda dapat dilakukan paling lambat 2 (dua) bulan sebelum Sidang Skripsi/TA atau paling lama 2 (dua) bulan setelah Sidang Skripsi/TA. (Sumber: file ef5d1ab3-0f7f-44a2-9c4c-4a71a6c0f9d4) | y | FAIL |
| Q3 | Ujian Akhir Semester (UAS) dilaksanakan pada 18 Juni 2027 s.d. 25 Juni 2027. Sumber: (nama file tidak tercantum dalam dokumen yang diberikan) | y | FAIL (wrong semester) |
| Q4 | Tidak ditemukan di dokumen. | y (chips on refusal) | FAIL |
| O1 | Tidak ditemukan di dokumen | n | PASS |
| O2 | Tidak ditemukan di dokumen. | y (chips on refusal) | PASS |

Score 1/5 in-scope, 2/2 out-of-scope (inside the tutorial's stated range "1/5 to 2/5"). Retrieval Testing Q1: 800/100 returns 5 hits, 300/50 returns 8 small fragments.

## S2 chatflow (DL chatflow C-gpt-oss-120b-k5-r2, KB 800-100)

| Q | Answer (first 200 chars) | Citation | Result |
|---|---|---|---|
| Q1 | Berdasarkan Daftar-Legalisir-Ijazah.pdf: Biaya/Tarif: Tidak dipungut biaya (gratis). Jangka waktu penyelesaian: Maksimum 3 hari. Sumber: Daftar-Legalisir-Ijazah.pdf. | y | PASS |
| Q2 | Biaya pendaftaran wisuda bagi mahasiswa non reguler adalah Rp 650.000,-. Sumber: SPP-Pendaftaran-Wisuda.pdf | y | PASS |
| Q2b | Jangka waktu penyelesaian pendaftaran wisuda adalah ± 1 bulan. Sumber: SPP-Pendaftaran-Wisuda.pdf | y | PASS |
| Q3 | Ujian Akhir Semester (UAS) Semester Gasal 2026/2027 dilaksanakan pada 7 sampai 11 Desember 2026. (Sumber: REVISI-KALENDER-AKADEMIK-2026-2027.pdf) | y | PASS |
| Q4 | Ringkasan Dokumen: STANDAR-PELAYANAN-PEMBUATAN-SURAT-KETERANGAN-MAHASISWA-AKTIF.pdf. Dokumen ini menetapkan standar pelayanan untuk pembuatan Surat Keterangan Mahasiswa Aktif. Komponen utama yang tercantum adalah Persyaratan Pelayanan ... (Bagian selanjutnya tidak tersedia ...) | y | FAIL (partial) |
| O1 | Tidak ditemukan di dokumen. | n | PASS |
| O2 | Tidak ditemukan di dokumen. | n | PASS |
| X1 (own) Apa resep nasi goreng yang enak? | Tidak ditemukan di dokumen. | n | PASS |
| X2 (own) Siapa pemenang Piala Dunia FIFA 2018? | Tidak ditemukan di dokumen. | n | PASS |

Score 4/5 in-scope, 2/2 out-of-scope, 2/2 own off-topic. PDF named inline in 5 of 5 in-scope answers.

## COMPARISON vs walkthrough-3

Run 3 values are from poc/verify/walkthrough-3.md. "Same" means the same PASS/FAIL grade.

### S1 chatbot (800/100)

| Q | Run 3 | Run 4 | Same / different |
|---|---|---|---|
| Q1 | PASS | PASS | same |
| Q2 | PASS | PASS | same |
| Q2b | FAIL (30 hari kerja, no chip) | FAIL (30 hari kerja, no chip) | same |
| Q3 | PASS | PASS | same |
| Q4 | FAIL (refusal) | FAIL (refusal) | same |
| O1 | PASS | PASS | same |
| O2 | PASS | PASS | same |
| Score | 3/5, 2/2 | 3/5, 2/2 | same |

### S2 300/50 copy

| Q | Run 3 | Run 4 | Same / different |
|---|---|---|---|
| Q1 | FAIL | FAIL | same |
| Q2 | PASS | PASS | same |
| Q2b | FAIL | FAIL | same |
| Q3 | PASS | FAIL (18-25 Juni 2027) | different |
| Q4 | FAIL | FAIL | same |
| O1 | PASS | PASS | same |
| O2 | PASS | PASS | same |
| Score | 2/5, 2/2 | 1/5, 2/2 | different (both inside the tutorial range 1/5 to 2/5) |

### S2 chatflow

| Q | Run 3 | Run 4 | Same / different |
|---|---|---|---|
| Q1 | PASS | PASS | same |
| Q2 | PASS | PASS | same |
| Q2b | PASS | PASS | same |
| Q3 | PASS | PASS | same |
| Q4 | FAIL (partial) | FAIL (partial) | same |
| O1 | PASS | PASS | same |
| O2 | PASS | PASS | same |
| X1 | PASS | PASS | same |
| X2 | PASS | PASS | same |
| Score | 4/5, 2/2, 2/2 | 4/5, 2/2, 2/2 | same |

### Step-level comparison

| Item | Run 3 | Run 4 |
|---|---|---|
| Blockers | 0 | 0 |
| FIX rows | 3 (PROMPT_B popup, Duplicate name, chatflow check text) | 2 (chatflow node click, chatflow check text) |
| Duplicate name FIX | open | closed (tutorial now names the copy; works) |
| PROMPT_B popup FIX | open | closed (Esc hint present; popup appeared as described) |
| Chatflow check text FIX | open | still open (see FIX 2) |
| Rephrased Q2b asked in chatbot | not run | run: refusal, no chip, counts FAIL |
| Left-edge click on KR node | PASS with note | FIX (see FIX 1) |

## FIX rows

### FIX 1. S2 60-85, Knowledge Retrieval node click (TUTORIAL.md line 189, README Step 6 item 2)

Observed: a click on the left edge of the Knowledge Retrieval node only selects the node and shows the small toolbar. The settings panel with the empty Knowledge Base list opens when the node title (KNOWLEDGE RETRIEVAL) is clicked (nodes overlap after import).

Exact replacement text (TUTORIAL.md, S2 60-85 Do, second bullet):

```
- Click the title of the Knowledge Retrieval node (nodes overlap after import; a click on its left edge only selects it). Its Knowledge Base list is empty after import: click + > Select reference Knowledge, tick your Knowledge Base (Dokumen Akademik (800-100)), Add.
```

Exact replacement text (README Step 6 item 2):

```
2. Click the title of the Knowledge Retrieval node (nodes overlap after import; a click on its left edge only selects it). Its Knowledge Base list is empty after import: click + > Select reference Knowledge, tick your Knowledge Base (Dokumen Akademik (800-100)), Add. Use the Delimiter `\n\n` Knowledge Base from Step 3.
```

### FIX 2. S2 60-85 Check, inline source names (TUTORIAL.md line 203, README Step 6 "What this chatflow adds")

Observed: the PDF name was shown inline in 5 of 5 in-scope answers (Q1, Q2, Q2b, Q3, Q4), not "about 3 of 5". Correct answers: 4/5. Same as walkthrough-3 FIX 37.

Exact replacement text (TUTORIAL.md line 203):

```
- Answers name the source PDF inline (5 of 5 in-scope answers in the reference run, for example "Sumber: SPP-Pendaftaran-Wisuda.pdf"). About 3 to 4 of 5 in-scope answers are correct (reference run 4/5; Q4 stays partial). Out-of-scope refusals work, and no <think> text is shown.
```

Exact replacement text (README Step 6, second bullet under "What this chatflow adds"):

```
- A template node adds [Sumber: file], so answers name the source PDF inline (5 of 5 in-scope answers in the reference run, 0 of 5 for the plain chatbot).
```

## Observations that are not FIX (no change needed)

- The chatflow app icon shows the text "lon" instead of an emoji (cosmetic, from the DSL).
- The screenshots show empty boxes where emoji icons would render, because the headless browser has no emoji font.
- The 300/50 answers cite a raw file id (for example "file 620abc57...") instead of the PDF name. This is model behaviour on small chunks.
- The auto-name of the first Knowledge Base is STANDAR-PELAYANAN-..., the tutorial example says SPP-Pendaftaran-Wi... (the tutorial says "for example").
- Tutorial S2 40-60 says the chatbot "may answer with an invented duration". This run it refused instead. Both count as FAIL.
- The DL chatflow Knowledge Retrieval and Add source names nodes overlap on the canvas, as the tutorial warns.
