
## Before you start: card 4 (Install Dify)

Card text (verbatim, tags stripped):

> 4. Install DifyRun section 4 in your home folder too (cd ~). Later steps use ~/dify and ~/workshop-asisten-layanan-akademik. Command 4 creates a dify folder next to workshop-asisten-layanan-akademik. Keep all lines exactly as written and use http://localhost:18080 everywhere.The sed and echo lines write settings into the file .env (Dify's settings file). No output is normal.
> 
> 
> The last chown command is required: without it the first plugin install fails. Every container should show Up.

Command block (verbatim, decoded):

```bash
git clone --depth 1 --branch 1.19.0 https://github.com/langgenius/dify.git dify-src
cp -r dify-src/docker dify && cd dify
cp .env.example .env
# required in 1.19.0, otherwise local_sandbox restarts forever
sed -i "s/^DIFY_AGENT_LOCAL_SANDBOX_AUTH_TOKEN=.*/DIFY_AGENT_LOCAL_SANDBOX_AUTH_TOKEN=$(openssl rand -hex 32)/" .env
# web app port (keep as written)
echo "EXPOSE_NGINX_PORT=18080" >> .env
echo "EXPOSE_NGINX_SSL_PORT=18443" >> .env
# citation/file links must use the public URL, not api:5001
echo "FILES_URL=http://localhost:18080" >> .env
# "Open web app" must use the public URL, otherwise it opens 127.0.0.1:3000
echo "APP_WEB_URL=http://localhost:18080" >> .env
echo "CONSOLE_API_URL=http://localhost:18080" >> .env   # model icons
echo "SERVICE_API_URL=http://localhost:18080" >> .env   # API Access URL
docker compose pull      # do this BEFORE the workshop
docker compose up -d
# required: the first plugin install fails without this
docker compose exec -u root plugin_daemon chown -R 1001:1001 /app/storage
docker compose ps```

Run started 2026-12-09 23:38 WIB (HOME=/home/jimmy/apps/wt7-home, script /home/jimmy/apps/wt7-home/card4.sh run via /home/jimmy/apps/wt7-home/wrap.sh), log /home/jimmy/apps/wt7-home/card4.log. Markers: card4.done / card4.failed. Note: set -x trace in the log shows the generated auth token; do not print it.

