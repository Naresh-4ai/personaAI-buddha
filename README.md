Here is a **much shorter version** while keeping the key meaning:

---

# 🪷 Buddha Persona AI (Short Version)

A simple chat app where an AI speaks in the gentle, practical wisdom style of Gautama Buddha. Replies are compassionate, clear, and limited to two sentences.

## Features

* Buddha-style guidance
* Short, kind responses
* Uses chat history for context
* Clean Streamlit UI

## Project Structure

```
app.py          # UI
brain.py        # AI logic & prompts
.env            # Your API key
requirements.txt
README.md
```

## Setup

1. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

2. Create `.env`:

   ```
   OPENAI_API_KEY=your_key_here
   ```

3. Run the app:

   ```bash
   streamlit run app.py
   ```

## requirements.txt

```
streamlit>=1.28.0
openai>=1.0.0
python-dotenv>=1.0.0
```

## How It Works

* `brain.py` defines the Buddha persona and generates responses (max two sentences).
* `app.py` handles the chat interface and displays messages.

## Example

**User:** I feel lost.
**Buddha AI:** The path becomes clear one step at a time. Walk gently with awareness.

---

If you want an **even shorter** or **ultra-minimal** version, I can make that too.
