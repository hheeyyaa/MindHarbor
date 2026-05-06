# MindHarbor — Build Tasks

## Ordered Task List

**[x] Task 1 — Project scaffold**
Create the `mindharbor/` project folder containing `main.py`, `requirements.txt`, and `.env` (with a placeholder `GEMINI_API_KEY=`). Copy `code.html` from the Stitch export into this folder.

**[x] Task 2 — Install dependencies**
Populate `requirements.txt` with `fastapi`, `uvicorn[standard]`, `google-generativeai`, `python-dotenv`, and `python-multipart`. Run `pip install -r requirements.txt` to verify the environment is clean.

**[x] Task 3 — Load API key and initialize Gemini**
In `main.py`, use `python-dotenv` to load `GEMINI_API_KEY` from `.env`. Initialize the `google-generativeai` client (`genai.configure(api_key=...)`) and instantiate the `gemini-2.5-flash-lite` model with the psychology system instruction defined in `plan.md`.

**[x] Task 4 — Build the `/chat` POST endpoint**
Accept JSON `{ "message": string, "history": [{role, parts}] }`. Reconstruct the conversation history in a `ChatSession`, call `send_message`, and return `{ "reply": string }`. Do not hardcode any responses — all replies must come from Gemini.

**[x] Task 5 — Build the `/vision` POST endpoint**
Accept `multipart/form-data` with a `message` text field and an `image` file. Read the image bytes, encode to base64 with correct MIME type, and send both to `gemini-2.5-flash-lite` as a multimodal prompt that first checks whether the image is psychology-relevant before answering.

**[x] Task 6 — Implement error handling (429 vs 403 vs other)**
Wrap all Gemini calls in a retry helper: on HTTP 429, sleep 2 seconds and retry once — if it fails again, return the friendly "busy" message in the reply field. On 403 / `PermissionDenied` / `GoogleAPICallError`, return the **actual error message** (not the generic busy message) so developers can read it in the chat. On all other exceptions, log the traceback server-side and return "Something went wrong, please retry."

**[x] Task 7 — Serve `code.html` at `GET /`**
Add a FastAPI route `GET /` that returns `FileResponse("code.html")`. Confirm the page loads at `http://localhost:8000` with no 404 errors.

**[x] Task 8 — Remove all demo data from `code.html`**
Delete every hardcoded `<div>` message bubble and the fake conversation (the "Hello, I'm your MindHarbor assistant…" thread through the "Boundary Setting" chips) from `code.html`. The chat feed `<div>` must be empty on page load — no placeholder messages, no sample history.

**[x] Task 9 — Add marked.js and render Markdown in chat bubbles**
Add `<script src="https://cdn.jsdelivr.net/npm/marked/marked.min.js"></script>` to the `<head>` of `code.html`. When appending a bot reply to the DOM, set the bubble's content via `bubble.innerHTML = marked.parse(reply)` — never `innerText`. This ensures `**bold**`, `*italic*`, and lists render as proper HTML rather than raw symbols.

**[x] Task 10 — Wire the Send button and textarea to the `/chat` endpoint**
Add a JavaScript `conversationHistory` array in `code.html`. On Send (button click or Enter key without Shift), append the user's message to the history, add a user bubble to the DOM, show a typing indicator, call `POST /chat` with the message and history, remove the indicator, render the bot bubble with `marked.parse`, and push the assistant reply to history.

**[x] Task 11 — Implement the empty-send guard**
Attach an `input` event listener to the textarea. When `textarea.value.trim()` is empty, set `sendBtn.disabled = true` and apply the muted disabled styles (`bg-surface-container-high`, `text-outline`, `cursor-not-allowed`). When content is present, set `disabled = false` and apply the active teal styles (`bg-primary`, `text-on-primary`). Run the toggle function once on page load so the button starts disabled.

**[x] Task 12 — Wire the attachment button to the `/vision` endpoint**
On paperclip button click, programmatically trigger a hidden `<input type="file" accept="image/*">`. When the user selects an image, build a `FormData` object with the current textarea text and the image file, call `POST /vision`, and render the response bubble using `marked.parse`. If the textarea is empty when an image is attached, use a default message like "Please describe this image."

**[x] Task 13 — Add a typing indicator**
While awaiting any API response, append a temporary bot bubble containing three animated dots (CSS keyframe pulse). Remove this bubble immediately before inserting the real response bubble. This prevents layout shift and signals that the bot is working.

**[x] Task 14 — End-to-end smoke test and README**
Start the server (`uvicorn main:app --reload --port 8000`), open the browser, and verify: (a) chat sends a real psychology question and receives a Gemini response with Markdown rendered, (b) the Send button is disabled on load and enables only with text, (c) an off-topic image (e.g., a food photo) returns the polite redirect, (d) a bad API key shows the actual error in the chat. Write a brief `README.md` with setup steps and the `.env` format.