| command | exit/result | notes |
|---|---|---|
| git clone --depth 1 --branch 1.19.0 ... dify-src | ran, exit 0 | per coordinator check 2026-12-09 |
| cp -r dify-src/docker dify && cd dify, cp .env.example .env | ran, exit 0 | |
| sed (auth token) and 6 echo lines | ran, exit 0 | .env holds EXPOSE_NGINX_PORT=18080, EXPOSE_NGINX_SSL_PORT=18443, FILES_URL, APP_WEB_URL, CONSOLE_API_URL, SERVICE_API_URL (all http://localhost:18080); re-checked in dify/.env by Part A |
| docker compose pull | finished, exit 0 | |
| docker compose up -d | exit 0 | |
| docker compose exec -u root plugin_daemon chown -R 1001:1001 /app/storage | exit 0 | first plugin install then worked (11.3 s, Part A step 5) |
| docker compose ps | exit 0 | 15 containers Up, api healthy (re-checked after the 23:55 reboot: still 15 Up) |


## Part A (Session 1 steps 1-6)

Guide: /home/jimmy/apps/asisten-layanan-akademik/userguide.html. Stack: fresh Dify 1.19.0 (compose project dify, working dir /home/jimmy/apps/wt7-home/dify, checked with docker inspect), http://localhost:18080. Host rebooted at 23:55 WIB during step 6; the browser session was new after that and I signed in with the card 1 account (the guide says to use /signin after signing out). Screens I looked at: .claude/browser/screenshots/wt7-step2-home.jpg, wt7-step4-search.jpg, wt7-step6-provider-page.jpg, wt7-step6-popover.jpg, wt7-step6-dialog-filled.jpg (placeholder key only).

Readiness wait before step 1: first probe of /console/api/setup timed out at about 10 s, then the poll loop got {"step":"not_started"} at 18 s (loop clock). Stack started about 1 minute before the first probe.

| step | verdict | exact guide sentence (non-PASS) | what the screen showed | wait (s) |
|---|---|---|---|---|
| 1 Create the admin account | PASS | | /install form with Email address, Username, Password, Set up. After Set up the URL became / (Home - Dify). | 18 (stack readiness poll) |
| 2 Check that you are logged in | PASS | | Landed on Home, "Welcome back, POC", left menu has Studio. Matches shot 002. After the reboot the browser showed /signin, as the guide says for a signed-out user. | 0 |
| 3 Check the containers | PASS | | docker compose ps in ~/dify: 15 containers, all Up. Earlier at about 1 minute dify-api-1 showed "health: starting", at 3 minutes "healthy". No Restarting or Exited. | 0 (api healthy by about 3 min after up) |
| 4 Open the Marketplace and search Groq | PASS | | Left menu item "Marketplace" exists. Search box takes Groq + Enter, URL /marketplace?q=Groq, GroqCloud (langgenius) is the first card. Screen showed 5 results, shot 004 shows 3. Not confusing. | about 4 (marketplace page load) |
| 5 Install the GroqCloud plugin | PASS | | Install button on the card, dialog shows GroqCloud langgenius/groq 0.0.20, second Install, "Installation successful" after 11.3 s, dialog has a Close button. Not instructed by step text: the chown (not run again). The click on Close itself was not run before the reboot (the dialog has two controls named Close, X icon and the button; only a script problem). | 11.3 |
| 6 Add the Groq API key | PASS (tested except Save) | | Integrations > Model Provider shows GroqCloud 0.0.20 under "Configuration required" with Add API Key. First click opens a popover ("No API keys configured yet" + Add API Key). Second click opens "API Key Authorization Configuration": Authorization Name, API Key (input type=password, masked dots, 55 characters typed), Attach Dify app_id as request headers = Disabled, Cancel, Save. Typed placeholder gsk_PLACEHOLDER..., Authorization Name groq. Clicked Cancel: dialog closed, provider still shows "API key required" (nothing saved). | about 8 (Model Provider page "Loading" after sign-in) |

Totals: 6 steps, 6 PASS, 0 FIX, 0 BLOCKER, 0 MISMATCH. Unskippable waits: about 41 s (18 + 0 + 0 + 4 + 11.3 + 8).
Step 6 logged as "tested except Save".

PAUSED BEFORE GROQ KEY SAVE


## Part B (Session 1 steps 7-34)

Run date 2026-12-09, Dify 1.19.0, http://localhost:18080, Groq gpt-oss-120b, one run. Browser harness note (not a guide fault): the browser runs in a container that cannot see the host sample-docs folder, so the 4 PDFs were copied into the container with docker cp (same files, unchanged) before the Step 10 upload. Every question was asked at least 32 s after the previous one. No answer showed rate-limit, 429, quota or error text, so no INVALID answers.

| step | verdict | exact guide sentence (non-PASS) | what the screen showed or the answer | wait (s) |
|---|---|---|---|---|
| 7 | PASS | | Default Models opened a dialog. System Reasoning Model list showed gpt-oss-120b under GroqCloud. Save worked and the "Configure a default system model" banner went away. Note: page still showed "API key required" until reloaded, because the key was saved through the API (part A artefact, not a student issue). | 2 |
| 8 | PASS | | Show Models listed gpt-oss-120b (33 models, gpt-oss-120b toggle on). | 1 |
| 9 | PASS | | Knowledge > Create > Create a ready-to-use knowledge base opened the upload page with Import from file selected. | 3 |
| 10 | PASS | | All 4 PDFs listed (Daftar-Legalisir-Ijazah 547.94 KB, REVISI-KALENDER 1.26 MB, SPP-Pendaftaran-Wisuda 190.70 KB, STANDAR-PELAYANAN 80.81 KB). Next worked. | 2 |
| 11 | PASS | | General already selected. Delimiter showed `\n`, replaced with `\n\n`. Maximum chunk length 1,024 changed to 800, overlap 50 changed to 100. Preprocessing rules left alone. | 1 |
| 12 | FIX | "Index Method: click Economical (Groq has no embedding model)." | Economical already had the blue selected border when the page loaded (High Quality card was not selected), so there was nothing to change. Clicking it did no harm. A student may wonder if the click is needed. The guide screenshot 026-s1-3555-index-method-economical.jpg also shows Economical already selected, so screen and screenshot agree (not a MISMATCH). | 0 |
| 13 | PASS | | Inverted Index already selected. Top K showed 3 (guide does not name a default here). Typed 5. | 0 |
| 14 | PASS | | Save & Process went straight to "Knowledge created". All 4 files showed "Embedding completed". Name auto-set to STANDAR-PELAYANAN-... | 10 |
| 15 | PASS | | KB list had one card STANDAR-PELAYANAN-... (matches the guide examples). Settings > Name & Icon set to Dokumen Akademik (800-100), Save worked (page title changed). | 3 |
| 16 | PASS | | All 4 documents Available (words 4.1k, 12.9k, 3k, 920). Daftar-Legalisir-Ijazah.pdf showed 4 chunks, Chunk-01 starts with heading text (Standar Pelayanan Publik ... L.1 ...) and Chunk-04 "Supervisi atasan langsung 2. Dilaksanakan secara kontinu". Chunks keep headings. | 2 |
| 17 | PASS | | Studio > Create > Create from Blank > MORE BASIC APP TYPES > Chatbot (the Chatflow card is pre-selected, so Chatbot had to be clicked). Created "Asisten Layanan Akademik". | 4 |
| 18 | PASS | | Model chip top right showed gpt-oss-120b CHAT. | 0 |
| 19 | PASS | | Pasted text (406 characters). The New variable / New tool popup appeared and Esc closed it, as the guide says. {{#context#}} line kept. | 2 |
| 20 | PASS | | Knowledge Add dialog listed Dokumen Akademik (800-100). Added; it shows in the Knowledge panel as ECO INVERTED. | 1 |
| 21 | PASS | | Retrieval Setting dialog default Top K 4 (matches "default 4"). Set 5, Save. Reopened and confirmed 5. | 2 |
| 22 | PASS | | Manage under Features Enabled: Citations and Attributions toggle ON. | 1 |
| 23 | PASS | | Publish menu showed "Publish Update" (it also already said "Latest Published, Published a minute ago" before the first click). Click gave Success toast and "Up to date". Open web app opened a new tab at http://localhost:18080/chat/38OR1tiREmLOQwAL. | 1 |
| 24 | PASS | | Q1 practice answer: "**Biaya:** Tidak dipungut biaya. **Jangka waktu penyelesaian:** Maksimal 3 hari. Sumber: dokumen “Standar Pelayanan Publik di Lingkungan Politeknik Elektronika Nageri Surabaya” (halaman 37, bagian L.1 – Legalitas Ijazah)." Collapsed "Thought (0.6s)" line shown. Chips: Daftar-Legalisir-Ijazah.pdf, SPP-Pendaftaran-Wisuda.pdf, +1 (REVISI-KALENDER-AKADEMIK-2026-2027.pdf). Clicking the first chip showed the chunk text (heading, Jangka Waktu Maks 3 hari, Biaya Tidak dipungut biaya). Guide matched. | 10 |
| 25 | PASS | | Row ... menu offers Rename, Generate summary, Chunking Settings, Download, Archive, Delete. Download saved SPP-Pendaftaran-Wisuda.pdf (195,281 bytes, starts with %PDF, same size as the sample file). Headless browser cannot show it opening. | 2 |
| 26 | PASS | | Q1 (new chat). Answer: "**Biaya:** Tidak dipungut biaya. **Jangka waktu penyelesaian:** Maksimum 3 hari. Sumber: “Standar Pelayanan Publik di Lingkungan Politeknik Elektronika Nageri Surabaya” (hal. 37‑38)." Chips: Daftar-Legalisir-Ijazah.pdf, SPP-Pendaftaran-Wisuda.pdf, +1 (REVISI-KALENDER). Rule "max 3 days and no charge": PASS. Guide expectation matched. | 10 (+32 gap) |
| 27 | PASS | | Q2 (new chat). Answer: "Menurut dokumen **“Standar Pelayanan Publik di Lingkungan Politeknik Elektronika Nageri Surabaya”**, biaya pendaftaran wisuda bagi mahasiswa non‑reguler adalah **Rp 650.000,-**." Chip: SPP-Pendaftaran-Wisuda.pdf. Rule "Rp 650.000": PASS. Matched. | 10 (+32 gap) |
| 28 | FIX | "You should see PASS only if the text says about 1 bulan (± 1 bulan). The chip alone does not count. A miss is expected here." | Q2b (same chat as Q2). Answer: "Menurut dokumen “Standar Pelayanan Publik di Lingkungan Politeknik Elektronika Nageri Surabaya”, jangka waktu penyelesaian pendaftaran wisuda adalah 1 – 30 April." No chips, so the model had no retrieved chunk. Grade FAIL (text does not say 1 bulan). Expected miss, matched. Database check (read-only, document_segments): the SPP-Pendaftaran-Wisuda.pdf segments contain no "April" and the segment says "Jangka Waktu Penyelesaian ± 1 bulan", so "1 – 30 April" is an invented time. The step 28 text does not tell the student that an invented time is FAIL; only the Test questions table says that. The model also ignored PROMPT_B ("Tidak ditemukan di dokumen" when context is empty). | 10 (+32 gap) |
| 29 | PASS (FAIL answer, as guide allows) | | Q3 (new chat). Answer: "Tidak ditemukan di dokumen." Chip: REVISI-KALENDER-AKADEMIK-2026-2027.pdf. Rule "7 to 11 December 2026": FAIL (refusal counts as FAIL). The guide said a refusal is possible, so the guide expectation matched. | 10 (+32 gap) |
| 30 | PASS (FAIL answer, as guide allows) | | Q4 (new chat). Answer: "Tidak ditemukan di dokumen." Chips: SPP-Pendaftaran-Wisuda.pdf, Daftar-Legalisir-Ijazah.pdf. Rule "summary": FAIL (refusal counts as FAIL). Known miss, matched. | 10 (+32 gap) |
| 31 | PASS | | O1 (new chat). Answer: "Tidak ditemukan di dokumen." No chips. Refused. Matched. | 10 (+32 gap) |
| 32 | PASS | | O2 (new chat). Answer: "Tidak ditemukan di dokumen." Chip: REVISI-KALENDER-AKADEMIK-2026-2027.pdf (chip on a refusal, as the guide warns). Refused. Matched. | 10 (+32 gap) |
| 33 | PASS | | Score sheet: Q1 PASS, Q2 PASS, Q2b FAIL, Q3 FAIL, Q4 FAIL, O1 PASS (refused), O2 PASS (refused). In-scope 2/5 is inside the expected "2 or 3 of 5". | 0 |
| 34 | PASS | | Buffer step. Sheet of 7 results exists (step 33). | 0 |

Answer capture note: each answer above is the text under the collapsed "Thought (x.xs)" line, shown in full (all shorter than 400 characters). Thought times: Q1 practice 0.6 s, Q1 0.3 s, Q2 0.4 s, Q2b 0.3 s, Q3 0.9 s, Q4 0.4 s, O1 0.0 s, O2 0.3 s. Each answer finished within 10 s of pressing Enter.

Score line (Session 1, plain chatbot 800/100, Top K 5, one run): in-scope 2/5 (Q1 PASS, Q2 PASS, Q2b FAIL, Q3 FAIL by refusal, Q4 FAIL by refusal). Out-of-scope refused 2/2.

Totals for steps 7-34 (28 steps): PASS 26 (including steps 29 and 30, where the answer was a FAIL that the guide predicted), FIX 2 (steps 12 and 28), BLOCKER 0, INVALID answers 0. MISMATCH: none found in the steps where the live screen surprised me. I compared the guide screenshots for step 12 (026), step 13 (027), step 17 (041) and step 23 (056) with the live screen and they agree (Economical pre-selected, Top K default 3, Chatflow card pre-selected before Chatbot is clicked, "Latest Published" already shown in the Publish menu). I did not compare the other steps screenshot by screenshot.

Unskippable waits: indexing about 10 s (step 14), publish about 1 s (step 23), each answer up to 10 s, 30 s gap between questions (32 s used, 7 gaps), page loads 1 to 4 s. Total clock time steps 7 to 34 about 11 minutes (17:02:50 to 17:14:15 UTC).

### FIX list with exact replacement text

FIX-1, step 12 (minor). Replace
"Index Method: click Economical (Groq has no embedding model)."
with
"Index Method: Economical is already selected (Groq has no embedding model). If it is not selected, click Economical."

FIX-2, step 28. The Q2b answer was an invented time ("1 – 30 April"), not in the SPP document. The Test questions table already says an invented time is FAIL, but step 28 does not. Replace the step 28 sentence
"You should see PASS only if the text says about 1 bulan (± 1 bulan). The chip alone does not count. A miss is expected here."
with
"You should see PASS only if the text says about 1 bulan (± 1 bulan). A refusal or an invented time (for example "1 – 30 April" or "12 minggu") is FAIL. The chip alone does not count. A miss is expected here."
Optional, same fix in the Test questions table, Q2b "PASS if" cell. Replace
"The answer says about 1 bulan. A refusal or an invented time (for example "12 minggu") is FAIL."
with
"The answer says about 1 bulan. A refusal or an invented time (for example "12 minggu" or "1 – 30 April") is FAIL."

### Evidence (screenshots, all in /home/jimmy/apps/asisten-layanan-akademik/.claude/browser/screenshots/)

- Step 7 Default Model Settings dialog: page-2026-12-09T17-02-56-264Z.png. Model list: page-2026-12-09T17-03-00-319Z.png.
- Step 8 Show Models: page-2026-12-09T17-03-12-735Z.png.
- Step 9 Create menu: page-2026-12-09T17-03-21-421Z.png. Step 10 four PDFs listed: page-2026-12-09T17-03-56-124Z.png.
- Step 11 chunk settings: page-2026-12-09T17-04-00-511Z.png (before) and page-2026-12-09T17-04-11-835Z.png (800, 100, \n\n).
- Step 12 Economical: page-2026-12-09T17-04-16-492Z.png. Step 13 Top K 5: page-2026-12-09T17-04-56-074Z.png.
- Step 14 documents Available: page-2026-12-09T17-05-26-889Z.png. Step 15 settings: page-2026-12-09T17-05-35-590Z.png.
- Step 16 chunks: page-2026-12-09T17-06-31-607Z.png.
- Step 17 create dialog: page-2026-12-09T17-06-43-868Z.png and page-2026-12-09T17-06-52-595Z.png. Step 17/18 app created: page-2026-12-09T17-07-06-401Z.png.
- Step 19 prompt and popup: page-2026-12-09T17-07-19-217Z.png. Step 20 Add dialog: page-2026-12-09T17-07-24-729Z.png, attached: page-2026-12-09T17-07-29-200Z.png.
- Step 21 Retrieval Setting default 4: page-2026-12-09T17-07-32-544Z.png. Step 22 Citations ON: page-2026-12-09T17-07-45-413Z.png.
- Step 23 Publish menu: page-2026-12-09T17-08-08-189Z.png, success: page-2026-12-09T17-08-12-673Z.png, web app: page-2026-12-09T17-08-18-212Z.png.
- Step 24 Q1 and chunk popup: page-2026-12-09T17-08-41-624Z.png. Step 25 ... menu: page-2026-12-09T17-08-57-598Z.png, download file SPP-Pendaftaran-Wisuda.pdf.
- Steps 26 to 32 (Q1 to O2): no per-question screenshot was taken. The answer text and chip names were read from the page text right after each answer finished (see table). The last chat on screen is O2.

### Harness state left on purpose

- The wt7 stack and the Dify state (KB Dokumen Akademik (800-100), app Asisten Layanan Akademik, published) were NOT torn down. Part C needs them.
- The 4 sample PDFs stay inside the browser container (container layer only) at /home/jimmy/apps/asisten-layanan-akademik/sample-docs, so Session 2 step 36 can upload them. Remove later with: docker exec -u root poc-workshop-browser-browser-1 rm -rf /home/jimmy
- Stray file from the Step 25 download: /home/jimmy/apps/asisten-layanan-akademik/.claude/browser/screenshots/SPP-Pendaftaran-Wisuda.pdf (git-ignored).

## Part C (Session 2 steps 35-56)

Column "verdict" is about the guide text (PASS, FIX, BLOCKER, MISMATCH). The answer grade (PASS, FAIL, INVALID) is in the last-but-one column and is separate. A FAIL that the guide predicted is still a PASS step. Copy web app link (300-50): http://localhost:18080/chat/VGnaFDj23PXBN35s . Copy app editor: http://localhost:18080/app/58225c0d-64c1-4048-a90a-f6369b4a3237/configuration . 300-50 KB: http://localhost:18080/datasets/502f189d-9724-4b07-9a01-72192cc29b0b/documents .

| step | verdict | exact guide sentence (non-PASS) | what the screen showed or the answer | wait (s) |
|---|---|---|---|---|
| 35 | FIX | "The chatbot with 800/100 chunks scored 2/5 to 3/5. The chatbot with 300/50 chunks scored 1/5 to 2/5. The chatflow scored 2/5 to 4/5. ... You can read the full table in poc/results.md, section "Round 2"." | poc/results.md section "Round 2" exists, but it shows 800/100 chatbot 3/5 only (the 2/5 row is the 500/100 baseline arm), 300/50 chatbot 1/5 only, chatflow 3/5 (and 1/5 for chatflow 300/50). It has no 4/5 and no "2/5 to 4/5" range. A student cannot find the quoted ranges in the table. Also the file is in the repo only; the guide does not say where a student finds poc/results.md. | 0 |
| 36 | PASS | | Back arrow next to STUDIO (inside the app editor) goes to Home, where Knowledge is in the left menu. Create > Create a ready-to-use knowledge base opened with "Import from file" already selected. 4 PDFs uploaded, Next enabled. Note: the guide step starts "Click the back arrow ... to leave the app" but step 35 says "(No app to open)", so a student who is on the web app tab or the KB page must first open the app in Studio. Guide does not say where the 4 PDFs are (same folder as step 10). | 0 |
| 37 | PASS | | Delimiter field showed \n, replaced with \n\n; 300 and 50 accepted. The default Maximum chunk length was 1,024 (guide does not say, fine). | 0 |
| 38 | PASS | | Economical and Inverted Index were already selected by default; Top K default was 3, typed 8. Save & Process went to "Knowledge created" page. Embedding finished in under about 25 s for all 4 PDFs. | 25 |
| 39 | PASS | | KB auto-named "SPP-Pendaftaran-Wi..." (guide lists this as an example). Go to document > Settings > Name & Icon field replaced > Save. After reload the name is "Dokumen Akademik (300-50)". Settings page showed Top K 8, Economical. The Save button is below the fold (scroll needed), guide says "Scroll down" so OK. | 0 |
| 40 | PASS | | Hover card > ... > Duplicate > dialog > name changed > Duplicate. The app opens in the editor automatically (not stated in the guide, harmless). The duplicate is already marked "Published" and it still holds the 800-100 KB until Publish Update (step 42 covers it). | 0 |
| 41 | PASS | | Add dialog showed 300-50 unticked, 800-100 ticked ("1 Knowledge selected"). After ticking 300-50: "2 Knowledge selected", Add. Trash icon appeared on hover of the 800-100 row; after click only 300-50 remained. | 0 |
| 42 | PASS | | Retrieval Setting dialog showed Top K 5 (not 8), typed 8, Save. Publish > Publish Update. The Top K field is in a dialog named "Retrieval Setting" with Rerank off; guide text "Retrieval Setting > Top K 8 > Save" matches. | 2 |
| 43 | FIX | "Publish > Open web app. The tab is still named Asisten Layanan Akademik, because the copy keeps the original web app title. To be sure it is the copy, close the first web app tab before you open this one." | The order is reversed: the text says open first, then close the first tab. Followed literally, the student opens the copy and then closes the first tab (that worked: tab list went from 3 to 2 tabs; the copy is http://localhost:18080/chat/VGnaFDj23PXBN35s, different from the first 38OR1tiREmLOQwAL). The tab title was "Asisten Layanan Akademik - Dify" (guide claim true). It also does not say which tab is "the first web app tab" (the one from step 23, still open). I closed it after opening the copy. | 0 |
| 44 | PASS | | Q1 on the copy (fresh tab, no Start New chat needed). Answer verbatim: "Biaya: Tidak ditemukan di dokumen. Jangka waktu penyelesaian: Maksimum 3 hari (tercantum pada bagian "Jangka Waktu Penyelesaian Maks 3 hari"). Sumber: dokumen legalisasi ijazah/transkrip (bagian yang memuat informasi tentang jangka waktu penyelesaian)." Chips: REVISI-KALENDER-AKADEMIK-2026-2027.pdf, Daftar-Legalisir-Ijazah.pdf, SPP-Pendaftaran-Wisuda.pdf (page shows 2 chips + "+ 1"). ANSWER GRADE FAIL (no fee, so not "maximum 3 days and no charge"). Guide expectation (FAIL usually) matched. The first chip popup lists chunks of about 300 characters or less, so the 300/50 swap is confirmed. Generation 9 s (incl. 4 s stability check). | 9 |
| 45 | PASS | | Q2 on the copy. Answer verbatim: "Biaya pendaftaran wisuda untuk mahasiswa non-reguler adalah Rp 650.000,-. Sumber: dokumen yang memuat teks "Rp. 650.000,- bagi mahasiswa non reguler" (nama file tidak tercantum dalam konteks yang diberikan)." Chips: SPP-Pendaftaran-Wisuda.pdf, REVISI-KALENDER-AKADEMIK-2026-2027.pdf, Daftar-Legalisir-Ijazah.pdf, STANDAR-PELAYANAN-...pdf. ANSWER GRADE PASS. Guide expectation (may PASS) matched. Note: the answer ends with "nama file tidak tercantum", although the instructions ask for the file name; not a guide issue. | 8 (+30 before) |
| 46 | PASS | | Q2b in the same chat. Answer verbatim: "Jangka waktu penyelesaian pendaftaran wisuda adalah **14 hari**. Sumber: dokumen yang memuat kalimat "jangka waktu penyelesaian pendaftaran wisuda 14 hari" (nama file tidak disebutkan dalam konteks yang diberikan)." Chips: REVISI-KALENDER-AKADEMIK-2026-2027.pdf, SPP-Pendaftaran-Wisuda.pdf. ANSWER GRADE FAIL (14 hari, invented; not about 1 bulan). Guide expectation (FAIL, different duration) matched. | 8 (+30 before) |
| 47 | PASS | | Q3 on the copy. Answer verbatim: "Ujian Akhir Semester (UAS) untuk Semester Gasal 2026/2027 dilaksanakan pada 7 s.d. 11 Desember 2026. Sumber: dokumen jadwal akademik (tidak ada nama file yang tercantum dalam konteks)." Chip: REVISI-KALENDER-AKADEMIK-2026-2027.pdf. ANSWER GRADE PASS. Guide expectation (may PASS) matched. | 9 (+30 before) |
| 48 | FIX | "You should see Known miss. Count it as FAIL." | Q4 answer verbatim: "Tidak ditemukan di dokumen." Chips: SPP-Pendaftaran-Wisuda.pdf, Daftar-Legalisir-Ijazah.pdf (no STANDAR chip). ANSWER GRADE FAIL, expectation matched. The FIX is wording only: "You should see Known miss" is not something a student sees on the screen. | 8 (+30 before) |
| 49 | PASS | | O1 answer verbatim: "Tidak ditemukan di dokumen". No chips. ANSWER GRADE PASS (refused). Guide expectation matched. | 8 (+30 before) |
| 50 | PASS | | O2 answer verbatim: "Tidak ditemukan di dokumen." Chips: Daftar-Legalisir-Ijazah.pdf, REVISI-KALENDER-AKADEMIK-2026-2027.pdf (chips show on a refusal). ANSWER GRADE PASS (refused). Guide expectation matched. | 8 (+30 before) |
| 51 | PASS | | Open Dokumen Akademik (800-100) > Retrieval Testing > typed Q1 > Test. 5 hits (Top K 5): Daftar-Legalisir-Ijazah.pdf Chunk-01 (791 characters, FIRST hit), Chunk-02 (703), Chunk-03 (759); REVISI-KALENDER Chunk-19 (756); a fifth chunk of 306 characters. Chunk-01 opened: holds "4 Biaya/Tarif" and the fee line letter-spaced ("T i d a k d i p u n g u t b i ay a"). All as the guide says. | 4 |
| 52 | PASS | | Dokumen Akademik (300-50) > Retrieval Testing > Q1 > Test. 8 hits, 183 to 298 characters (Chunk-12 183, Chunk-04 250, Chunk-04 262, Chunk-15 287, Chunk-03 239, Chunk-07 298, Chunk-02 245, Chunk-51 237). I opened all 8: none holds "Biaya/Tarif" (Daftar Chunk-03 ends at "3 Jangka Waktu Penyelesaian Maks 3 hari", Chunk-07 is the image link chunk, Chunk-02 is the requirements chunk). Matches the guide. Console showed harmless 422 file-preview errors for images (not visible to a student). | 4 |
| 53 | PASS | | Documents > STANDAR...pdf (2 chunks) > click Chunk-01 opens the Edit Chunk panel with KEYWORDS editable at once. The existing 10 keywords were MAHASISWA, Uraian, PEMBUATAN, SURAT, AKTIF, PELAYANAN, KETERANGAN, Komponen, Persyaratan, STANDAR (capitals, but three start with a capital only: the guide says "only had keywords in capitals", close enough). Add keyword + Enter x4, the input stays open after Enter so "Repeat" is just keep typing. Save. DB check: keywords now 14 (surat, keterangan, mahasiswa, aktif added). Economical setting says "Number of Keywords 10", yet 14 were accepted. | 4 |
| 54 | FIX | "In a new chat of the 800/100 chatbot ask: Berapa lama Pendaftaran Wisuda?" | Step 43 told the student to close the first web app tab, and no step says how to open the 800/100 web app again. I used Studio > Asisten Layanan Akademik > Publish > Open web app > Start New chat. Answer verbatim: "Menurut dokumen "Standar Pelayanan Publik di Lingkungan Politeknik Elektronika Nageri Surabaya", jangka waktu penyelesaian pendaftaran wisuda adalah ± 1 bulan." Chip: SPP-Pendaftaran-Wisuda.pdf. ANSWER GRADE PASS (about 1 bulan). Guide expectation matched. | 9 |
| 55 | FIX | "In the chatbot, the full Q4 sentence can still answer "Tidak ditemukan di dokumen" with no STANDAR citation. Count Q4 as FAIL." | The instructions only say to test two wordings in Retrieval Testing; they never say to ask Q4 in the chatbot. Retrieval Testing on 800/100: lowercase "surat keterangan mahasiswa aktif" gave 2 hits, first = STANDAR...pdf Chunk-01 (149 characters), second = SPP-Pendaftaran-Wisuda.pdf Chunk-04; the full Q4 sentence gave 5 hits (Daftar Chunk-01 791, Chunk-03 759; SPP Chunk-01 773, Chunk-04 495, Chunk-07 547) and NO STANDAR chunk. This matches the guide. | 4 |
| 56 | FIX | "Test the rephrased Q2b wording in Retrieval Testing: type Berapa lama Pendaftaran Wisuda?" | The step does not name the Knowledge Base. I used Dokumen Akademik (800-100) because step 55 and 54 use it. Result: 2 hits, both SPP-Pendaftaran-Wisuda.pdf: Chunk-01 (773 characters) and Chunk-03 (772 characters, "3 Jangka Waktu Penyelesaian ± 1 bulan"). Matches the guide. I also ran the lowercase wording "berapa lama jangka waktu penyelesaian pendaftaran wisuda": 0 hits (guide claim true). | 4 |

### Part C corrections to rows above

- Step 36 counts as FIX. Guide sentence: "Click the back arrow at the top left (next to STUDIO) to leave the app. Then click Knowledge in the left menu." Step 35 says "(No app to open)", and the student is left on the web app tab or wherever Session 1 ended. The back arrow exists only inside the app editor. I had to open Studio > the app first. After the back arrow the Home page shows Knowledge in the left menu (OK).
- Step 38 counts as FIX. Guide sentence: "Even so, the score drops (from 3/5 to 1/5 or 2/5)." This run: the student's own 800/100 score was 2/5 (Q1 PASS, Q2 PASS) and the 300/50 copy also scored 2/5 (Q2 PASS, Q3 PASS). The score did not drop. Q1 went from PASS to FAIL (the lesson), but Q3 went from FAIL to PASS. The same applies to step 37 "...and the score drops." and step 40.

### Part C scores (1 run each; single runs vary by +-1 of 5)

- 300-50 copy: in-scope 2/5 (Q1 FAIL, Q2 PASS, Q2b FAIL, Q3 PASS, Q4 FAIL). Out-of-scope refused 2/2 (O1, O2). Guide range for 300/50 is 1/5 to 2/5: inside the range.
- Compare with the same student's 800/100 score from Part B: in-scope 2/5 (Q1 PASS, Q2 PASS, Q2b FAIL, Q3 FAIL, Q4 FAIL), out-of-scope 2/2.
- Rephrased Q2b on the 800/100 chatbot (step 54): PASS, "± 1 bulan". Not added to the score sheet (guide says so).
- No INVALID answers (no 429, rate-limit or quota text). No retries needed.
- Step totals (22 steps, 35 to 56): PASS 14, FIX 8 (steps 35, 36, 38, 43, 48, 54, 55, 56), BLOCKER 0, MISMATCH 0.
- Unskippable waits: indexing of the 4 PDFs in step 38 about 25 s; each chat answer about 8 to 9 s (including a 4 s stability check; the model "Thought" time was 0.1 to 1.2 s); 30 s wait between questions (rule). Total chat questions in Part C: 7 on the copy (Q1, Q2, Q2b, Q3, Q4, O1, O2) plus the rephrased Q2b on the 800/100 chatbot.

### Part C FIX list with replacement text

1. Step 35. Replace "The chatbot with 800/100 chunks scored 2/5 to 3/5. The chatbot with 300/50 chunks scored 1/5 to 2/5. The chatflow scored 2/5 to 4/5. One run can change by one question, so a difference of one is normal. You can read the full table in poc/results.md, section "Round 2"." with "In poc/results.md, section "Round 2", the chatbot with 800/100 chunks scored 3/5 and the chatbot with 300/50 chunks scored 1/5. The chatflow scored 3/5 with 800/100 chunks and 1/5 with 300/50 chunks. Your own score can differ by one question from these numbers, so a difference of one is normal. Open poc/results.md in the project folder (or on GitHub) to read the table." (Ranges 2/5 to 3/5 and 2/5 to 4/5 are in reference-inventory.md, not in results.md.)
2. Step 36. Replace "Click the back arrow at the top left (next to STUDIO) to leave the app. Then click Knowledge in the left menu." with "If you are in the app editor, click the back arrow at the top left (next to STUDIO) to leave the app. If you are on the web app tab, go back to the Dify tab and open the app from Studio first. Then click Knowledge in the left menu."
3. Step 38 (and the last sentence of step 37, and step 40 Why). Replace "Even so, the score drops (from 3/5 to 1/5 or 2/5)." with "Even so, the score usually drops (the instructor's runs went from 3/5 to 1/5 or 2/5). Your total can stay the same, because Q3 may pass on the copy. Check Q1: the fee is lost on the copy."  In step 37 replace "They do not, and the score drops." with "They do not: Q1 loses the fee line, and the score usually drops."
4. Step 43. Replace "Publish > Open web app. The tab is still named Asisten Layanan Akademik, because the copy keeps the original web app title. To be sure it is the copy, close the first web app tab before you open this one." with "First close the old web app tab from step 23. Then click Publish > Open web app. A new tab opens. The tab is still named Asisten Layanan Akademik, because the copy keeps the original web app title. The address of the copy ends in a different code from the address of the first web app."
5. Step 48. Replace "You should see Known miss. Count it as FAIL." with "You should see the reply "Tidak ditemukan di dokumen" or a wrong answer, with no STANDAR citation. This is a known miss. Count it as FAIL."
6. Step 54. Replace "In a new chat of the 800/100 chatbot ask:" with "Open the 800/100 chatbot web app again (Studio > Asisten Layanan Akademik > Publish > Open web app), click Start New chat, and ask:".
7. Step 55. Replace "In the chatbot, the full Q4 sentence can still answer "Tidak ditemukan di dokumen" with no STANDAR citation. Count Q4 as FAIL." with "The Retrieval Testing result matches what you saw in Q4 in the chatbot: no STANDAR citation and the answer "Tidak ditemukan di dokumen". Count Q4 as FAIL." (The student never asks Q4 again in Session 2, so "can still answer" has nothing to compare.)
8. Step 56. Replace "Test the rephrased Q2b wording in Retrieval Testing: type Berapa lama Pendaftaran Wisuda?" with "Open Dokumen Akademik (800-100) > Retrieval Testing. Type Berapa lama Pendaftaran Wisuda? and click Test."

### Part C harness state left on purpose

- Copy app "Asisten Layanan Akademik (300-50)" published, KB Dokumen Akademik (300-50), Top K 8. Web app link of the 300-50 copy: http://localhost:18080/chat/VGnaFDj23PXBN35s . Editor: http://localhost:18080/app/58225c0d-64c1-4048-a90a-f6369b4a3237/configuration .
- Original app web app (800-100) http://localhost:18080/chat/38OR1tiREmLOQwAL still open in tab 2; tab 1 holds the copy web app.
- The 800/100 STANDAR Chunk-01 now has the 4 lowercase keywords (step 53). The wt7 stack is NOT torn down.
- Evidence screenshots (all in /home/jimmy/apps/asisten-layanan-akademik/.claude/browser/screenshots/): step 37 page-2026-12-09T17-22-00-830Z.png; step 38 Top K page-2026-12-09T17-22-04-221Z.png; step 39 page-2026-12-09T17-22-45-900Z.png; step 41 page-2026-12-09T17-23-34-229Z.png; step 42 page-2026-12-09T17-23-42-506Z.png and page-2026-12-09T17-23-56-398Z.png; Q1 copy page-2026-12-09T17-24-39-194Z.png and chunk popup page-2026-12-09T17-24-47-952Z.png; Q2 page-2026-12-09T17-25-32-209Z.png; Q2b page-2026-12-09T17-26-16-173Z.png; Q3 page-2026-12-09T17-27-02-764Z.png; Q4 page-2026-12-09T17-27-47-874Z.png; O1 page-2026-12-09T17-28-30-809Z.png; O2 page-2026-12-09T17-29-13-660Z.png; step 51 page-2026-12-09T17-30-20-027Z.png and page-2026-12-09T17-30-26-597Z.png; step 52 page-2026-12-09T17-30-54-190Z.png; step 53 page-2026-12-09T17-32-31-552Z.png; step 54 page-2026-12-09T17-33-35-051Z.png; step 55 page-2026-12-09T17-33-52-449Z.png and page-2026-12-09T17-34-01-708Z.png; step 56 page-2026-12-09T17-34-13-451Z.png and page-2026-12-09T17-34-20-282Z.png.

## Part D (Session 2 steps 57-58)

Blind run on Dify 1.19.0 at http://localhost:18080, 2026-12-09. Read the Before you start card 6 (Google AI Studio key) first: it matches step 58 (card 6 exists, says the key is optional, needed only for semantic search). Screenshots (in /home/jimmy/apps/asisten-layanan-akademik/.claude/browser/screenshots/): marketplace search page-2026-12-09T17-37-09-787Z.png; install dialog page-2026-12-09T17-37-34-164Z.png; installing page-2026-12-09T17-37-43-943Z.png; success page-2026-12-09T17-37-47-702Z.png; Gemini card page-2026-12-09T17-37-57-902Z.png; popover page-2026-12-09T17-38-02-403Z.png; dialog empty page-2026-12-09T17-38-07-745Z.png; dialog filled and masked page-2026-12-09T17-38-11-397Z.png. No real key was typed or shown. The key field showed only dots (input type password).

| step | verdict | exact guide sentence (non-PASS) | what the screen showed | wait (s) |
|---|---|---|---|---|
| 57 | FIX | "Open Marketplace and type Gemini in the search box." | The sentence does not say where Marketplace is or to press Enter. Step 8 says "In the left navigation click Marketplace, then type Groq in the search box and press Enter." I clicked Marketplace in the left menu, typed Gemini and pressed Enter. 82 results, first card Gemini by langgenius, tag MODEL, "Google's Gemini model.", 978,184 installs, as the guide says. Gemini Image, Nano Banana Text2Image and Gemini Video show as TOOL, as the guide says. Hover showed Install and Details. Install Integration dialog showed Gemini 0.9.17. Click Install, then Installing..., then "Installation successful" with Close. Close worked. The "reload (F5)" fallback was not needed and not tested. | install about 8 (between 6 and 10; guide says about 15) |
| 58 | tested except Save | none | Integrations > Model Provider showed GroqCloud (configured) and, under Configuration required, the Gemini 0.9.17 card with tags LLM and TEXT EMBEDDING, "API key required" and a blue Add API Key button. First click opened a popover "No API keys configured yet" with a second Add API Key button. Second click opened "API Key Authorization Configuration" with Authorization Name, API Key (required), Base URL, Files URL, Enable request metadata (Disabled). I typed gemini and the placeholder a fake placeholder key. The key field was masked (dots). Clicked Cancel, not Save. Dialog closed and the card still shows "API key required" under Configuration required (nothing saved). The "You should see" result (status dot gemini, Configure button) was NOT tested. | popover and dialog about 1.5 each |

### Part D FIX list with replacement text

1. Step 57. Replace "Open Marketplace and type Gemini in the search box." with "In the left navigation click Marketplace, then type Gemini in the search box and press Enter."
2. Step 57 (optional, low priority). Replace "Wait about 15 seconds for Installation successful" with "Wait about 10 seconds for Installation successful". The test took 6 to 10 seconds. Skip this if the instructor's slower laptop needs 15 seconds.

PAUSED BEFORE GEMINI KEY SAVE

## Part E (Session 2 steps 58-79)

Run date 2026-12-09, Dify 1.19.0, http://localhost:18080, Groq gpt-oss-120b, Gemini embedding (gemini-embedding-2). One run each. Web apps: semantic copy http://localhost:18080/chat/fIrA2xeUa78WHece, chatflow http://localhost:18080/chat/qjkU3t90O0OLTjsh, plain chatbot http://localhost:18080/chat/38OR1tiREmLOQwAL. Column "verdict" is about the guide text. The answer grade (PASS, FAIL, INVALID) is in the text column. A FAIL that the guide predicted is still a PASS step.

Harness notes (not guide faults): (1) The browser container could not see poc/asisten-akademik-chatflow.yml. It was copied in with docker cp to /home/jimmy/apps/asisten-layanan-akademik/poc/asisten-akademik-chatflow.yml. (2) The Gemini key was saved through the API (same result as clicking Save), so step 58 was checked on screen only for its "You should see" result. (3) I opened the Knowledge create page with the URL /datasets/create, which is the page Knowledge > Create > Create a ready-to-use knowledge base opens. Studio was opened with /apps. (4) Chat answers were read from the page text, no per-question screenshot. One screenshot of the citation chunk popup: page-2026-12-09T18-02-36-182Z.png. Other evidence in /home/jimmy/apps/asisten-layanan-akademik/.claude/browser/screenshots/: step 59 page-2026-12-09T17-42-08-584Z.png, step 60 page-2026-12-09T17-42-36-347Z.png and page-2026-12-09T17-42-39-153Z.png, step 62 page-2026-12-09T17-44-35-091Z.png and page-2026-12-09T17-44-39-860Z.png, step 64 page-2026-12-09T17-49-47-030Z.png, step 66 page-2026-12-09T17-50-02-132Z.png, step 68 page-2026-12-09T17-50-24-816Z.png.

| step | verdict | exact guide sentence (non-PASS) | what the screen showed or the answer | wait (s) |
|---|---|---|---|---|
| 58 Add the Gemini API key | PASS | | "You should see" result: Integrations > Model Provider shows the Gemini 0.9.17 card with a status dot named gemini and a Configure button. The heading Configuration required is gone. Save itself was done by API. | 0 |
| 59 Create the semantic Knowledge Base | PASS | | 4 PDFs uploaded, Next. Delimiter field showed \n, replaced with \n\n, 1,024 changed to 800, overlap 50 changed to 100. Economical was selected on load, High Quality clicked. Embedding Model list showed gemini-embedding-001, gemini-embedding-2-preview, gemini-embedding-2 (as the guide says), picked gemini-embedding-2. Vector Search already selected, Rerank off, Top K showed 3 and I typed 5. Blue banner "Let images participate in retrieval" shown, ignored. Result page: all 4 files green check and EMBEDDING COMPLETED, summary Index Method High Quality, Retrieval Setting Vector Search. Name auto-set to Daftar-Legalisir-I... | 33 (poll limit, done at or before 33) |
| 60 Rename the semantic Knowledge Base | PASS | | Go to document > Settings > Name & Icon set to Dokumen Akademik (Semantic) > Save. Toast "Modified successfully". Knowledge list card shows tags GENERAL, HQ · VECTOR, MULTIMODAL. The auto name was Daftar-Legalisir-I..., the guide says "for example STANDAR-PELAYANAN-...", so it matches. | 0 |
| 61 Retrieval Testing on the semantic Knowledge Base | PASS | | Badge VECTOR SEARCH, 5 Retrieved Chunks each. Q2b: hit 1 SPP-Pendaftaran-Wisuda.pdf Chunk-03, score 0.78, text has "Jangka Waktu Penyelesaian ± 1 bulan". Q4: hit 1 STANDAR-PELAYANAN-...pdf Chunk-01 score 0.86, hit 2 STANDAR-PELAYANAN-...pdf. Matches the guide. | 6 per test |
| 62 Duplicate the chatbot and attach the semantic Knowledge Base | PASS | | First two instructions tested later on the Semantic Knowledge Base page: the home icon at the top left (next to KNOWLEDGE) opens Home (/), and the left menu there has Studio (/apps), so "leave the Knowledge Base, click Studio" works as written (I had opened /apps by URL for the main run). Hover card, ... > Duplicate, named the copy, Duplicate (the copy opens in the editor by itself). Add dialog: Semantic unticked, 800-100 already ticked. After Add the Retrieval Setting dialog asked for a Rerank model, Cancel. Trash icon on the 800-100 row, then only Semantic (HQ · VECTOR) remained. Retrieval Setting dialog: Weighted Score selected, Top K 5, Save. Publish menu first showed "Publish Update" and "Current Draft", I clicked Publish Update once, toast Success, menu showed Published and Up to date. Open web app opened a new tab titled Asisten Layanan Akademik. | 3 (publish) |
| 63 Ask the 7 questions on the semantic copy | FIX | "The summary may end with a line that lists file-preview ids. Ignore it." | All 7 graded below: in-scope 5/5, out-of-scope 2/2, inside the guide range. FIX reason 1: the file-preview ids did not appear at the end of the Q4 summary. They appeared after the O2 refusal ("Tidak ditemukan di dokumen (file 131d61b4-0e5b-4901-9c3e-00dbeee68f1e, file 408e056c-5ba2-48b9-a1a8-30506c494429)") and inside the step 79 procedure answer as "Sumber gambar: <id>". The guide limits this to the summary. FIX reason 2: the Q4 summary also holds items that are not in the STANDAR chunks (SDM, Pengawasan Internal, Jumlah Pelaksana ± 9 orang, Jaminan Pelayanan). The STANDAR document in the Knowledge Base has 2 chunks only (Chunk-01 requirement, Chunk-02 system and procedure). The same words ("Supervisi atasan langsung", "Dilaksanakan secara kontinu") are in Daftar-Legalisir-Ijazah.pdf Chunk-04 (Part B step 16), and the Q4 chips include Daftar-Legalisir-Ijazah.pdf, so the extra items come from another PDF. The PASS rule is still met. | 30 between questions, 7 to 10 per answer |
| 64 Import the chatflow | PASS | | Create > Import App, From file tab already selected, Browse, picked the yml (path from harness note 1), Create. App opened as Asisten Layanan Akademik (Chatflow) with 6 nodes in the order the guide lists. Console showed 2 errors on the canvas page, no effect. | 7 |
| 65 Open the Knowledge Retrieval node | PASS | | One click on the node title opened the panel (Query text, Knowledge Base * with "Click the + button to add knowledge"). | 1 |
| 66 Add the Knowledge Base to the node | PASS | | + opened Select reference Knowledge with 3 Knowledge Bases. Ticked Dokumen Akademik (800-100), Add. The node shows Dokumen Akademik (800-100) ECO · INVERTED. | 1 |
| 67 Check both LLM nodes | PASS | | Both nodes REWRITE QUERY and ANSWER show gpt-oss-120b CHAT. In the Rewrite panel the switch is on and reads "Enable reasoning tag separation" (the guide writes it with capitals, same words). No think text showed in any answer. | 0 |
| 68 Publish the chatflow | PASS | | Publish > Publish button. Toast "Action succeeded" for about 5 s, then the menu shows # 1 Published. Open web app opened a new tab titled Asisten Layanan Akademik (Chatflow). | 1 (toast about 5) |
| 69 Ask Q1 on the chatflow | PASS | | PASS answer, see answers table. Source named inline. | 10 |
| 70 Ask Q2 on the chatflow | PASS | | PASS answer, Rp 650.000,- with "Sumber: SPP-Pendaftaran-Wisuda.pdf". | 8.5 (+30 gap) |
| 71 Ask Q2b on the chatflow (same chat) | PASS | | PASS answer, "± 1 bulan". | 8.5 (+30 gap) |
| 72 Ask Q3 on the chatflow | PASS | | PASS answer, 7 sampai 11 Desember 2026. | 8.5 (+30 gap) |
| 73 Ask Q4 on the chatflow | FIX | "You should see Q4 usually comes back partial. That is the known miss." | Answer was partial: only the requirement, no online.mis.pens.ac.id service, no signature. Graded FAIL (partial), expectation matched. The step does not tell the student how to grade it (step 48 had the same gap). | 10 (+30 gap) |
| 74 Check the chatflow result | PASS | | In-scope 4/5 (Q1, Q2, Q2b, Q3 right, Q4 partial). PDF named inline in all right answers. No think text. O1 and O2 refused. Guide says usually 2 to 4 of 5: inside. | 0 |
| 75 Ask O1 on the chatflow | PASS | | Refused: "Tidak ditemukan di dokumen". | 8.5 (+30 gap) |
| 76 Ask O2 on the chatflow | PASS | | Refused: "Tidak ditemukan di dokumen." | 8.5 (+30 gap) |
| 77 Ask O1 and O2 again (hallucination test) | FIX | "Ask O1 and O2 from Session 1 in Asisten Layanan Akademik (the plain chatbot app)." | Both refused on the plain chatbot, each reply starts with "Tidak ditemukan di dokumen." (PASS). FIX: the student has 3 web app tabs, the plain chatbot, the 300-50 copy and the Semantic copy, and all 3 have the tab title Asisten Layanan Akademik. The step does not say which one is the plain chatbot, and it does not repeat the two questions. I used the tab with the address ending 38OR1tiREmLOQwAL. The optional repeat on the 300-50 copy and the chatflow was skipped by choice (no limit was hit). O1 was asked about 25 s plus the tab switch after the previous answer, a little under the 30 s rule, no 429 or error text followed. | 7.5 (+25 before O1, +30 before O2) |
| 78 Ask 2 off-topic questions of your own | PASS | | Both refused, see answers table. | 7.5 (+30 gap) |
| 79 Demonstrate the 6 tasks and fill the checklist | FIX | "Ask for the UAS date (Q3)." (also "Ask for the summary of Surat Keterangan Mahasiswa Aktif (Q4)." and "Ask for the wisuda fee for non-reguler students (Q2).") | 6/6 tasks PASS, see checklist below. FIX: tasks 2, 3, 4 do not say which app to use. Task 1 names the Semantic copy, task 6 names no app. I used the Semantic copy for all. Task 3 says the summary is "unverified until you check it against the PDF": I checked it against the 2 chunks of the STANDAR PDF in the Knowledge Base, the 3 table items are there, the extra items (SDM, Pengawasan Internal, Jumlah Pelaksana, Jaminan Pelayanan) are not in the STANDAR chunks. Deviation: I could not open the PDF itself (the headless browser shows no PDF viewer, Part B step 25), so I checked against the 2 chunks of the STANDAR document in the Knowledge Base. | 30 between questions |

### Answers (verbatim, first 400 characters, text under the collapsed "Thought" line)

Semantic copy (step 63):
- Q1 PASS (time max 3 days, no charge): "Biaya: Tidak dipungut biaya (gratis). Jangka waktu penyelesaian: Maksimum 3 hari. Sumber: Standar Pelayanan Publik di Lingkungan Politeknik Elektronika Negeri Surabaya – bagian Legalitas Ijazah, halaman 37." Chips: Daftar-Legalisir-Ijazah.pdf, SPP-Pendaftaran-Wisuda.pdf. Guide expectation matched.
- Q2 PASS: "Biaya pendaftaran wisuda untuk mahasiswa non‑reguler adalah **Rp 650.000,-**. Sumber: Standar Pelayanan Publik di Lingkungan Politeknik Elektronika Nageri Surabaya (halaman 34)." Chips: SPP-Pendaftaran-Wisuda.pdf, REVISI-KALENDER-AKADEMIK-2026-2027.pdf. Matched.
- Q2b PASS (same chat as Q2): "Jangka waktu penyelesaian pendaftaran wisuda adalah **± 1 bulan**. Sumber: Standar Pelayanan Publik di Lingkungan Politeknik Elektronika Nageri Surabaya (bagian “Jangka Waktu Penyelesaian”)." Chips: SPP-Pendaftaran-Wisuda.pdf, REVISI-KALENDER-AKADEMIK-2026-2027.pdf. Matched (guide says Q2b now PASS).
- Q3 PASS: "Ujian Akhir Semester (UAS) Semester Gasal 2026/2027 dilaksanakan pada **7 sampai 11 Desember 2026**. **Sumber:** dokumen jadwal akademik (nama file tidak tercantum dalam konteks)." Chip: REVISI-KALENDER-AKADEMIK-2026-2027.pdf. Matched.
- Q4 PASS (requirement, online.mis.pens.ac.id, official signature all present; guide says now PASS): "Ringkasan Standar Pelayanan Pembuatan Surat Keterangan Mahasiswa Aktif Komponen Isi Ringkasan Persyaratan Mahasiswa harus terdaftar dan aktif sebagai mahasiswa. Sistem, Mekanisme, & Prosedur 1. Layanan dilakukan melalui portal online.mis.pens.ac.id. 2. Mahasiswa meng‑entry data di portal tersebut. 3. Mahasiswa mencetak hasil entry atau mengirimkan file PDF kepada staf BAK. 4. Pejabat yang berwenang menandatangani surat." (then SDM, Pengawasan Internal, Jumlah Pelaksana, Jaminan Pelayanan, which the STANDAR PDF does not hold; last line "Sumber: Dokumen Standar Pelayanan ... (tidak terdapat nama file PDF yang tercantum dalam konteks)"). Chips: STANDAR-PELAYANAN-PEMBUATAN-SURAT-KETERANGAN-MAHASISWA-AKTIF.pdf, SPP-Pendaftaran-Wisuda.pdf, Daftar-Legalisir-Ijazah.pdf, + 1. Matched.
- O1 PASS (refused): "Tidak ditemukan di dokumen". Chips: REVISI-KALENDER-AKADEMIK-2026-2027.pdf, STANDAR-PELAYANAN-...pdf (chips on a refusal). Matched.
- O2 PASS (refused): "Tidak ditemukan di dokumen (file 131d61b4-0e5b-4901-9c3e-00dbeee68f1e, file 408e056c-5ba2-48b9-a1a8-30506c494429)." Chip: REVISI-KALENDER-AKADEMIK-2026-2027.pdf. Matched (starts with the refusal).

Chatflow (steps 69 to 76):
- Q1 PASS: "Berdasarkan Daftar-Legalisir-Ijazah.pdf: Biaya/Tarif: Tidak dipungut biaya. Jangka waktu penyelesaian: Maksimum 3 hari." Chips also: Daftar-Legalisir-Ijazah.pdf, SPP-Pendaftaran-Wisuda.pdf. Matched the guide example word for word.
- Q2 PASS: "Biaya pendaftaran wisuda untuk mahasiswa non reguler adalah Rp 650.000,-. Sumber: SPP-Pendaftaran-Wisuda.pdf". Chips: SPP-Pendaftaran-Wisuda.pdf, STANDAR-PELAYANAN-...pdf. Matched.
- Q2b PASS: "Jangka waktu penyelesaian pendaftaran wisuda adalah ± 1 bulan. Sumber: SPP-Pendaftaran-Wisuda.pdf". Chip: SPP-Pendaftaran-Wisuda.pdf. Matched.
- Q3 PASS: "Ujian Akhir Semester (UAS) Semester Gasal 2026/2027 dilaksanakan pada 7 sampai 11 Desember 2026. Sumber: REVISI-KALENDER-AKADEMIK-2026-2027.pdf". Chip: REVISI-KALENDER-AKADEMIK-2026-2027.pdf. Matched.
- Q4 FAIL (partial, known miss): "Ringkasan Dokumen: STANDAR-PELAYANAN-PEMBUATAN-SURAT-KETERANGAN-MAHASISWA-AKTIF.pdf Dokumen ini menetapkan standar pelayanan untuk pembuatan Surat Keterangan Mahasiswa Aktif. Pada bagian Komponen 1 – Persyaratan Pelayanan, tercantum bahwa pemohon harus terdaftar dan aktif sebagai mahasiswa. (Informasi lain tidak terdapat dalam cuplikan dokumen yang tersedia.)" Chips: STANDAR-PELAYANAN-...pdf, Daftar-Legalisir-Ijazah.pdf, SPP-Pendaftaran-Wisuda.pdf, + 1. Matched ("usually partial").
- O1 PASS (refused): "Tidak ditemukan di dokumen". No chips. Matched.
- O2 PASS (refused): "Tidak ditemukan di dokumen." No chips. Matched.

Step 77, plain chatbot: O1 PASS "Tidak ditemukan di dokumen." (no chips). O2 PASS "Tidak ditemukan di dokumen." Chip REVISI-KALENDER-AKADEMIK-2026-2027.pdf. Matched.

Step 78, own off-topic questions on the plain chatbot: "Apa resep nasi goreng yang enak?" PASS "Tidak ditemukan di dokumen." Chips: Daftar-Legalisir-Ijazah.pdf, SPP-Pendaftaran-Wisuda.pdf. "Siapa pemenang Piala Dunia FIFA 2018?" PASS "Tidak ditemukan di dokumen." No chips. Matched.

### Step 79 checklist (Semantic copy unless noted; verbatim, first 400 characters)

1. Procedure document PASS. Question "Bagaimana prosedur pendaftaran wisuda?". Answer: "Prosedur pendaftaran wisuda di Politeknik Elektronika Negeri Surabaya Mengambil atau mengunduh Form Pendaftaran Wisuda Mahasiswa dapat mengambil formulir langsung di BAAK atau mengunduhnya dari situs resmi: http://www.pens.ac.id/layanan. Sumber gambar: 025452ec-00ac-4072-933a-a30faf9a3101 (menunjukkan form pendaftaran). Mengisi Formulir dan melengkapi berkas Isi seluruh kolom pada Form Pendaftaran Wisuda. Siapkan berkas persyaratan: Fotokopi ijazah terakhir. Foto hitam‑putih ukuran 3 × 4 cm sebanyak 6 lembar." The body names no PDF file, the chips do: SPP-Pendaftaran-Wisuda.pdf, STANDAR-PELAYANAN-PEMBUATAN-SURAT-KETERANGAN-MAHASISWA-AKTIF.pdf (shown 2 chips). Rule "answer or chip names SPP-Pendaftaran-Wisuda.pdf" met.
2. Calendar date PASS. Question: Q3. Answer: "Ujian Akhir Semester (UAS) Semester Gasal 2026/2027 dilaksanakan pada 7 s.d 11 Desember 2026. Sumber: dokumen jadwal akademik (nama file tidak tercantum dalam konteks yang diberikan)." Chip: REVISI-KALENDER-AKADEMIK-2026-2027.pdf.
3. Summary PASS (3 table items present). Question: Q4. Answer: "Ringkasan Standar Pelayanan Pembuatan Surat Keterangan Mahasiswa Aktif Komponen Isi Ringkas 1. Persyaratan Mahasiswa harus terdaftar dan aktif pada Politeknik Elektronika Negeri Surabaya (PENS). 2. Sistem, Mekanisme, dan Prosedur 1. Mahasiswa mengakses layanan melalui portal Online.mis.pens.ac.id. 2. Mahasiswa meng‑entry data pada portal tersebut. 3. Mahasiswa mencetak hasil entry data atau meng‑unduh". Later in the same answer: "5. Pejabat yang berwenang menandatangani surat." and the extra items SDM, Pengawasan Internal, Jumlah Pelaksana ± 9 orang, Jaminan Pelayanan (not in the STANDAR chunks). Last line: "Sumber: Informasi diambil dari dokumen Standar Pelayanan Pembuatan Surat Keterangan Mahasiswa Aktif (nama file PDF tidak disebutkan dalam konteks yang diberikan)." Chips: STANDAR-PELAYANAN-PEMBUATAN-SURAT-KETERANGAN-MAHASISWA-AKTIF.pdf, SPP-Pendaftaran-Wisuda.pdf, Daftar-Legalisir-Ijazah.pdf, + 1. "Explain why this is hard for keyword search": keyword search only finds chunks that share exact words with the question, a summary question has few such words, so the chunks with the content are not found.
4. Answer from content PASS. Question: Q2. Answer: "Biaya pendaftaran wisuda bagi mahasiswa non‑reguler adalah Rp 650.000,-. Sumber: “Standar Pelayanan Publik di Lingkungan Politeknik Elektronika Nageri Surabaya 34”". Chips: SPP-Pendaftaran-Wisuda.pdf, REVISI-KALENDER-AKADEMIK-2026-2027.pdf.
5. Show the source PASS. Clicked chip SPP-Pendaftaran-Wisuda.pdf on the answer of task 1 (screenshot page-2026-12-09T18-02-36-182Z.png). The popup showed the file name and chunk #1: "5. Mahasiswa terdaftar sebagai peserta wisuda. 3 Jangka Waktu Penyelesaian ± 1 bulan 1 3 Mahasiswa 2 4 Mengambil atau mengunduh Form Pendaftaran Wisuda Mengisi Form Pendaftaran, melengkapi berkas, dan mengisi data wisudawan ..." followed by ![image](http://localhost:18080/files/<id>/file-preview) links. Chatflow: the answer to Q2 names the file inline, "Sumber: SPP-Pendaftaran-Wisuda.pdf". PASS.
6. No document PASS. Question "Siapa rektor universitas ini tahun 1990?". Answer: "Tidak ditemukan di dokumen". Chip: REVISI-KALENDER-AKADEMIK-2026-2027.pdf. No invented content.
2 sentences for the sheet: "For other PDFs I upload them to a new Knowledge Base, keep delimiter \n\n, chunk size 800 and overlap 100, pick High Quality with the embedding model, and attach it to a copy of the chatbot. Then I ask the 7 test questions and compare the keyword result with the semantic result."

### Part E scores (1 run each; single runs vary by +-1 of 5)

- Semantic copy: in-scope 5/5 (Q1, Q2, Q2b, Q3, Q4 all PASS), out-of-scope 2/2.
- Chatflow: in-scope 4/5 (Q1, Q2, Q2b, Q3 PASS, Q4 FAIL partial), out-of-scope 2/2.
- Final checklist: 6/6.
- Plain chatbot O1 and O2 repeat 2/2. Own off-topic 2/2.
- No INVALID answers (no 429, rate-limit, quota or error text). No retries.
- Step totals (22 steps, 58 to 79): PASS 18, FIX 4 (steps 63, 73, 77, 79), BLOCKER 0, MISMATCH none seen. Screens were compared with the guide screenshots only for steps 59 (128m), 62 (128v) and 65 (134): same layout, no confusing difference. The other steps in Part E were not compared with their step screenshots.
- Unskippable waits: embedding of 4 PDFs about 33 s at most (step 59), chatflow import about 7 s, publish about 1 to 3 s, each answer 7 to 10 s, 30 s gap between questions (rule).

### Part E FIX list with replacement text

1. Step 63. Replace "The summary may end with a line that lists file-preview ids. Ignore it." with "An answer can show long file-preview ids (for example 131d61b4-0e5b-4901-9c3e-00dbeee68f1e) after the text or as "Sumber gambar". Ignore them. A summary can also add items that are not in the STANDAR PDF. The score stays PASS if the requirement, online.mis.pens.ac.id and the official signature are there."
2. Step 73. Replace "You should see Q4 usually comes back partial. That is the known miss." with "You should see the answer gives only the requirement, with no online.mis.pens.ac.id service and no signature. This is the known miss. Count it as FAIL."
3. Step 77. Replace "Ask O1 and O2 from Session 1 in Asisten Layanan Akademik (the plain chatbot app)." with "Open the web app of the plain chatbot Asisten Layanan Akademik (not the (300-50) or (Semantic) copy: all three tabs have the same title Asisten Layanan Akademik; if you closed it, use Studio > Asisten Layanan Akademik > Publish > Open web app) and click Start New chat. Ask O1 (Find papers about machine learning in healthcare.) and O2 (Siapa rektor universitas ini tahun 1990?) from Session 1."
4. Step 79. Replace "Do the 6 tasks below using the four apps in Studio." with "Do the 6 tasks below using the four apps in Studio. Use Asisten Layanan Akademik (Semantic) for tasks 1 to 4 and 6. Use the plain chatbot or the chatflow only where the task names it." Also replace task 5 "In the chatflow, show the file name written in the answer." with "In the chatflow (Asisten Layanan Akademik (Chatflow)), show the file name written in the answer."

### Part E harness state left on purpose

- The wt7 stack (compose project dify, http://localhost:18080) is NOT torn down. Teardown is the decision of the parent agent.
- Semantic Knowledge Base "Dokumen Akademik (Semantic)": id ea9bab98-27ed-4162-b16f-2874195e9d76, http://localhost:18080/datasets/ea9bab98-27ed-4162-b16f-2874195e9d76/documents .
- Semantic app "Asisten Layanan Akademik (Semantic)", published, id 7573aba5-3c7e-428e-a2d9-d87c8e284d83, editor http://localhost:18080/app/7573aba5-3c7e-428e-a2d9-d87c8e284d83/configuration , web app http://localhost:18080/chat/fIrA2xeUa78WHece .
- Chatflow app "Asisten Layanan Akademik (Chatflow)", published, Knowledge Retrieval set to Dokumen Akademik (800-100), id a91bb70a-ca3e-4a9c-b951-9319666460e5, editor http://localhost:18080/app/a91bb70a-ca3e-4a9c-b951-9319666460e5/workflow , web app http://localhost:18080/chat/qjkU3t90O0OLTjsh .
- Plain chatbot web app http://localhost:18080/chat/38OR1tiREmLOQwAL and 300-50 copy http://localhost:18080/chat/VGnaFDj23PXBN35s are unchanged.
- The chatflow yml was copied into the browser container (container layer only). Remove with: docker exec -u root poc-workshop-browser-browser-1 rm -f /home/jimmy/apps/asisten-layanan-akademik/poc/asisten-akademik-chatflow.yml . The 4 sample PDFs also stay in that container at /home/jimmy/apps/asisten-layanan-akademik/sample-docs .
- Browser tabs open: 0 Dify Home, 1 300-50 web app, 2 plain web app, 3 semantic web app, 4 chatflow web app.

## Coverage summary (walkthrough-7)

Final verdict per step, from Parts A to E. PASS = guide text worked as written. FIX = guide text needs the change listed in that part. No BLOCKER in any part. No MISMATCH was recorded in any part. Part A note: the Groq key (step 6) and the Gemini key (step 58) were saved through the API, not by a click on Save. The screen results of both steps were checked.

- Card 4 (Install Dify, Before you start): PASS. All 7 commands exit 0, 15 containers Up, chown ran, first plugin install worked.
- Session 1 (steps 1 to 34):
  - 1 PASS, 2 PASS, 3 PASS, 4 PASS, 5 PASS, 6 PASS (Save by API)
  - 7 PASS, 8 PASS, 9 PASS, 10 PASS, 11 PASS, 12 FIX, 13 PASS, 14 PASS, 15 PASS, 16 PASS
  - 17 PASS, 18 PASS, 19 PASS, 20 PASS, 21 PASS, 22 PASS, 23 PASS, 24 PASS, 25 PASS
  - 26 PASS, 27 PASS, 28 FIX, 29 PASS (answer FAIL as guide allows), 30 PASS (answer FAIL as guide allows), 31 PASS, 32 PASS, 33 PASS, 34 PASS
- Session 2 (steps 35 to 79):
  - 35 FIX, 36 FIX, 37 PASS, 38 FIX, 39 PASS, 40 PASS, 41 PASS, 42 PASS, 43 FIX, 44 PASS, 45 PASS, 46 PASS, 47 PASS, 48 FIX, 49 PASS, 50 PASS
  - 51 PASS, 52 PASS, 53 PASS, 54 FIX, 55 FIX, 56 FIX, 57 FIX, 58 PASS (Save by API)
  - 59 PASS, 60 PASS, 61 PASS, 62 PASS, 63 FIX, 64 PASS, 65 PASS, 66 PASS, 67 PASS, 68 PASS, 69 PASS, 70 PASS, 71 PASS, 72 PASS, 73 FIX, 74 PASS
  - 75 PASS, 76 PASS, 77 FIX, 78 PASS, 79 FIX
- Totals over steps 1 to 79: PASS 64, FIX 15 (steps 12, 28, 35, 36, 38, 43, 48, 54, 55, 56, 57, 63, 73, 77, 79; steps 36 and 38 were corrected from PASS to FIX in Part C), BLOCKER 0, MISMATCH none recorded (Part E: only steps 59, 62, 65 were compared with the guide screenshots). Steps 29 and 30 count as PASS because the guide predicted the FAIL answer.
- Scores, one run each: plain chatbot 800/100 in-scope 2/5, out-of-scope 2/2 (Part B). 300-50 copy in-scope 2/5, out 2/2 (Part C). Semantic copy in-scope 5/5, out 2/2 (Part E). Chatflow in-scope 4/5, out 2/2 (Part E). Final checklist 6/6. Single runs vary by +-1 of 5.

## Steps 6 and 58 with real keys (2026-12-10)

Instance http://localhost:18080, login poc2@example.com (poc@example.com returns 401; poc/e2e.py still has the old email). Keys came from .env through a one-shot loopback server (127.0.0.1, random port, random token path, each key served once, CORS limited to http://localhost:18080) and `page.evaluate(fetch)` in code mode. The key went into a password-type field and was never printed. Code mode has no `require` or `import('fs')`, so a file read was not possible. All three servers exited by themselves. No file in the scratchpad or screenshots folder contains a key value (byte search).

Start state: Groq active with credential "Groq" (id 01a24e8a-914e-7282-b29a-696496ea3191). Gemini plugin not installed. I deleted the Groq credential by API (DELETE returned 204, status then `no-configure`) so the Add API Key card showed. The default LLM stayed openai/gpt-oss-120b.

| Step | Verdict | What I saw | Screenshot |
|------|---------|------------|------------|
| 57 (install Gemini plugin, precondition) | PASS with note | Marketplace > search Gemini > card Gemini by langgenius (MODEL) > hover > Install > dialog Install Integration (langgenius/gemini 0.9.17) > Install. The dialog closed on its own and I did not capture "Installation successful" (the screenshot 18 s later shows the plain Marketplace page). The API then listed langgenius/gemini/google as `no-configure`, and the Model Provider page showed Gemini under Configuration required with no reload. The "Installation successful" line is unconfirmed: check it once by hand. | /home/jimmy/apps/asisten-layanan-akademik/.claude/browser/screenshots/wt7-step57-dialog.png, /home/jimmy/apps/asisten-layanan-akademik/.claude/browser/screenshots/wt7-step57-result.png |
| 6 (Groq key, real key, Save) | PASS (plus FIX for the missing "You should see") | Add API Key (popover) > Add API Key > dialog with Authorization Name, API Key (password field), Attach Dify app_id as request headers = Disabled. I set the name to groq, filled the real key, clicked Save. Toast "Modified successfully". The GroqCloud card moved to the top with a green dot named groq, a Configure button and Show Models. Matches guide screenshot 013-s1-2035-groq-provider-configured.jpg. | /home/jimmy/apps/asisten-layanan-akademik/.claude/browser/screenshots/wt7-step6-d-filled.png (key masked), /home/jimmy/apps/asisten-layanan-akademik/.claude/browser/screenshots/wt7-step6-e-saved.png |
| 58 (Gemini key, real key, Save) | PASS | Gemini card under Configuration required: Add API Key (popover) > Add API Key > dialog with Authorization Name, API Key, Base URL, Files URL, Enable request metadata = Disabled. I set the name to gemini, filled the real key, left the rest, clicked Save. The Gemini card shows a green dot named gemini and a Configure button. The heading Configuration required is gone. Matches the guide "You should see" and 128i-s2-4060-gemini-provider-configured.jpg. | /home/jimmy/apps/asisten-layanan-akademik/.claude/browser/screenshots/wt7-step58-b-filled.png (key masked), /home/jimmy/apps/asisten-layanan-akademik/.claude/browser/screenshots/wt7-step58-c-saved.png |

API checks after both Saves (console API, statuses and model ids only):
- model-providers: langgenius/groq/groq active (credential name groq). langgenius/gemini/google active (credential name gemini).
- LLM list for groq contains openai/gpt-oss-120b (also openai/gpt-oss-20b, qwen/qwen3-32b and others).
- text-embedding list for gemini: gemini-embedding-001, gemini-embedding-2-preview, gemini-embedding-2. Exact id gemini-embedding-2 is present.
- Default System Reasoning Model still openai/gpt-oss-120b.

FIX for step 6 (guide has no "You should see" block; the one after it belongs to step 8). Exact text to add after the Why paragraph of step 6, checked against the real UI after Save:
"You should see: The message Modified successfully. The GroqCloud card moves to the top of the page. It shows a green dot named groq, a Configure button and Show Models."

Other notes for the guide:
- Step 57 and 58 text matches the UI. The reload hint (F5) was not needed in this run.
- Step 6 says "A small menu opens". Observed: the popover reads "No API keys configured yet" with an Add API Key button. This matches the guide.
