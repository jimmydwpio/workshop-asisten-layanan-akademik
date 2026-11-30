# Semantic search shots, Part 1 (2026-11-30)

Dify 1.19.0 at http://localhost:18080, account POC. All shots 1440x900 JPEG q80, red outline on the target, saved in userguide/screenshots/. No key text in any shot (only the placeholder, rendered as dots).

## Part 1

Undo before shooting (no screenshots): Integrations > Model Provider > Gemini card > Configure > API KEYS list > trash icon next to "gemini" > dialog "Confirm deletion?" (Cancel, Delete) > Delete. Then Gemini card "..." menu (View on Marketplace, Remove) > Remove > dialog "Remove integration", "Would you like to remove Gemini integration?" (Cancel, Confirm) > Confirm. Plugin list afterwards: only langgenius/groq 0.0.20. Gemini gone from Model Provider.

| file | what it shows | exact UI labels seen |
|---|---|---|
| 128a-s2-4060-marketplace-search-gemini.jpg | Marketplace, search box "Gemini", 75 results, outline on the first card | Dify Marketplace; search "Gemini"; tabs Plugins / Templates; filters All Tags, All, Models, Tools, Data Source, Agent Strategy, Triggers, Extensions; "75 results", "Sort by Most Popular"; card "Gemini", "by langgenius", "938,175 installs", tag MODEL, text "Google's Gemini model." (other cards: Gemini Image, Nano Banana Text2Image, Gemini Video are TOOL, not the one to pick) |
| 128b-s2-4060-gemini-install-hover.jpg | Pointer over the Gemini card, Install and Details buttons appear, outline on Install | buttons "Install" (blue) and "Details" |
| 128c-s2-4060-gemini-install-dialog.jpg | Install dialog, outline on Install | title "Install Integration"; "About to install the following integration"; MODEL; "Gemini", "Verified by Dify", version 0.9.16, "langgenius / gemini", "Google's Gemini model."; buttons "Cancel", "Install"; close X |
| 128d-s2-4060-gemini-install-success.jpg | Success dialog (appears about 5 s after Install), outline on Close | title "Installation successful"; "The integration has been installed successfully."; same plugin card; button "Close" |
| 128e-s2-4060-gemini-add-api-key-button.jpg | Integrations > Model Provider, Gemini card under a "Configuration required" heading, outline on Add API Key | left nav: Integrations > Model Provider; GroqCloud card above (groq, Configure); heading "Configuration required"; card "Gemini" version 0.9.16, tags LLM, TEXT EMBEDDING; "API key required"; blue button "Add API Key"; hint "Set up api-key or add model to use"; "Install model providers" list below |
| 128f-s2-4060-gemini-add-api-key-popover.jpg | After the first click on Add API Key, a popover opens, outline on its Add API Key button | popover text "No API keys configured yet", "Add an API key to start using your own model credentials."; button "Add API Key" (second click needed, same as Groq) |
| 128g-s2-4060-gemini-api-key-dialog.jpg | Empty API Key dialog, outline on Authorization Name | title "API Key Authorization Configuration"; "After configuring credentials, all members within the workspace can use this model when orchestrating applications."; fields "Authorization Name" (placeholder "Please enter"), "API Key *" (placeholder "Enter your API Key"), "Base URL" (placeholder "Enter your Base URL"), "Files URL" (placeholder "Enter the Local FILES URL prefix to get better upload performance"), "Enable request metadata" (Disabled); link "Get your API Key from Google"; buttons "Cancel", "Save"; footer "Your API KEY will be encrypted and stored using PKCS1_OAEP technology." |
| 128h-s2-4060-gemini-api-key-filled-masked.jpg | Dialog with Authorization Name "gemini" and the placeholder key, outline on the API Key field. Field is input type=password and shows dots | same labels as 128g; Authorization Name = gemini; API Key shown as dots |

Differences from the Groq dialog (shot 012): Gemini has no "Attach Dify app_id as request headers" field. It has Base URL, Files URL and "Enable request metadata" instead. Link text is "Get your API Key from Google".

Plugin facts: card name "Gemini" (by langgenius, MODEL), plugin id langgenius/gemini, version 0.9.16, provider id langgenius/gemini/google. The Model Provider card is also named "Gemini". Marketplace description: "Google's Gemini model.".

Final state: dialog closed with Cancel. Checked through the console API: provider langgenius/gemini/google custom_configuration status "no-configure", 0 credentials. Nothing saved.

PAUSED BEFORE KEY SAVE

## Part 2 (2026-11-30)

State at start: Gemini plugin installed, key saved (not touched or shown), Groq configured. Shots 128i to 128x are new (16 files). 120, 121, 127, 128, 154 were retaken with the same names. All 1440x900 JPEG q80, red outline on the target. No key text in any shot.

