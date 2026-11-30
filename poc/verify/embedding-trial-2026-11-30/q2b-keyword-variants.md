# Q2b keyword variants: hit-testing (no LLM)

Method: POST /console/api/datasets/<id>/hit-testing, search_method keyword_search, top_k 5, no rerank, no score threshold. Both KBs are economy index.
KB ids: Dokumen Akademik (800-100) = 30fdd793-b802-4dd8-83a3-b4df8a177b06; Trial Keyword (800-100) = ae7e703a-8ab4-4285-970d-4c907b6d30dd.
"SPP+bulan found?" = a hit from SPP-Pendaftaran-Wisuda.pdf whose content contains "bulan" (case-insensitive).

| query | KB | hits | SPP+bulan found? |
|---|---|---|---|
| a "Kalau begitu, berapa lama jangka waktu penyelesaian pendaftaran wisuda tersebut?" | Dokumen Akademik (800-100) | 0 | no |
| a "Kalau begitu, berapa lama jangka waktu penyelesaian pendaftaran wisuda tersebut?" | Trial Keyword (800-100) | 0 | no |
| b "berapa lama jangka waktu penyelesaian pendaftaran wisuda" | Dokumen Akademik (800-100) | 0 | no |
| b "berapa lama jangka waktu penyelesaian pendaftaran wisuda" | Trial Keyword (800-100) | 0 | no |
| c "Berapa lama Jangka Waktu Penyelesaian Pendaftaran Wisuda?" | Dokumen Akademik (800-100) | 2 | yes (rank 1) |
| c "Berapa lama Jangka Waktu Penyelesaian Pendaftaran Wisuda?" | Trial Keyword (800-100) | 2 | yes (rank 1) |
| d "Jangka Waktu Penyelesaian Pendaftaran Wisuda" | Dokumen Akademik (800-100) | 2 | yes (rank 1) |
| d "Jangka Waktu Penyelesaian Pendaftaran Wisuda" | Trial Keyword (800-100) | 2 | yes (rank 1) |
| e "JANGKA WAKTU PENYELESAIAN PENDAFTARAN WISUDA" | Dokumen Akademik (800-100) | 0 | no |
| e "JANGKA WAKTU PENYELESAIAN PENDAFTARAN WISUDA" | Trial Keyword (800-100) | 0 | no |
| f "Berapa lama Pendaftaran Wisuda?" | Dokumen Akademik (800-100) | 2 | yes (rank 1) |
| f "Berapa lama Pendaftaran Wisuda?" | Trial Keyword (800-100) | 2 | yes (rank 1) |
| g "Wisuda" | Dokumen Akademik (800-100) | 1 | no (rank 1 is SPP chunk without "bulan") |
| g "Wisuda" | Trial Keyword (800-100) | 1 | no (rank 1 is SPP chunk without "bulan") |

Notes:
- Both KBs give the same hit count and the same document and "bulan" pattern for every query (chunk-level identity was not compared).
- Queries a, b and e return 0 hits. Queries c, d and f return the SPP chunk containing "bulan" at rank 1.
- Query g returns one hit, the SPP document, but that chunk does not contain "bulan".

## Keywords stored for the SPP chunk containing "bulan" (KB Dokumen Akademik (800-100))

Segment id 83fff15b-9b07-48b9-83c5-4f3f7088bf5a, position 3 (content has "3 Jangka Waktu Penyelesaian ± 1 bulan").

keywords: ["file", "Form", "localhost", "http", "Pendaftaran", "image", "18080", "files", "preview", "Mahasiswa"]

Observation: none of the stored keywords is "wisuda", "jangka", "waktu", "penyelesaian" or "bulan". The keywords are auto-extracted noise (URL fragments from the image links, "Form", "file"). The economy keyword index likely matches only on words in this list, which would explain the misses.

## End-to-end check (chatbot)

Date: 2026-11-30. App: "Asisten Layanan Akademik" (exact name, one match). Method: POST /v1/chat-messages, blocking, user "q2b-check", new conversation per question, 30 s gap between calls. A temporary service API key was created for this check and deleted afterwards; its value was kept in memory only.

| # | question | answer (first 300 chars) | retriever_resources document names |
|---|---|---|---|
| 1 | Berapa lama Pendaftaran Wisuda? | Proses pendaftaran wisuda selesai dalam waktu sekitar **± 1 bulan**.   *Sumber: “Standar Pelayanan Publik di Lingkungan Politeknik Elektronika Nageri Surabaya 33”* | SPP-Pendaftaran-Wisuda.pdf, SPP-Pendaftaran-Wisuda.pdf |
| 2 | Berapa lama jangka waktu penyelesaian Pendaftaran Wisuda? | Jangka waktu penyelesaian pendaftaran wisuda adalah sekitar **± 1 bulan**.   *(Sumber: dokumen “Standar Pelayanan Publik di Lingkungan Politeknik Elektronika Nageri Surabaya 33”)* | SPP-Pendaftaran-Wisuda.pdf, SPP-Pendaftaran-Wisuda.pdf |

API key count for this app after deletion: 0 (console list), 0 (api_tokens, type=app).
