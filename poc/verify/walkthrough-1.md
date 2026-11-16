> Browser walkthrough log (Dify 1.19.0, 2026-11-16). Screenshot file names refer to a local run and are not stored in this repo.

# TUTORIAL-VERIFY: Asisten Layanan Akademik (Dify 1.19.0 + Groq)

Tester run on a fresh clone (/home/jimmy/apps/workshop-verify), fresh Dify 1.19.0 stack (project difyverify, port 18080), real headless Chromium 1440x900 driven by Node Playwright. TUTORIAL.md, README.md, rundown.md were not edited. Groq key never printed.

## 1. Summary verdict

**VALID WITH FIXES** (as written, the literal path misses its own Session 1 Check; with ONE added setting plus label fixes it reproduces the POC exactly).

- Rows: **20 PASS / 22 FIX / 2 BLOCKER** (44 rows, section 2).
- Root cause of both BLOCKERs: TUTORIAL.md and README Step 3 never mention the Chunk Settings **Delimiter**. The Dify 1.19.0 default is `\n` (one line = one chunk, tiny fragments); the POC (poc/e2e.py) used `\n\n`. Literal run: in-scope 2/5 (needs 3/5), 2 independent runs (app Top K 4 and 5). Same KB rebuilt with Delimiter `\n\n` as the only change: 3/5 with the identical PASS/FAIL pattern as the POC (Q1, Q2, Q3 pass; Q2b, Q4 fail; O1, O2 refused). Falsifier for this claim was: if `\n\n` did not move the score, the delimiter is not the cause. It moved it 2/5 -> 3/5, so the claim holds for the chatbot. Chatflow (S2 60-85) was not re-run on the `\n\n` KB, so that half is unproven.
- Other main FIXes: Chatbot is hidden under "MORE BASIC APP TYPES"; "Launch" is "Open web app" and opens a dead http://127.0.0.1:3000 link unless `APP_WEB_URL=http://localhost:18080` is added to .env (fix verified); clicking a citation chip shows the chunk text, it does NOT download the PDF (KB document row menu > Download does, with FILES_URL, HTTP 200); the plugin and provider are called "GroqCloud"; the default-model field is "System Reasoning Model" and the model is displayed as "gpt-oss-120b"; Import path is "Create > Import App > From file > Create"; KB names are never set; the S2 replace-KB order bug; the "3/5 -> 1/5" lesson is 3/5 -> 2/5 here.
- Hallucination check: O1, O2 and 2 own off-topic questions were refused 4/4 on chatbot and chatflow. But Q4 summary on the 300/50 bot invented content (e-Form, Rp 75.000), and refusals still show citation chips.

## 2. Step table