KB built: Dokumen Akademik (Semantic), id 87aac5be-1cd0-41b1-af19-0a0045b537f0, 4 documents all Available, 33 segments (same count as 800-100). Copy app: Asisten Layanan Akademik (Semantic), id 7a711a1b-4c3f-4617-8e19-2fa42121ee21, web app code RksyN9zwpAPAEwwX.

| file | step | what it shows | exact UI labels seen |
|---|---|---|---|
| 128i-s2-4060-gemini-provider-configured.jpg | 1 | Integrations > Model Provider, Gemini card configured, outline on it | left nav "Integrations", "Model Provider"; card "Gemini" 0.9.16, tags LLM, TEXT EMBEDDING; status dot "gemini", button "Configure", "Show Models"; GroqCloud card above; no "Configuration required" heading any more |
| 128j-s2-4060-semantic-pdfs-uploaded-next.jpg | 2 | Knowledge > Create > Create a ready-to-use knowledge base > Import from file, 4 PDFs listed, outline on Next | menu items "Create a ready-to-use knowledge base", "Build a custom knowledge base", "Connect to an External Knowledge Base"; Data Source tiles "Import from file", "Sync from Notion", "Sync from website"; "Upload file"; step bar "DATA SOURCE", "DOCUMENT PROCESSING", "EXECUTE & FINISH"; button "Next"; link "I want to create an empty Knowledge" |
| 128k-s2-4060-semantic-chunk-settings-800-100.jpg | 2 | Chunk Settings General, Delimiter \n\n, Maximum chunk length 800, Chunk overlap 100, outline on the three fields | "Chunk Settings"; modes "General", "Parent-child"; "Delimiter"; "Maximum chunk length" (characters); "Chunk overlap" (characters); "Text Pre-processing Rules"; "Summary Auto-Gen"; "Preview Chunk", "Reset". Defaults on this build: Delimiter \n, Maximum chunk length 1,024, Chunk overlap 50 |
| 128l-s2-4060-semantic-embedding-model-list.jpg | 2 | Embedding Model dropdown open, outline on gemini-embedding-2 | search box "Search model"; group header "Gemini" with status dot "gemini"; options "gemini-embedding-001", "gemini-embedding-2-preview", "gemini-embedding-2"; below "From Marketplace" (OpenAI, Anthropic, xAI, DeepSeek, Tongyi), "Discover more in Marketplace", "Model Provider Settings". Pick exactly gemini-embedding-2 (not the -preview) |
| 128m-s2-4060-semantic-index-high-quality-gemini.jpg | 2 | Index Method High Quality plus Embedding Model gemini-embedding-2, outline around both | "Index Method"; options "High Quality" (badge "RECOMMEND") and "Economical"; warning "Once finishing embedding in High Quality mode, reverting to Economical mode is not available."; heading "Embedding Model" with link "Learn more about multimodal retrieval."; selector shows "gemini-embedding-2" (before choosing: empty box with orange warning triangle); a blue banner "Let images participate in retrieval" with X can be ignored |
| 128n-s2-4060-semantic-retrieval-vector-topk-5.jpg | 2 | Retrieval Setting Vector Search, Rerank Model off, Top K 5, outline on the Vector Search card | "Retrieval Setting"; options "Vector Search", "Full-Text Search", "Hybrid Search" (badge "Recommend"); inside Vector Search: toggle "Rerank Model" (off), "Top K" (default 3, set to 5), toggle "Score Threshold" (off, 0.5); buttons "Previous step", "Save & Process" |
| 128o-s2-4060-semantic-embedding-done.jpg | 2 | Step 3, all 4 PDFs with green check, outline on the list | "Knowledge created"; auto name "STANDAR-PELAYANAN-..."; "EMBEDDING COMPLETED"; summary rows Chunking Setting Custom, Maximum Chunk Length 800, Text Preprocessing Rules, Index Method High Quality, Retrieval Setting Vector Search; buttons "Access the API", "Go to document" |
| 128p-s2-4060-semantic-kb-renamed.jpg | 3 | Knowledge list, card "Dokumen Akademik (Semantic)" with full name, tags GENERAL, HQ · VECTOR and MULTIMODAL, outline on the whole card | Settings > "Name & Icon" field set to Dokumen Akademik (Semantic), Save (toast "Modified successfully"); inside the KB the header is truncated to "Dokumen Akad...", so the list card is the shot; 4 documents status "Available" |
| 128q-s2-4060-semantic-retrieval-q2b-hits.jpg | 4 | Retrieval Testing, original Q2b, 5 hits, outline on first hit | "Retrieval Test", "SOURCE TEXT", badge "VECTOR SEARCH", "Test", "Records", "5 Retrieved Chunks", each hit shows "Chunk-NN", characters, "SCORE 0.xx", file name, "OPEN" |
| 128r-s2-4060-semantic-retrieval-q4-hits.jpg | 4 | Retrieval Testing, full Q4 sentence, outline on the two STANDAR hits | same labels as 128q |
| 128s-s2-4060-semantic-app-duplicate-dialog.jpg | 5 | Studio, card "..." > Duplicate dialog, name typed, outline on name field | dialog "Duplicate App", "App icon & name", buttons "Cancel", "Duplicate" |
| 128t-s2-4060-semantic-copy-retrieval-top-k-5.jpg | 5 | Copy app, Knowledge > Retrieval Setting dialog, outline on Top K 5 | dialog "Retrieval Setting", "Multi-path retrieval is used by default...", "RERANK SETTING", tabs "Weighted Score" (selected, SEMANTIC 1.0 / 0 KEYWORD) and "Rerank Model", "Top K" 5, "Score Threshold" off, "Cancel", "Save" |
| 128u-s2-4060-semantic-copy-kb-only-semantic.jpg | 5 | Copy app Knowledge panel with only Dokumen Akademik (Semantic) (tag "HQ · VECTOR"), outline on it | panel "Knowledge" with "Retrieval Setting" and "Add"; row Dokumen Akademik (Semantic) HQ · VECTOR; "METADATA FILTERING" Disabled |
| 128v-s2-4060-semantic-copy-published.jpg | 5 | Publish menu after Publish Update, outline on Open web app | menu "Latest Published", "Published in a few seconds", "Restore" (greyed), greyed "Published", "Up to date", "Open web app", "Access Point", "Publish to Marketplace". A toast "Success" shows for about 4 s after Publish Update and is not in this shot |
| 128w-s2-4060-semantic-webapp-q2b-answer.jpg | 6 | Copy web app, Q2 then Q2b in the same chat, outline on the Q2b answer | "Start New chat", "Thought(0.1s)", "CITATIONS" |
| 128x-s2-4060-semantic-webapp-q4-answer.jpg | 6 | Copy web app new chat, full Q4 sentence, outline on the answer | table "Aspek / Isi Ringkasan" |
| 120-s2-4060-chatbot-type-rephrased-q2b.jpg | 7 retake | MAIN chatbot web app, Start New chat, "Berapa lama Pendaftaran Wisuda?" typed, outline on input bar | "Start New chat", placeholder "Talk to Asisten Layanan Akademik" |
| 121-s2-4060-chatbot-rephrased-q2b-answer.jpg | 7 retake | answer "± 1 bulan" with citation SPP-Pendaftaran-Wisuda.pdf (no outline, as before) | "Thought(0.4s)", "CITATIONS" |
| 127-s2-4060-retrieval-type-q2b-rephrased.jpg | 7 retake | Retrieval Testing on Dokumen Akademik (800-100), query typed, outline on text box and Test | badge "INVERTED INDEX", "Test" |
| 128-s2-4060-retrieval-q2b-rephrased-hits.jpg | 7 retake | same, after Test: 2 hits, outline on first hit Chunk-03 (SPP-Pendaftaran-Wisuda.pdf, text contains "3 Jangka Waktu Penyelesaian ± 1 bulan") | "2 Retrieved Chunks", keyword chips under each hit (inverted index) |
| 154-s2-105120-studio-three-apps.jpg | 7 retake | Studio with 4 apps, all robot icons (file name unchanged) | cards: Asisten Layanan Akademik (Semantic), (Chatflow), (300-50), Asisten Layanan Akademik; "WEB APPS" list shows 4 entries |

