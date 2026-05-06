# MindHarbor — Product Requirements Document

## Vision
MindHarbor is a psychology-specialist AI chatbot that provides empathetic, evidence-informed support for users navigating mental health questions, emotional wellbeing, self-understanding, and behavioral patterns. It bridges the gap between generic AI assistants and formal therapy by offering substantive, helpful information with appropriate professional disclaimers — never a cold refusal, never a reckless diagnosis.

---

## Target User
- Adults (18–45) experiencing everyday stress, anxiety, or emotional difficulty who want a private, low-barrier first stop before (or alongside) professional support.
- Students or curious individuals seeking to understand psychology concepts — cognition, personality, habit formation, relationships.
- Users who want to explore their behavioral patterns through both text and image input (e.g., sharing a mood journal, a facial expression chart, or a handwritten note).

---

## Must-Have Features

### 1. Psychology-Specialized Chat
- The bot is grounded in psychology: cognition, behaviorism, emotion & affect, personality, developmental psychology, mental health & disorders, and social psychology.
- Responds helpfully to general informational questions in the domain, including well-established practices, common coping strategies, and psychoeducation — **with appropriate disclaimers where relevant**.
- Refuses only: requests for clinical diagnosis, prescription-level or medication advice, content that could facilitate harm, and clearly off-topic asks (e.g., recipes, finance).
- The bot must **not** refuse routine informational questions. "What causes anxiety?" gets a real answer. "What is CBT?" gets a real answer. Over-refusal is a product failure.

### 2. Image Upload with Topic Verification
- Users can attach images to their messages via the paperclip button.
- The backend sends the image to Gemini's vision endpoint and first verifies it is psychology-relevant (facial expressions, body language, mood journals, behavioral charts, handwritten reflections, social interaction scenes, art reflecting emotion, cognitive puzzles, mood tracking logs).
- If the image is off-topic (food, landscapes, fashion, vehicles, tech hardware), the bot responds with a polite redirect rather than processing the image.

### 3. Markdown Rendering
- All bot responses render as formatted HTML in the chat bubble — bold, italics, lists, and headings display correctly.
- Raw `**` and `*` symbols must never appear in the UI.

### 4. Empty Message Guard
- The Send button is visually disabled and non-interactive when the input field is empty or contains only whitespace.
- Activates only when at least one non-whitespace character is present.

### 5. Error Handling (User-Visible)
- **Rate limit (429):** one automatic retry after 2 seconds; if still failing, a friendly "I'm a little busy right now, please try again in a moment" message appears in the chat.
- **API key / permission errors (403 / PermissionDenied / GoogleAPIError):** the actual error message is surfaced in the chat (e.g., "API key is invalid or has no permissions for this project") to help developers debug without guessing.
- **All other exceptions:** logged server-side; user sees "Something went wrong, please retry."

### 6. Conversation History
- Full conversation history is passed to Gemini on each turn so the model can maintain context across the session.

---

## Non-Goals
- This product does **not** provide clinical diagnosis or replace a licensed therapist.
- It does **not** support user accounts, persistent storage, or cross-session memory (v1).
- It does **not** support voice input or real-time streaming responses (v1).
- It is **not** a general-purpose assistant — off-topic requests are redirected.
- It does **not** include push notifications, a mobile native shell, or an app store distribution (v1).

---

## Success Criteria
| Metric | Target |
|---|---|
| Helpful response rate on in-domain questions | ≥ 90% (manual review of 50 test prompts) |
| Markdown renders correctly in all responses | 100% |
| Empty-send guard works | 100% (input whitespace-only → button disabled) |
| Image topic verification accuracy | ≥ 85% on a test set of 20 psychology + 20 off-topic images |
| 429 retry succeeds without user action | ≥ 80% of rate-limit events |
| API key error surfaced clearly (not swallowed) | 100% |
| Page load time on mobile (3G) | < 3 seconds |