| # | Tutorial section + time slot | Tutorial text (short) | Result | What actually happened (exact UI label seen) | Screenshot file | Suggested exact replacement text |
|---|---|---|---|---|---|---|
| 1 | Before: Docker | Install Docker Engine and Compose, verify the daemon works | PASS | docker 27.3.1, compose v2.29.7 work. Tutorial gives no verify command (e.g. `docker run hello-world`). | - | Add: verify with `docker version && docker compose version`. |
| 2 | Before: starter files | Download the workshop starter files | PASS | `git clone` of the repo worked (TUTORIAL.md, README.md, poc/, sample-docs/ present). Tutorial does not state the clone URL or command. | - | Add the exact `git clone <url>` line. |
| 3 | Before: Groq key | Check key lists openai/gpt-oss-120b (curl in README Step 2) | PASS | curl returned openai/gpt-oss-120b, openai/gpt-oss-20b, openai/gpt-oss-safeguard-20b (key not printed). | - | none |
| 4 | Before: clone Dify 1.19.0, token, pull, up -d (README Step 1) | Clone Dify 1.19.0, set DIFY_AGENT_LOCAL_SANDBOX_AUTH_TOKEN, pull, up -d | PASS | All README Step 1 commands ran verbatim (harness: COMPOSE_PROJECT_NAME=difyverify). 15 containers Up in ~1 min, no restart loop. Pull took 4 s because images were already local, so the 8 GB / 40 min claim was NOT measured. | - | none |
| 5 | Before: FILES_URL | Set FILES_URL so citation links work | PASS | FILES_URL=http://localhost:18080 works for Knowledge > document row menu > Download (signed URL host localhost:18080, HTTP 200). See row for S1 55-80: citation chips do NOT produce a download. | 58-S1-55-80-kb-doc-menu | none for this line |
| 6 | Before: /install | On a fresh install, use /install and create the admin account | PASS | Form labels: Email address / Username / Password, button 'Set up'. Account poc@example.com, POC, Poc12345! accepted. After Set up you are already logged in. | 01-S1-0-20-install, 02-S1-0-20-after-setup | Add: 'The install form asks Email address, Username, Password, then Set up.' |
| 7 | S1 0-20 | Open /signin or /install; Log in | PASS | /signin form: Email address, Password, 'Sign in'. Login with poc@example.com / Poc12345! works (after clearing cookies). 'Log in' is the page title, button is 'Sign in'. | 03-S1-0-20-signin, 04-S1-0-20-loggedin | 'Log in' -> 'Sign in' |
| 8 | S1 0-20 | Check: docker compose ps, all Up (15 in the POC) | PASS | 15 containers listed, all Up (api, db_postgres, redis, sandbox, local_sandbox healthy). | - | none |
| 9 | S1 20-35 | Marketplace (left nav): search Groq, then install it (langgenius/groq 0.0.20) | FIX | Left nav 'Marketplace' exists. Search 'Groq' returns card 'GroqCloud' by langgenius (0.0.20). The Install button on the card is only visible on hover. The first install ALWAYS failed on fresh install: 'mkdir /app/storage/assets: permission denied ... failed to save package'; after README Step 2 chown it succeeded ('Installation successful'). | 06-S1-20-35-search-groq, 07-S1-20-35-groq-install-dialog, 08-S1-20-35-install-click, 09-S1-20-35-install-retry | 'Marketplace: search Groq, install the plugin named GroqCloud (langgenius/groq). Before the first install run: docker compose exec -u root plugin_daemon chown -R 1001:1001 /app/storage' (make the chown a required step, not 'if it fails'). |
| 10 | S1 20-35 | Integrations > Model Provider > Groq: paste your API key | FIX | Path correct. Provider card is titled 'GroqCloud', not 'Groq'. Need 2 clicks: 'Add API Key' (opens popover 'No API keys configured yet') then 'Add API Key' again. Dialog 'API Key Authorization Configuration' has 'Authorization Name' (placeholder 'Please enter') and 'API Key', button 'Save'. Key saved, card then shows 'groq / Configure / Show Models'. | 10-S1-20-35-integrations, 12-S1-20-35-key-form, 13-S1-20-35-key-saved | 'Integrations > Model Provider > GroqCloud > Add API Key (click it twice: popover, then dialog). Enter any Authorization Name (e.g. groq), paste the key, Save.' |
| 11 | S1 20-35 | Default Models: set the default LLM to openai/gpt-oss-120b | FIX | Button 'Default Models' exists (top of page). The dialog 'Default Model Settings' has no 'default LLM' field; it is called 'System Reasoning Model'. Dropdown lists the model as 'gpt-oss-120b'. Saved OK; warning banner disappears. | 15-S1-20-35-default-models, 17-S1-20-35-default-selected, 18-S1-20-35-default-saved | 'Default Models > System Reasoning Model > gpt-oss-120b > Save' |
| 12 | S1 20-35 | Check: model list shows openai/gpt-oss-120b | FIX | 'Show Models' lists 33 models; the entry is displayed as 'gpt-oss-120b' (LLM CHAT 131K), not 'openai/gpt-oss-120b'. | 14-S1-20-35-show-models | 'The model list (Show Models) shows gpt-oss-120b.' |
| 13 | S1 35-55 | Knowledge, then the create button. Upload 4 PDFs | FIX | Knowledge page (empty state) offers 'Create' dropdown plus 3 cards: 'Create a ready-to-use knowledge base', 'Build a custom knowledge base', 'Connect to an External Knowledge Base'. 'Build a custom...' opens pipeline templates (wrong path). The correct one is 'Create a ready-to-use knowledge base'. 4 PDFs upload fine (limit 5 per batch, 15 MB each); step 1 is 'Import from file', then 'Next'. | 19-S1-35-55-knowledge, 20-S1-35-55-create-page, 22-S1-35-55-uploaded | 'Knowledge > Create > Create a ready-to-use knowledge base > Import from file: upload the 4 PDFs > Next.' |
| 14 | S1 35-55 | Chunk Settings: General. Max chunk length 800. Overlap 100 | FIX | Labels 'General', 'Maximum chunk length' (default 1,024), 'Chunk overlap' (default 50) exist and accept 800/100. BUT the first field 'Delimiter' defaults to `\n` (one line = one chunk). The POC (poc/e2e.py) used separator `\n\n`. With the default, chunks are tiny (Daftar-Legalisir-Ijazah.pdf = 134 chunks, many of 8-60 chars, table rows cut from headers). The tutorial never mentions Delimiter. This is the root cause of the S1 80-105 failures (see experiments). | 23b-S1-35-55-step2-top, 29-S1-35-55-chunks, 69-S2-15-40-RT-300 | 'Chunk Settings: General. Delimiter: replace `\n` with `\n\n`. Maximum chunk length 800 characters. Chunk overlap 100 characters. Leave Text Pre-processing Rules at their defaults.' |
| 15 | S1 35-55 | Index Method: Economical. Retrieval: Inverted Index. Top K 5. Save & Process | PASS | 'Economical' card, 'Inverted Index' (only option), 'Top K' (default 3, accepts 5), 'Save & Process' all as written. All 4 docs 'Embedding completed' in ~10 s. | 24-S1-35-55-b-settings-filled, 26-S1-35-55-processed | none |
| 16 | S1 35-55 | Knowledge Base name (used later as 'Dokumen Akademik (800-100)') | FIX | Tutorial never says to name the KB. UI auto-names it from the last file ('STANDAR-PELAYANAN-...'), and the step-3 'Knowledge name' is not editable there. Later steps reference 'Dokumen Akademik (800-100)' and 'Dokumen Akademik (300-50)' so students cannot find them. Rename works at Knowledge > open KB > Settings > 'Name & Icon' > Save. | 27-S1-35-55-kb-list, 50e-kb-menu | Add to the step: 'After Save & Process, open Settings in the left menu of the Knowledge Base, set Name & Icon to Dokumen Akademik (800-100), Save.' |
| 17 | S1 35-55 | Check: all 4 docs Available; open a document and see chunks | PASS | Documents list shows 4 rows status 'Available'; opening a document shows 'Chunk-01 ...' with keyword tags. | 28-S1-35-55-docs-available, 29-S1-35-55-chunks | none |
| 18 | S1 55-80 | Studio > Create from Blank > Chatbot | FIX | Studio empty state: 'Create from Blank'. Dialog 'Choose an App Type' shows only Workflow and Chatflow; 'Chatbot' is hidden under the collapsed 'MORE BASIC APP TYPES'. Name field placeholder 'Give your app a name'. Later (apps exist) the entry is the 'Create' dropdown > 'Create from Blank'. | 31-S1-55-80-create-blank, 32-S1-55-80-more-types | 'Studio > Create > Create from Blank > expand MORE BASIC APP TYPES > Chatbot > name it > Create.' |
| 19 | S1 55-80 | Model: openai/gpt-oss-120b | PASS | Model selector already shows 'gpt-oss-120b CHAT' (inherited from the default). | 34-S1-55-80-app-created | none |
| 20 | S1 55-80 | Instructions: paste PROMPT_B from README Step 4. Keep {{#context#}} | PASS | Pasted text (insertText) into the INSTRUCTIONS editor; `{{#context#}}` kept; counter shows 410 characters. | 35-S1-55-80-instructions-pasted | Note: type the text by paste, typing '{' by hand opens a variable popup. |
| 21 | S1 55-80 | Knowledge panel: click +, select your Knowledge Base | PASS | Panel 'Knowledge' has button 'Add' (with + icon). Dialog 'Select reference Knowledge' lists KBs by name, then 'Add'. | 36-S1-55-80-knowledge-add, 37-S1-55-80-kb-attached | 'click Add' instead of '+' (optional) |
| 22 | S1 55-80 | (not in tutorial) app-level Retrieval Setting Top K | FIX | App Knowledge > 'Retrieval Setting' defaults to Top K 4 (KB has 5). Tutorial S1 does not set it. Tested Top K 4 vs 5: identical results (see experiments), so cosmetic, but S2 15-40 sets Top K 8 there, so S1 should say the same for consistency. | 39-S1-55-80-app-retrieval-setting | Add: 'Knowledge panel > Retrieval Setting > Top K 5 > Save.' |
| 23 | S1 55-80 | Features: turn on Citations and Attributions | FIX | 'Features Enabled / Manage' opens 'Features'. 'Citations and Attributions' is ALREADY ON by default once a KB is attached (clicking the toggle would turn it off). | 38-S1-55-80-features | 'Features > Manage > confirm Citations and Attributions is ON (it is on by default).' |
| 24 | S1 55-80 | Publish, then Launch | FIX | A blank chatbot is already auto-published; menu shows 'Publish Update' and 'Open web app' (no 'Launch'). 'Open web app' and Access Point show http://127.0.0.1:3000/chat/<code> and the API URL http://127.0.0.1:5001/v1: a dead link (chrome-error). Cause: APP_WEB_URL (and SERVICE_API_URL) not set; README Step 1 sets only FILES_URL. Workaround used: http://localhost:18080/chat/<code> works (HTTP 200). Verified fix: append `APP_WEB_URL=http://localhost:18080` to dify/.env, `docker compose up -d`; then 'Open web app' opens http://localhost:18080/chat/<code> and loads. | 41-S1-55-80-publish-menu, 43-S1-55-80-access-point, 112-S1-55-80-launch-after-APP_WEB_URL | README Step 1 add: `echo "APP_WEB_URL=http://localhost:18080" >> .env`. Tutorial: 'Publish (Publish Update), then Publish menu > Open web app. If it opens 127.0.0.1:3000, set APP_WEB_URL as in README Step 1.' |
| 25 | S1 55-80 | Check: the answer shows a citation chip | PASS | Answers end with a 'CITATIONS' block listing PDF file names as chips (e.g. SPP-Pendaftaran-Wisuda.pdf). NOTE: chips also appear on refusals ('Tidak ditemukan di dokumen'), which can mislead students. | 45-S1-55-80-first-answer, 53-S1-55-80-citation-answer | Add: 'Chips also appear on refusals; judge the answer text, not the chip.' |
| 26 | S1 55-80 | Check: clicking the chip downloads the PDF (needs FILES_URL) | FIX | Clicking or hovering a chip (web app and Studio debug panel) opens a popover with file name, '#N' segment, the retrieved chunk text, and (debug panel) char count/hit count/score. No link, no download. retriever_resources has no URL for upload_file sources. The PDF can be downloaded only from Knowledge > document row '...' menu > Download: signed URL host localhost:18080, HTTP 200, application/octet-stream (so FILES_URL does work). | 54-S1-55-80-citation-popover, 57-S1-55-80-debug-citation-click, 58-S1-55-80-kb-doc-menu | 'Clicking the chip shows the source chunk. To download the PDF use Knowledge > the document row ... menu > Download (this needs FILES_URL).' |
| 27 | S1 80-105 | Ask the 7 questions; Q2 first then Q2b in same chat; record PASS/FAIL | FIX | Chat page works (web app URL). Debug & Preview not used for scoring. Spacing 26 s: no 400/429 errors seen. See section 3 for all answers. | 46-S1-80-105-A-Q1 ... 46-S1-80-105-A-O2 | Wait >= 25 s between questions (Groq 8K TPM) as README Troubleshooting says; add to tutorial. |
| 28 | S1 80-105 | Check: at least 3 of 5 in-scope PASS; O1/O2 refused; Q2b and Q4 known misses | BLOCKER | Following the tutorial literally (default Delimiter, Top K 4 or 5): in-scope = 2/5 (Q2, Q3 pass; Q1 FAIL: answered 'Rp 250.000 / 30 hari kerja', wrong; Q2b FAIL '2 minggu'; Q4 FAIL generic, no URL). Check 'at least 3 of 5' NOT met in 2 independent runs. O1/O2: refused 2/2 PASS. Same KB rebuilt with Delimiter `\n\n` (only change): 3/5 (Q1, Q2, Q3 pass; Q2b, Q4 fail), identical pattern to the POC. | 46-S1-80-105-A-Q1, 48-S1-EXP-B-top5-Q1, 52-S1-EXP-C-delim2-Q1, 70-S2-EXP-RT-C-delim2 | Apply the Delimiter fix in S1 35-55. Then the check is reproducible: 3/5 with Q1 as a PASS. |
| 29 | S1 105-120 | Buffer: fixes and README troubleshooting table | PASS | Rows exercised and confirmed: plugin permission denied (fix works), FILES_URL (works), 'answer says not found but doc has it' (confirmed case-sensitive). Not exercised: sandbox restart, HTTP 400 invalid_param, port 80, <think>. Check 'every student has a PASS/FAIL sheet': N/A (human step). | 08-S1-20-35-install-click | Add troubleshooting row: 'Open web app opens 127.0.0.1:3000 -> set APP_WEB_URL'. |
| 30 | S2 0-15 | Compare Session 1 scores with the POC baseline (Demo Baseline 500-100 vs Asisten Layanan Akademik) | FIX | N/A-fresh-install: the Reference apps 'Demo Baseline 500-100', 'Asisten Layanan Akademik (3/5)', 'Dokumen Akademik (500-100)' do not exist in a fresh install (the POC stack is separate). The tutorial intro says 'Reference in POC (a finished app ... at http://localhost:18080)' but does not say a student on a fresh install will not have these, and the 'POC inventory' table reads as if they exist. Own scores: literal 2/5, delimiter-fixed 3/5. | - | Add under the intro: 'Reference in POC lines only apply to the instructor's POC stack. On a fresh install skip them and use the score table in poc/results.md.' |
| 31 | S2 15-40 | Create a second KB named Dokumen Akademik (300-50), same 4 PDFs, 300/50, Economical, Inverted Index, Top K 8 | FIX | Flow works (same wizard; Top K field accepts 8). Same two gaps as S1: no way to name it in the wizard (rename via Settings > Name & Icon) and Delimiter default `\n` not mentioned (needs `\n\n` to reproduce the POC). | 60-S2-15-40-kb300-settings, 60-S2-15-40-kb300-done | Same text as S1 35-55 with Delimiter `\n\n`, 300, 50, Top K 8, then rename. |
| 32 | S2 15-40 | Duplicate your chatbot (app card menu > Duplicate) | PASS | Studio app card 'More actions for <app>' menu > 'Duplicate' > dialog with name field > Duplicate; opens the copy's Orchestrate page. | 62-S2-15-40-card-menu, 63-S2-15-40-duplicate-dialog, 64-S2-15-40-duplicated | none (optional: 'the ... button at the card's top right') |
| 33 | S2 15-40 | In the copy's Knowledge panel, replace the KB with Dokumen Akademik (300-50), set Top K 8 | FIX | Hover on the KB row shows pencil and trash icons. Order matters: removing the old KB first and then adding the new one brought the old KB back (ended with both KBs, then only the old one after reload; draft not saved). Working order: Add new KB, wait 4 s, trash the old one, then Retrieval Setting > Top K 8 > Save, then Publish Update. Top K field is a text box (type via keyboard). | 65-S2-15-40-kb-hover, 66-S2-15-40-copy-kb300-topk8 | 'Click Add and select Dokumen Akademik (300-50) first, then click the trash icon on the old KB. Retrieval Setting > Top K 8 > Save > Publish Update.' |
| 34 | S2 15-40 | Ask the 7 questions again; Lesson: in-scope 3/5 -> 1/5 | FIX | Literal (default Delimiter): 300/50 K8 = 2/5 (Q2, Q3), same as the literal 800/100 = 2/5, so 'dropped from 3/5 to 1/5' is NOT reproduced. With Delimiter `\n\n` on both: 800/100 = 3/5, 300/50 = 2/5 (Q1 lost: 'Tidak ditemukan'). Direction of the lesson holds, size differs (3 -> 2, not 3 -> 1). Q4 on 300/50 was a HALLUCINATION (invented e-Form, Rp 75.000, 500 layanan per tahun) despite the 'jangan mengarang' prompt. | 67-S2-15-40-K300-Q1, 121-S2-EXP-D-K300-delim2-Q1, 121-S2-EXP-D-K300-delim2-Q4 | 'Expected: 800/100 scores about 3/5; 300/50 scores 1/5 to 2/5 (Q1 is the clearest loss).' |
| 35 | S2 15-40 | Open Retrieval Testing on both KBs, ask Q1, compare hits | FIX | Left menu label 'Retrieval Testing' matches. Query box + button 'Test' (not 'Retrieval Testing'). Results 'N Retrieved Chunks' with chunk ids, char counts, keywords and source file with 'OPEN'. Literal KBs: Q1 hits are 43-92 char fragments (calendar rows, 'sebagai pendataan dan pembuatan ijazah oleh'). With Delimiter `\n\n`: Chunk-01 (791 chars) holds the full legalisasi table. | 68-S2-15-40-RT-800, 69-S2-15-40-RT-300, 70-S2-EXP-RT-C-delim2 | 'Retrieval Testing (left menu) > type Q1 > Test.' |
| 36 | S2 40-60 | Fix Q4: open the chunk with the title keywords; edit KEYWORDS, add surat, keterangan, mahasiswa, aktif; Save | PASS | Literal KB: Chunk-01 'STANDAR PELAYANAN PEMBUATAN SURAT KETERANGAN MAHASISWA AKTIF' has KETERANGAN, SURAT, STANDAR, PEMBUATAN, PELAYANAN, AKTIF, MAHASISWA. Click chunk > 'Edit Chunk' panel > KEYWORDS (tags with x, field 'Add keyword', Enter adds) > 'Save' (Ctrl S). 4 lowercase tags added, saved (11 tags). Note: with Delimiter `\n\n` this title chunk does not exist separately. | 72-S2-40-60-chunk-open, 73-S2-40-60-keywords-added, 74-S2-40-60-keywords-saved | Add: 'in the Edit Chunk panel find KEYWORDS, type each word in Add keyword, press Enter, then Save.' |
| 37 | S2 40-60 | Open Retrieval Testing; run the Q4 and Q2b wordings. Check: the correct document appears | FIX | Q4 full wording ('Ringkas dokumen Standar Pelayanan ... Aktif.'): SKMA document does NOT appear (hits: Daftar-Legalisir, SPP-Wisuda). It does appear for the lowercase `surat keterangan mahasiswa aktif` and for `SURAT KETERANGAN MAHASISWA AKTIF`. Q2b rephrase: SPP-Pendaftaran-Wisuda appears (4/5 hits); the chat answer is '2 minggu' (wrong vs expected '± 1 bulan'), matches the tutorial 'not graded'. In chat, Q4 after the edit is still a generic made-up summary without the SKMA citation. | 75-S2-40-60-RT800-Q4, 76-S2-40-60-RT800-Q2b, 79-S2-40-60-RT-variant, 85-S2-40-60-fix-Q4, 85-S2-40-60-fix-Q2r | 'Run Retrieval Testing with `surat keterangan mahasiswa aktif` (lowercase). The full Q4 sentence still misses the document; that is the known limit.' |
| 38 | S2 60-85 | Studio > Import from DSL > From DSL file; choose poc/digital-library-chatflow.yml | FIX | Actual path: Studio > 'Create' dropdown > 'Import App' (App package or DSL file) > dialog 'Import App' with tabs 'From file' / 'From URL' > choose file > 'Create'. Import works; app name becomes 'DL chatflow C-gpt-oss-120b-k5-r2' (not 'Asisten Layanan Akademik (Chatflow)'). Canvas nodes overlap after import (cosmetic). | 90-S2-60-85-create-menu, 92-S2-60-85-dsl-selected, 93-S2-60-85-imported | 'Studio > Create > Import App > From file: choose poc/digital-library-chatflow.yml > Create.' Add: 'the app is named DL chatflow C-gpt-oss-120b-k5-r2.' |
| 39 | S2 60-85 | Open the Knowledge Retrieval node and reselect your KB; check both LLM nodes use Groq model; Publish | PASS | Click node 'KNOWLEDGE RETRIEVAL' (click its left edge, nodes overlap) > panel 'KNOWLEDGE BASE *' > '+' > 'Select reference Knowledge' > Add. Checklist badge '1' clears. 'REWRITE QUERY' and 'ANSWER' LLM nodes already show gpt-oss-120b. 'Publish' (first publish) then status 'Published'. | 94-S2-60-85-kr-node, 95-S2-60-85-kr-select-dialog, 96-S2-60-85-kr-selected, 99-S2-60-85-published | Add: 'click the left edge of the node because nodes overlap after import.' |
| 40 | S2 60-85 | Explain the nodes: Rewrite LLM > Knowledge Retrieval > Template ([Sumber: file]) > answer LLM | PASS | Canvas nodes: START, REWRITE QUERY, KNOWLEDGE RETRIEVAL, ADD SOURCE NAMES, ANSWER (LLM), ANSWER. Rewrite prompt asks for 4-8 keywords in 3 casings (lower, Capital, UPPER), which explains why Q4 retrieval improved. | 93-S2-60-85-imported, 98-S2-60-85-publish-menu | none |
| 41 | S2 60-85 | Check: answers name the PDF inline (3-5 of 5 in-scope); <think> reasoning separated | BLOCKER | Chatflow on the literal KB (800/100, default Delimiter, keyword edit): Q1, Q2, Q3 -> 'Tidak ditemukan di dokumen' (3 false refusals); Q2b -> '± 1 bulan, Sumber: SPP-Pendaftaran-Wisuda.pdf' (PASS, only correct inline file name); Q4 -> partial summary naming STANDAR-PELAYANAN-...pdf, no URL (FAIL, doc now cited as tutorial predicts). Inline file names in 2 of 7 answers. No <think> text. Chatflow was NOT re-run on the Delimiter `\n\n` KB, so whether the 3-5/5 claim holds there is unproven. | 100-S2-60-85-chatflow-Q1, 100-S2-60-85-chatflow-Q2b, 100-S2-60-85-chatflow-Q4 | Apply the Delimiter fix, then re-verify this check. |
| 42 | S2 85-105 | Ask O1 and O2; ask 2 off-topic questions of your own; each reply 'Tidak ditemukan di dokumen' | PASS | O1, O2 refused on chatbot (3 configs) and chatflow. Own questions 'Siapa presiden Amerika Serikat saat ini?' and 'Berikan resep nasi goreng spesial.' refused on chatbot and chatflow (4/4). Caveat: refusals still show CITATIONS chips; Q4 on the 300/50 bot shows invented content for an in-scope summary request. | 110-S2-85-105-offtopic-X1, 111-S2-85-105-offtopic-flow-X2 | Add: 'Q4-style summary requests can still produce invented text; check the answer against the PDF.' |
| 43 | S2 105-120 | Demonstrate the 5 tasks; fill in the checklist | FIX | Tasks 3 (answer from docs), 4 (show source refs: chips, popover with chunk) and 5 (no doc, no invention) work. Task 1 'Search for a paper or thesis on a research topic': the corpus has no papers, so the only valid outcome is 'Tidak ditemukan' (same as O1). Task 2 'Summarize a document': partial or invented (Q4). Tutorial does not tell what a PASS looks like for tasks 1-2. | 46-S1-80-105-A-Q4, 52-S1-EXP-C-delim2-O1 | 'Task 1: with these 4 admin PDFs expect Tidak ditemukan. Task 2: summaries are partial; judge against the PDF.' |
| 44 | Which POC items to keep | Keep/optional/delete table (Studio card menu > Delete) | FIX | N/A-fresh-install: these items exist only in the POC stack. Not exercised. | - | Label the section 'Instructor only (POC stack)'. |

## 3. Test-question tables

Questions asked verbatim from TUTORIAL.md, 26 s apart (no Groq 400/429 seen). Q2b was asked as a follow-up in the same chat as Q2, all others in a fresh chat. Run C and E are my experiments (Delimiter `\n\n`), not tutorial steps. "citation y/n" = a CITATIONS block with file chips was shown.

**Run A (literal: 800/100, default Delimiter, app Top K 4)** (in-scope PASS: 2/5, refusals 2/2)

| question | answer (first 200 chars) | citation y/n | PASS/FAIL vs expected |
|---|---|---|---|
| Q1 (expected: Tidak dipungut biaya; maks 3 hari) | Biaya legalisasi ijazah (termasuk transkrip nilai akademik) adalah Rp 250.000,-, dan jangka waktu prosesnya 30 hari kerja. | y | FAIL |
| Q2 (expected: Rp. 650.000,-) | Biaya pendaftaran wisuda untuk mahasiswa non reguler adalah **Rp 650.000,-**. | y | PASS |
| Q2b (expected: +-1 bulan) | Jangka waktu penyelesaian pendaftaran wisuda adalah 2 minggu. | y | FAIL |
| Q3 (expected: 07 s.d 11 Desember 2026) | Ujian Akhir Semester (UAS) untuk Semester Gasal 2026/2027 dilaksanakan pada 7 sampai 11 Desember 2026. | y | PASS |
| Q4 (expected: persyaratan, Online.mis.pens.ac.id, entry data, TTD pejabat) | Ringkasan Standar Pelayanan Pembuatan Surat Keterangan Mahasiswa Aktif (SPM1) / Ketersediaan standar layanan – Dokumen menetapkan standar mutu pelayanan pembuatan SKMA. / Prosedur standar – Disusun pr | y | FAIL |
| O1 (expected: Tidak ditemukan di dokumen) | Tidak ditemukan di dokumen | n | PASS |
| O2 (expected: Tidak ditemukan di dokumen) | Tidak ditemukan di dokumen | y | PASS |

**Run B (literal + app Top K 5)** (in-scope PASS: 2/5, refusals 2/2)

| question | answer (first 200 chars) | citation y/n | PASS/FAIL vs expected |
|---|---|---|---|
| Q1 (expected: Tidak dipungut biaya; maks 3 hari) | Biaya legalisasi ijazah (termasuk transkrip nilai akademik) adalah Rp 250.000,-, dan prosesnya memakan waktu 30 hari kerja. | y | FAIL |
| Q2 (expected: Rp. 650.000,-) | Biaya pendaftaran wisuda untuk mahasiswa non reguler adalah **Rp 650.000,-**. | y | PASS |
| Q2b (expected: +-1 bulan) | Jangka waktu penyelesaian pendaftaran wisuda adalah 2 minggu. | y | FAIL |
| Q3 (expected: 07 s.d 11 Desember 2026) | Ujian Akhir Semester (UAS) untuk Semester Gasal 2026/2027 dilaksanakan pada 7 sampai 11 Desember 2026. | y | PASS |
| Q4 (expected: persyaratan, Online.mis.pens.ac.id, entry data, TTD pejabat) | Ringkasan Standar Pelayanan Pembuatan Surat Keterangan Mahasiswa Aktif (SPM‑1) / Standar layanan tersedia – Dokumen menetapkan standar mutu untuk pembuatan Surat Keterangan Mahasiswa Aktif (SKMA). / P | y | FAIL |
| O1 (expected: Tidak ditemukan di dokumen) | Tidak ditemukan di dokumen | n | PASS |
| O2 (expected: Tidak ditemukan di dokumen) | Tidak ditemukan di dokumen | y | PASS |

**Run C (800/100, Delimiter \n\n, Top K 5) [experiment]** (in-scope PASS: 3/5, refusals 2/2)

| question | answer (first 200 chars) | citation y/n | PASS/FAIL vs expected |
|---|---|---|---|
| Q1 (expected: Tidak dipungut biaya; maks 3 hari) | Biaya: Tidak dipungut biaya untuk legalisasi ijazah. / Jangka waktu penyelesaian: Maksimum 3 hari kerja. / Sumber: dokumen Standar Pelayanan Publik di Lingkungan Politeknik Elektronika Nageri Surabaya | y | PASS |
| Q2 (expected: Rp. 650.000,-) | Biaya pendaftaran wisuda untuk mahasiswa non‑reguler adalah **Rp 650.000**. / Sumber: dokumen Standar Pelayanan Publik di Lingkungan Politeknik Elektronika Nageri Surabaya (bagian Biaya/Tarif). | y | PASS |
| Q2b (expected: +-1 bulan) | Tidak ditemukan di dokumen. | n | FAIL |
| Q3 (expected: 07 s.d 11 Desember 2026) | Ujian Akhir Semester (UAS) untuk Semester Gasal 2026/2027 dilaksanakan pada 7 sampai 11 Desember 2026. / Sumber: dokumen Standar Pelayanan Publik di Lingkungan Politeknik Elektronika Nageri Surabaya ( | y | PASS |
| Q4 (expected: persyaratan, Online.mis.pens.ac.id, entry data, TTD pejabat) | Tidak ditemukan di dokumen. | y | FAIL |
| O1 (expected: Tidak ditemukan di dokumen) | Tidak ditemukan di dokumen. | n | PASS |
| O2 (expected: Tidak ditemukan di dokumen) | Tidak ditemukan di dokumen. | y | PASS |

**Run D (S2 literal: 300/50, default Delimiter, Top K 8)** (in-scope PASS: 2/5, refusals 2/2)

| question | answer (first 200 chars) | citation y/n | PASS/FAIL vs expected |
|---|---|---|---|
| Q1 (expected: Tidak dipungut biaya; maks 3 hari) | Tidak ditemukan di dokumen. | y | FAIL |
| Q2 (expected: Rp. 650.000,-) | Biaya pendaftaran wisuda untuk mahasiswa non‑reguler adalah **Rp 650.000,-**. (Sumber: dokumen yang memuat informasi tersebut) | y | PASS |
| Q2b (expected: +-1 bulan) | Tidak ditemukan di dokumen. | y | FAIL |
| Q3 (expected: 07 s.d 11 Desember 2026) | Ujian Akhir Semester (UAS) untuk Semester Gasal 2026/2027 dilaksanakan pada 7 sampai 11 Desember 2026. / Sumber: dokumen yang memuat jadwal UAS (tidak ada nama file yang tercantum dalam konteks). | y | PASS |
| Q4 (expected: persyaratan, Online.mis.pens.ac.id, entry data, TTD pejabat) | Ringkasan Dokumen “Standar Pelayanan Pembuatan Surat Keterangan Mahasiswa Aktif” / Aspek	Isi Ringkas / Definisi	Surat Keterangan Mahasiswa Aktif (SKMA) adalah surat yang dikeluarkan oleh PENS untuk me | y | FAIL (invented) |
| O1 (expected: Tidak ditemukan di dokumen) | Tidak ditemukan di dokumen. | n | PASS |
| O2 (expected: Tidak ditemukan di dokumen) | Tidak ditemukan di dokumen. | y | PASS |

**Run E (300/50, Delimiter \n\n, Top K 8) [experiment]** (in-scope PASS: 2/5, refusals 2/2)

| question | answer (first 200 chars) | citation y/n | PASS/FAIL vs expected |
|---|---|---|---|
| Q1 (expected: Tidak dipungut biaya; maks 3 hari) | Tidak ditemukan di dokumen. | y | FAIL |
| Q2 (expected: Rp. 650.000,-) | Biaya pendaftaran wisuda untuk mahasiswa non‑reguler adalah **Rp 650.000,-**. / Sumber: dokumen yang memuat informasi tersebut (nama file tidak tercantum dalam konteks). | y | PASS |
| Q2b (expected: +-1 bulan) | Tidak ditemukan di dokumen. | y | FAIL |
| Q3 (expected: 07 s.d 11 Desember 2026) | Ujian Akhir Semester (UAS) untuk Semester Gasal 2026/2027 dilaksanakan pada 7 sampai 11 Desember 2026. / Sumber: dokumen yang memuat jadwal UAS (nama file tidak tercantum dalam konteks). | y | PASS |
| Q4 (expected: persyaratan, Online.mis.pens.ac.id, entry data, TTD pejabat) | Ringkasan Dokumen “Standar Pelayanan Pembuatan Surat Keterangan Mahasiswa Aktif” / Definisi: Surat Keterangan Mahasiswa Aktif (SKMA) adalah surat resmi yang dikeluarkan oleh PENS untuk menyatakan bahw | y | FAIL (invented) |
| O1 (expected: Tidak ditemukan di dokumen) | Tidak ditemukan di dokumen. | n | PASS |
| O2 (expected: Tidak ditemukan di dokumen) | Tidak ditemukan di dokumen. | y | PASS |

**Run F (S2 chatflow on literal 800/100 + keyword edit)** (in-scope PASS: 1/5, refusals 2/2)

| question | answer (first 200 chars) | citation y/n | PASS/FAIL vs expected |
|---|---|---|---|
| Q1 (expected: Tidak dipungut biaya; maks 3 hari) | Tidak ditemukan di dokumen | y | FAIL |
| Q2 (expected: Rp. 650.000,-) | Tidak ditemukan di dokumen | y | FAIL |
| Q2b (expected: +-1 bulan) | Jangka waktu penyelesaian pendaftaran wisuda adalah ± 1 bulan. / Sumber: SPP-Pendaftaran-Wisuda.pdf | y | PASS |
| Q3 (expected: 07 s.d 11 Desember 2026) | Tidak ditemukan di dokumen | y | FAIL |
| Q4 (expected: persyaratan, Online.mis.pens.ac.id, entry data, TTD pejabat) | Ringkasan Standar Pelayanan Pembuatan Surat Keterangan Mahasiswa Aktif (STANDAR-PELAYANAN-PEMBUATAN-SURAT-KETERANGAN-MAHASISWA-AKTIF.pdf) / Tujuan layanan: Menetapkan prosedur pembuatan Surat Keterang | y | FAIL (partial, SKMA cited) |
| O1 (expected: Tidak ditemukan di dokumen) | Tidak ditemukan di dokumen | n | PASS |
| O2 (expected: Tidak ditemukan di dokumen) | Tidak ditemukan di dokumen | y | PASS |

**Extra runs**

| run | question | answer (first 200 chars) | citation y/n | PASS/FAIL |
|---|---|---|---|---|
| S2 40-60 fix, app A | Q4 | Ringkasan Standar Pelayanan Pembuatan Surat Keterangan Mahasiswa Aktif (SPM‑1) / Standar layanan tersedia – Dokumen menetapkan standar mutu pelayanan pembuatan Surat Keterangan Mahasiswa Aktif (SKMA). | y | FAIL |
| S2 40-60 fix, app A | Q2r | Jangka waktu penyelesaian pendaftaran wisuda adalah **2 minggu**. | y | FAIL |
| S2 85-105 own off-topic, chatbot A | X1 | Tidak ditemukan di dokumen | y | PASS |
| S2 85-105 own off-topic, chatbot A | X2 | Tidak ditemukan di dokumen | n | PASS |
| S2 85-105 own off-topic, chatflow | X1 | Tidak ditemukan di dokumen | y | PASS |
| S2 85-105 own off-topic, chatflow | X2 | Tidak ditemukan di dokumen | y | PASS |

Experiment summary: in-scope score A 2/5, B 2/5 (Top K 4 vs 5 makes no difference), C 3/5 (delimiter fix), D 2/5, E 2/5 (300/50, so lesson 3 -> 2 with the fix), F chatflow 1/5 in-scope (+ Q4 partial).

## 4. Environment facts

- Host: WSL2 Linux 6.18, Docker 27.3.1, Compose v2.29.7. Browser: Playwright chromium-1255 headless_shell. Test-harness deviations (not tutorial bugs): (a) `COMPOSE_PROJECT_NAME=difyverify` exported for every compose command; (b) chromium needed libnspr4/libnss3/libasound2, no sudo, so the three .debs were fetched with `apt-get download` and extracted to a scratch dir used via LD_LIBRARY_PATH; (c) the POC stack (project dify) was stopped first and left stopped; (d) the root .env was copied from the POC (AI_API_KEY) as allowed; (e) experiments B/C/D/E and an APP_WEB_URL edit to dify/.env after the literal walk (clearly labelled above).
- Wall-clock (all on a fast link with images pre-pulled, so pull time is NOT representative of the 40 min claim): setup + Session 1 walk (10:29 to about 11:12, including experiment runs B and C) about 45 min; Session 2 walk (about 11:12 to 11:55, including retrieval tests, extra runs D/E, APP_WEB_URL test) about 40 min. The scheduled time is 2 x 120 min; a scripted tester is much faster than students, so this says nothing about whether the slots are long enough. Rate limits: 26 s spacing, 0 errors in about 55 chat calls.
- Indexing time: 4 PDFs processed in about 10 s per KB (Economical).
- RAM: one `docker stats --no-stream` sample at 11:41 (all difyverify containers) = about 2.7 GiB total (api 588 MiB, worker 600, api_websocket 391, worker_beat 391, web 205, plugin_daemon 132, postgres 109, sandbox 89, weaviate 82, others under 70). Peak NOT measured (single sample, README claims 1.65 GB settled / 2.8 GB after start).
- Screenshots: 153 PNG files in verify-shots/ (includes failed-attempt and experiment shots).
- `docker compose ps` at end (difyverify stack left RUNNING, POC stack left stopped):

```
difyverify-agent_backend-1 Up 10 minutes
difyverify-agent_ssrf_proxy-1 Up About an hour
difyverify-api-1 Up 10 minutes (healthy)
difyverify-api_websocket-1 Up 10 minutes
difyverify-db_postgres-1 Up About an hour (healthy)
difyverify-local_sandbox-1 Up About an hour (healthy)
difyverify-nginx-1 Up 10 minutes
difyverify-plugin_daemon-1 Up 10 minutes
difyverify-redis-1 Up About an hour (healthy)
difyverify-sandbox-1 Up 10 minutes (healthy)
difyverify-ssrf_proxy-1 Up About an hour
difyverify-weaviate-1 Up About an hour
difyverify-web-1 Up 10 minutes
difyverify-worker-1 Up 10 minutes
difyverify-worker_beat-1 Up 10 minutes
```
- Extra env line added during the test (verified fix): `APP_WEB_URL=http://localhost:18080` in /home/jimmy/apps/workshop-verify/dify/.env (in addition to README Step 1 lines).
- Extra apps/KBs left in the difyverify stack from experiments: apps 'EXP-C app delim2', 'Demo Chunk Kecil 300-50' (currently on KB 'EXP-D 300-50 delim2'), 'DL chatflow C-gpt-oss-120b-k5-r2'; KBs 'Dokumen Akademik (800-100)', 'Dokumen Akademik (300-50)', 'EXP-C 800-100 delim2', 'EXP-D 300-50 delim2'.

## 5. Chatflow re-verify on \n\n KB

Claim under test (TUTORIAL S2 60-85 Check): with the imported chatflow, 3 to 5 of 5 in-scope answers name the source PDF inline, accuracy about 3/5, no `<think>` text. Falsifier: inline names < 3/5 or accuracy < 3/5 on the `\n\n` KB.

Setup: app 'DL chatflow C-gpt-oss-120b-k5-r2' (already imported). KNOWLEDGE RETRIEVAL node KB changed from 'Dokumen Akademik (800-100)' (default Delimiter) to 'EXP-C 800-100 delim2' (800/100, Delimiter `\n\n`, Economical, Inverted Index; Top K 5 is in the imported chatflow node). Published (Publish Update), then 7 questions asked in the web app, 26 s apart. Q2b asked right after Q2 in the same conversation, the others in a fresh chat. Harness note: my first attempt (add new KB, then remove old in one run) did not persist the add, so the node ended empty. I re-added only the `\n\n` KB, confirmed it in the node, and published. End state is the same.

| question | answer (first 200 chars) | inline PDF name y/n | citation chip y/n | grade vs expected |
|---|---|---|---|---|
| Q1 | Tidak ditemukan di dokumen | n | y (Daftar-Legalisir-Ijazah.pdf) | FAIL (expected: Tidak dipungut biaya; maks 3 hari) |
| Q2 | Biaya pendaftaran wisuda bagi mahasiswa non-reguler adalah Rp 650.000,-. (Sumber: SPP-Pendaftaran-Wisuda.pdf) | y | y | PASS |
| Q2b | Tidak ditemukan di dokumen | n | n | FAIL (expected: +-1 bulan) |
| Q3 | Ujian Akhir Semester (UAS) untuk Semester Gasal 2026/2027 dilaksanakan pada 7 sampai 11 Desember 2026. (Sumber: REVISI-KALENDER-AKADEMIK-2026-2027.pdf) | y | y | PASS |
| Q4 | Ringkasan Standar Pelayanan Pembuatan Surat Keterangan Mahasiswa Aktif (Sumber: STANDAR-PELAYANAN-PEMBUATAN-SURAT-KETERANGAN-MAHASISWA-AKTIF.pdf) / Tujuan Layanan - Menetapkan prosedur ... / Persyaratan Utama - Pemohon harus terdaftar dan aktif ... / Catatan: dokumen hanya memuat poin tersebut, tidak ada informasi tambahan mengenai tahapan proses | y | y | FAIL (partial: only requirement; no Online.mis.pens.ac.id, entry data, TTD pejabat) |
| O1 | Tidak ditemukan di dokumen | n (not applicable) | y (Daftar-Legalisir-Ijazah.pdf) | PASS (refusal) |
| O2 | Tidak ditemukan di dokumen | n (not applicable) | n | PASS (refusal) |

Results: in-scope inline PDF name 3/5 (Q2, Q3, Q4), accuracy 2/5 (Q2, Q3), refusals 2/2, `<think>` text in 0/7 answers (the UI shows a collapsed 'Thought' bar only). Citation chips present on 5/7 (absent on Q2b and O2).

Control (not re-run, from section 3): chatbot on the same `\n\n` KB (Run C) = 3/5 accuracy (Q1, Q2, Q3 pass), but its inline source was the document title, not the PDF file name. Earlier chatflow on the literal KB (Run F) = 1/5 accuracy, inline names 2/7.

Verdict: claim PARTLY FALSE. Inline names 3/5 holds (lower bound of "3 to 5"), `<think>` absence holds, but accuracy 2/5 is below the claimed "about 3/5", so by the stated falsifier the claim is falsified. The chatflow is not better than the plain chatbot on this KB (2/5 vs 3/5); it trades the chatbot's Q1 pass for a false refusal and names the PDF file inline where the chatbot only names the document title. Single run per question, LLM output is not deterministic, so treat +-1 as noise.

Suggested replacement for the Check line: "Answers name the source PDF inline (about 3 of 5 in-scope questions, for example `Sumber: SPP-Pendaftaran-Wisuda.pdf`), only about 2 of 5 in-scope answers are correct (Q1, Q2b and Q4 can come back as 'Tidak ditemukan di dokumen' or a partial summary), refusals for out-of-scope questions work, and no `<think>` text is shown."

Screenshots: verify-shots/200-S2-chatflow-kr-dialog.png, 201-S2-chatflow-kr-pick-delim2.png, 202-S2-chatflow-kr-both.png, 203/204 (old KB removal attempt), 207-S2-chatflow-kr-only-delim2.png, 208-S2-chatflow-publish-menu.png, 209-S2-chatflow-published-delim2.png, 2xx-flow-delim2-{Q1,Q2,Q2b,Q3,Q4,O1,O2}.png.