### Answers and results

Retrieval Testing on Dokumen Akademik (Semantic), Vector Search Top K 5:
- Q2b original "Kalau begitu, berapa lama jangka waktu penyelesaian pendaftaran wisuda tersebut?": 5 hits. First hit SPP-Pendaftaran-Wisuda.pdf Chunk-03, score 0.78, text contains "3 Jangka Waktu Penyelesaian ± 1 bulan". Then SPP Chunk-02 0.74, SPP Chunk-01 0.70, REVISI-KALENDER Chunk-12 0.66, Chunk-13 0.66. YES, first hit is the SPP chunk with "± 1 bulan".
- Q4 full sentence "Ringkas dokumen Standar Pelayanan Pembuatan Surat Keterangan Mahasiswa Aktif.": 5 hits. STANDAR-PELAYANAN-...pdf Chunk-01 0.86 (first), Chunk-02 0.72 (contains online.mis.pens.ac.id and the signature step), SPP-Pendaftaran-Wisuda.pdf Chunk-06 0.70, Daftar-Legalisir-Ijazah.pdf Chunk-01 0.68, Chunk-03 0.67. YES, STANDAR doc is in the hits, 2 of 5 and ranked 1st and 2nd.

Copy app Asisten Layanan Akademik (Semantic), Top K 5 (Weighted Score, semantic 1.0), web app:
- Q2 "Berapa biaya pendaftaran wisuda untuk mahasiswa non reguler?": "Biaya pendaftaran wisuda untuk mahasiswa non-reguler adalah **Rp 650.000,-**. Sumber: Standar Pelayanan Publik di Lingkungan Politeknik Elektronika Nageri Surabaya (halaman 34, bagian "Biaya/Tarif")." Citations SPP-Pendaftaran-Wisuda.pdf, REVISI-KALENDER-AKADEMIK-2026-2027.pdf.
- Q2b original, same chat: "Jangka waktu penyelesaian proses pendaftaran wisuda adalah **± 1 bulan**. Sumber: Standar Pelayanan Publik di Lingkungan Politeknik Elektronika Nageri Surabaya (bagian "Jangka Waktu Penyelesaian")." Citations SPP-Pendaftaran-Wisuda.pdf, REVISI-KALENDER-AKADEMIK-2026-2027.pdf. PASS.
- Q4 full sentence, new chat: "Ringkasan Standar Pelayanan Pembuatan Surat Keterangan Mahasiswa Aktif" table. Persyaratan: terdaftar dan aktif sebagai mahasiswa. Prosedur: layanan melalui portal online.mis.pens.ac.id, mahasiswa entry data, cetak hasil atau kirim PDF ke staf BAK, tanda tangan pejabat yang berwenang, surat diserahkan/dikirim kembali. Also SDM, Pengawasan Internal, Jumlah Pelaksana ± 9 orang, Jaminan Pelayanan. Citations STANDAR-PELAYANAN-PEMBUATAN-SURAT-KETERANGAN-MAHASISWA-AKTIF.pdf, SPP-Pendaftaran-Wisuda.pdf, +1. PASS (requirement, online.mis.pens.ac.id, official signature all present). Quirk: the end of the answer says "Sumber dokumen: Tidak ditemukan di dokumen (tidak ada nama file PDF yang tercantum dalam konteks yang diberikan)" although the citation chips list the STANDAR file.
- Run count: 1 run each. Single runs vary by +-1 of 5.

