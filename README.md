# MindHarbor

MindHarbor is a psychology-specialist AI chatbot that provides empathetic, evidence-informed support for users navigating mental health questions, emotional wellbeing, self-understanding, and behavioral patterns.

## Features
- **Psychology-Specialized Chat**: Grounded in psychological concepts.
- **Image Upload with Topic Verification**: Allows users to upload images and verifies they are psychology-relevant.
- **Markdown Rendering**: Formats responses beautifully using marked.js.
- **Error Handling**: Graceful retries and explicit error messages.

## Setup Instructions

1. Clone or download this repository.
2. Ensure you have Python 3.11+ installed.
3. Install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Create a `.env` file in the project root and add your Gemini API key:
   ```
   GEMINI_API_KEY=your_actual_api_key_here
   ```
5. Run the development server:
   ```bash
   uvicorn main:app --reload --port 8000
   ```
6. Open your browser and navigate to `http://localhost:8000`.

## Configuration
- The app uses `gemini-2.5-flash-lite`.
- Modifying the system instructions can be done inside `main.py`.

## Limitations
- Does not provide clinical diagnosis.
- No permanent cross-session memory.
