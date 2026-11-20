# Reference instance inventory (Dify 1.19.0 at http://localhost:18080, login poc@example.com / POC / Poc12345!)

Source queries: apps joined to datasets, and `select name, indexing_technique from datasets;` (all KBs are economy).

## Apps

Renamed on 2026-11-17 from DL chatflow C-gpt-oss-120b-k5-r2 to Asisten Layanan Akademik (Chatflow).

| App | Mode | Knowledge Base | Tutorial slot | In-scope score |
|---|---|---|---|---|
| Asisten Layanan Akademik | chat | Dokumen Akademik (800-100) | S1 55-80, 80-105, S2 85-105 | 2/5 (walkthrough-5, 2026-11-20); 3/5 earlier |
| Asisten Layanan Akademik (300-50) | chat | Dokumen Akademik (300-50) | S2 15-40 (bad-settings demo; renamed from the duplicate default name, FIX row 24) | 1/5 (walkthrough-5, 2026-11-20); 2/5 earlier |
| Asisten Layanan Akademik (Chatflow) | advanced-chat | Dokumen Akademik (800-100) | S2 60-85, 85-105 | 2/5 (walkthrough-5, 2026-11-20); 4/5 earlier |

## Knowledge Bases

| Knowledge Base | Indexing | Chunk / overlap / Top K | Tutorial slot |
|---|---|---|---|
| Dokumen Akademik (800-100) | economy | 800 / 100 / 5 (33 segments; lowercase keywords added to the STANDAR doc Chunk-01) | S1 35-55, S2 40-60 |
| Dokumen Akademik (300-50) | economy | 300 / 50 / 8 (95 segments) | S2 15-40 |

Public web app codes: chatbot SK9IACySHOGqozAI, 300-50 copy G2ZFSpJevkEKBgzQ, chatflow bKih39C0CloRaNvQ (http://localhost:18080/chat/<code>).