Part 7 retakes (main chatbot, Economical 800-100 KB):
- "Berapa lama Pendaftaran Wisuda?" (new chat): "Penyelesaian pendaftaran wisuda diperkirakan memakan waktu **± 1 bulan**. Sumber: "Standar Pelayanan Publik di Lingkungan Politeknik Elektronika Nageri Surabaya 33"." Citation SPP-Pendaftaran-Wisuda.pdf. Expected ± 1 bulan: YES.
- Retrieval Testing on Dokumen Akademik (800-100), same query: 2 hits, first SPP-Pendaftaran-Wisuda.pdf Chunk-03 (text has "± 1 bulan"), second SPP Chunk-01. Expected: YES.

### Facts and quirks seen

- The duplicate of the chatbot is already published: its menu reads "Publish Update" (not "Publish"), the top-right button reads "Publish".
- Adding the HQ vector KB to a copy that still has the Economical KB auto-opens a "Retrieval Setting" dialog asking for a Rerank model (orange text "The Rerank model is required for mixture of high quality and economical knowledge bases."). Cancel it, trash the 800-100 row first, then open Retrieval Setting. With only the Semantic KB attached, the dialog is "Weighted Score" (SEMANTIC 1.0, 0 KEYWORD), Top K already 5, Score Threshold off.
- The copy's web app title is "Asisten Layanan Akademik" (site title copied from the original), not "(Semantic)".
- The KB auto-name after upload in the order Daftar-Legalisir, SPP, REVISI, STANDAR is "STANDAR-PELAYANAN-...".
- Retrieval Testing needs the textarea spellcheck off and a page reload for a clean result panel (red squiggles and stale hits otherwise).
- Records list on 800-100 now has 5 pages of earlier queries (04:47 to 05:08), visible in 127 and 128.

DB proof (published links, checked after the run):
```
Asisten Layanan Akademik|Dokumen Akademik (800-100)
Asisten Layanan Akademik (300-50)|Dokumen Akademik (300-50)
Asisten Layanan Akademik (Chatflow)|Dokumen Akademik (800-100)
Asisten Layanan Akademik (Semantic)|Dokumen Akademik (Semantic)
```
The copy links only Dokumen Akademik (Semantic).
