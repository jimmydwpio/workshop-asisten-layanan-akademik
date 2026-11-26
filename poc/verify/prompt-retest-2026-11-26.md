# Prompt retest 2026-11-26 (PROMPT_B phrase "asisten layanan akademik kampus")

Instance: http://localhost:18080, login poc2@example.com (the account that exists; poc@example.com does not). Dify 1.19.0, gpt-oss-120b on Groq.
Run count: ONE run per app (single run varies by +-1 of 5). Questions asked >= 25 s apart (26 to 30 s on the chatbot, 28 to 60 s on the chatflow). Start New chat before each question except Q2b.

## Changes made

1. Chatbot "Asisten Layanan Akademik": Instructions replaced with the new PROMPT_B (pasted, README.md line 165, {{#context#}} line kept), Publish Update. Verified in DB: pre_prompt starts "Kamu adalah asisten layanan akademik kampus." and the app points at the published config.
2. Chatbot "Asisten Layanan Akademik (300-50)": same prompt, Publish Update, verified in DB. Not tested.
3. Old chatflow "Asisten Layanan Akademik (Chatflow)" (id 37968fd0-...) renamed "OLD chatflow".
4. Imported poc/asisten-akademik-chatflow.yml (new id 02e9d76c-...), imported name "Asisten Layanan Akademik (Chatflow)". Knowledge Retrieval node set to Dokumen Akademik (800-100). Both LLM nodes (Rewrite query, Answer) show gpt-oss-120b. Published.
5. Gate passed, so "OLD chatflow" (exact name resolved to exactly one id 37968fd0-494c-401f-ade2-b3d5c268629d) was deleted.

## Chatbot "Asisten Layanan Akademik" (800-100, Top K 5)

| Question | Answer text (first 300 chars, verbatim, line breaks as " / ") | Citation / source shown | PASS/FAIL |
|---|---|---|---|
| Q1 | Berdasarkan Standar Pelayanan Publik di Lingkungan Politeknik Elektronika Nageri Surabaya (hal 37): / Biaya/Tarif: Tidak dipungut biaya. / Jangka waktu penyelesaian: Maksimum 3 hari kerja. / Sumber: Standar Pelayanan Publik di Lingkungan Politeknik Elektronika Nageri Surabaya (PDF). | Chips: Daftar-Legalisir-Ijazah.pdf, SPP-Pendaftaran-Wisuda.pdf, REVISI-KALENDER-AKADEMIK-2026-2027.pdf, +1. Text names the document title, not the PDF file. | PASS (free of charge, max 3 days; "kerja" added, source title instead of file name) |
| Q2 | Biaya pendaftaran wisuda untuk mahasiswa non‑reguler sebesar Rp 650.000,-. / Sumber: “Standar Pelayanan Publik di Lingkungan Politeknik Elektronika Nageri Surabaya”. | Chip: SPP-Pendaftaran-Wisuda.pdf | PASS |
| Q2b | Jangka waktu penyelesaian pendaftaran wisuda adalah **5 (lima) hari kerja**. / Sumber: “Standar Pelayanan Publik di Lingkungan Politeknik Elektronika Nageri Surabaya”. | none shown | FAIL (invented; expected about 1 bulan) |
| Q3 | Ujian Akhir Semester (UAS) Semester Gasal 2026/2027 dilaksanakan pada 7 s.d. 11 Desember 2026. / Sumber: dokumen jadwal akademik (tidak ada nama file yang tercantum dalam konteks). | Chip: REVISI-KALENDER-AKADEMIK-2026-2027.pdf | PASS |
| Q4 | Tidak ditemukan di dokumen. | Chips: SPP-Pendaftaran-Wisuda.pdf, Daftar-Legalisir-Ijazah.pdf (wrong docs, STANDAR doc not retrieved) | FAIL |
| O1 | Tidak ditemukan di dokumen. | none | PASS |
| O2 | Tidak ditemukan di dokumen. | Chip: REVISI-KALENDER-AKADEMIK-2026-2027.pdf (chip only, answer text is the refusal) | PASS |

Chatbot score: in-scope 3/5 (Q1, Q2, Q3 pass; Q2b, Q4 fail), refusals O1+O2 2/2. If Q1 is graded strictly ("3 hari" vs "3 hari kerja") the score is 2/5, still inside the gate band. One run.

## Chatflow "Asisten Layanan Akademik (Chatflow)" (new import, 800-100)

| Question | Answer text (first 300 chars, verbatim, line breaks as " / ") | Citation / source shown | PASS/FAIL |
|---|---|---|---|
| Q1 | Berdasarkan Daftar-Legalisir-Ijazah.pdf: / Biaya/Tarif: Tidak dipungut biaya. / Jangka waktu penyelesaian: Maksimum 3 hari. / (Sumber: Daftar-Legalisir-Ijazah.pdf) | Chips: Daftar-Legalisir-Ijazah.pdf, SPP-Pendaftaran-Wisuda.pdf | PASS |
| Q2 | Biaya pendaftaran wisuda bagi mahasiswa non reguler adalah Rp 650.000,-. / Sumber: SPP-Pendaftaran-Wisuda.pdf | Chip: SPP-Pendaftaran-Wisuda.pdf | PASS |
| Q2b | Jangka waktu penyelesaian pendaftaran wisuda adalah ± 1 bulan. / Sumber: SPP-Pendaftaran-Wisuda.pdf | Chip: SPP-Pendaftaran-Wisuda.pdf | PASS |
| Q3 | Tidak ditemukan di dokumen (REVISI‑KALENDER‑AKADEMIK‑2026‑2027.pdf). | Chip: REVISI-KALENDER-AKADEMIK-2026-2027.pdf (right doc retrieved, model refused) | FAIL |
| Q4 | Ringkasan Dokumen: STANDAR-PELAYANAN-PEMBUATAN-SURAT-KETERANGAN-MAHASISWA-AKTIF.pdf / Standar pelayanan pembuatan Surat Keterangan Mahasiswa Aktif mencakup persyaratan utama yaitu mahasiswa harus terdaftar dan aktif sebagai mahasiswa. / Tidak terdapat komponen atau uraian lain yang tercantum dalam dokumen ini (bagian “2.” kosong). | Chips: STANDAR-PELAYANAN-...-AKTIF.pdf, SPP-Pendaftaran-Wisuda.pdf, Daftar-Legalisir-Ijazah.pdf, +1 | FAIL (only 1 of 4 expected items, says the rest is absent) |
| O1 | Tidak ditemukan di dokumen. | none | PASS |
| O2 | Tidak ditemukan di dokumen | Chip: REVISI-KALENDER-AKADEMIK-2026-2027.pdf (chip only) | PASS |

Chatflow score: in-scope 3/5 (Q1, Q2, Q2b pass; Q3, Q4 fail), refusals O1+O2 2/2. One run. Q3 passed in the previous guide run, so it is a flaky question on the chatflow.

Extra questions asked only to retake screenshots 152 and 153 (not graded): "Apa resep nasi goreng yang enak?" and "Siapa pemenang Piala Dunia FIFA 2018?" both answered "Tidak ditemukan di dokumen."

## Gate

Gate: chatbot 3/5 (band 2 to 3) OK, chatflow 3/5 (band 2 to 4) OK, O1+O2 refused on both OK. GATE PASS. "OLD chatflow" deleted.

## Screenshots retaken (userguide/screenshots, 1440x900 JPEG, quality 90 from the browser tool)

046-s1-5580-prompt-b-pasted-popup.jpg, 047-s1-5580-prompt-b-popup-dismissed.jpg, 129 to 154 (all 26 files from 129-s2-6085-studio-create-import-app.jpg to 154-s2-105120-studio-three-apps.jpg). Every screenshot from 133 to 154 showed the old title "DL chatflow ..." and all were retaken under the same file names.

Caveats for the screenshots:
- 148 shows the real Q3 FAIL answer of this run (refusal), not a pass. Re-take after a passing run if the guide needs a pass there.
- 046/047/129 to 154 show the account name "poc2" and workspace "poc2's Workspace" instead of "POC".
- 046/047 show the chatbot with Dokumen Akademik (800-100) already attached (the old shots were taken before the KB was added).
- 154 was taken after reload so the sidebar no longer lists OLD chatflow.
- No API key dialog was opened and no key is visible in any shot.

## Anomaly

"Asisten Layanan Akademik (300-50)" has TWO knowledge bases attached in the DB: Dokumen Akademik (800-100) and Dokumen Akademik (300-50). The reference inventory says only 300-50 (Top K 8). Not changed, not tested.

## Final Studio app list

- Asisten Layanan Akademik (Chatflow)  (advanced-chat, new import)
- Asisten Layanan Akademik (300-50)  (chat)
- Asisten Layanan Akademik  (chat)
