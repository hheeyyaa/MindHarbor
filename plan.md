# MindHarbor — Implementation Plan

## Stack

| Layer | Technology |
|---|---|
| Backend | FastAPI (Python 3.11+) |
| AI Model | `gemini-2.5-flash-lite` via `google-generativeai` Python SDK |
| Frontend | Vanilla JS — `code.html` from Google Stitch export (used as-is, no redesign) |
| Markdown rendering | `marked.js` via CDN |
| Config | `python-dotenv` — `GEMINI_API_KEY` loaded from `.env` |
| Server | Uvicorn (dev), port 8000 |

---

## Free Tier Limits (gemini-2.5-flash-lite)
- 15 RPM (requests per minute)
- 1,000 RPD (requests per day)
- 1M token context window
- Multimodal (text + image) supported natively

---

## Project Structure

```
mindharbor/
├── main.py           # FastAPI app — all routes
├── code.html         # Stitch UI export (served at /)
├── .env              # GEMINI_API_KEY=your_key_here
├── requirements.txt  # Dependencies
└── README.md
```

---

## Components (Build Order)

### 1. Environment & Dependencies
Set up the project folder. Create `.env` with `GEMINI_API_KEY`. Create `requirements.txt`:
```
fastapi
uvicorn[standard]
google-generativeai
python-dotenv
python-multipart
```

### 2. FastAPI App Shell (`main.py`)
- Load `GEMINI_API_KEY` from `.env` using `python-dotenv`.
- Initialize `google.generativeai` client with the key.
- Mount `code.html` to be served at `GET /`.
- Define the psychology system instruction (see §System Instruction below).

### 3. `/chat` POST Endpoint
- Accepts JSON: `{ "message": string, "history": [ {role, parts} ] }`
- Builds a `ChatSession` with full conversation history on every request (stateless backend — history lives in the frontend).
- Sends the user message and receives a response.
- Returns JSON: `{ "reply": string }`
- Error handling: catch `429`, `403`/`PermissionDenied`, `GoogleAPIError`, and generic exceptions distinctly (see §Error Handling).

### 4. `/vision` POST Endpoint
- Accepts `multipart/form-data`: `message` (text field) + `image` (file).
- Reads the image bytes and encodes to base64 with correct MIME type.
- Sends both to `gemini-2.5-flash-lite` as a multimodal prompt.
- The prompt first asks the model to verify the image is psychology-relevant before answering.
- Returns JSON: `{ "reply": string }`
- Same error handling as `/chat`.

### 5. System Instruction
The system prompt passed to every Gemini session:
```
You are MindHarbor, a warm and knowledgeable psychology assistant. Your domain covers: cognition, behaviorism, emotion and affect, personality, developmental psychology, mental health and disorders, and social psychology.

Be genuinely helpful. Answer general informational questions in your domain directly and clearly. Include brief disclaimers (e.g. "speaking with a professional can help") only when the topic warrants it — not on every message.

Refuse ONLY: requests for clinical diagnosis, prescription or medication advice, content that could facilitate self-harm or harm to others, and questions completely outside psychology (e.g. cooking, finance, coding). For off-topic asks, redirect gently: "I'm specialized in psychology — happy to help with questions about thoughts, behavior, or emotions."

Do NOT refuse routine psychoeducation, common coping strategies, or general knowledge about psychological concepts. Over-refusal is unhelpful.
```

### 6. Frontend Wiring (`code.html` modifications)
All demo/placeholder/hardcoded messages in `code.html` are **removed**. The chat feed starts empty and populates only from real API responses. Changes made:

- **Remove** all hardcoded `<div>` message bubbles and the demo conversation from the HTML.
- **Add** `<script src="https://cdn.jsdelivr.net/npm/marked/marked.min.js"></script>` in `<head>`.
- **Add** a JS `conversationHistory` array to track turns (sent to backend each request).
- **Wire** the textarea `input` event to toggle the Send button's disabled state (empty/whitespace → disabled; has content → enabled, teal colored).
- **Wire** the Send button `click` event (and `Enter` key, `Shift+Enter` for newline) to call `POST /chat`.
- **Wire** the attachment button to open a file picker; on file select, call `POST /vision` with `FormData`.
- **Render** bot responses using `marked.parse(reply)` and set as `innerHTML` of the bubble — never `innerText`.
- **Append** user bubbles immediately on send; append bot bubbles on response received.
- **Show** a typing indicator (animated dots) while awaiting the response.

### 7. Empty-Send Guard
```javascript
const textarea = document.querySelector('textarea');
const sendBtn = document.querySelector('[aria-label="Send message"]');

const toggleSend = () => {
  const hasContent = textarea.value.trim().length > 0;
  sendBtn.disabled = !hasContent;
  // Toggle teal active style vs muted disabled style
  sendBtn.classList.toggle('bg-primary', hasContent);
  sendBtn.classList.toggle('text-on-primary', hasContent);
  sendBtn.classList.toggle('bg-surface-container-high', !hasContent);
  sendBtn.classList.toggle('text-outline', !hasContent);
  sendBtn.classList.toggle('cursor-not-allowed', !hasContent);
};

textarea.addEventListener('input', toggleSend);
toggleSend(); // Run on load
```

### 8. Error Handling (Backend)
```python
import time
import google.generativeai as genai
from google.api_core.exceptions import PermissionDenied, GoogleAPICallError

async def call_gemini_with_retry(chat_session, message):
    for attempt in range(2):
        try:
            response = chat_session.send_message(message)
            return response.text
        except Exception as e:
            status = getattr(e, 'code', None) or getattr(getattr(e, 'response', None), 'status_code', None)
            if status == 429:
                if attempt == 0:
                    time.sleep(2)
                    continue
                return "I'm a little busy right now — please try again in a moment."
            if isinstance(e, (PermissionDenied, GoogleAPICallError)) or status == 403:
                return f"API error: {str(e)}"
            raise  # Re-raise for the outer handler to catch as 500
```

### 9. Serve HTML at Root
```python
from fastapi.responses import FileResponse

@app.get("/")
async def root():
    return FileResponse("code.html")
```

---

## Running the App
```bash
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
# Visit http://localhost:8000
```
