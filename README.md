<div align="center">

# 🎙️ MeetMind

**Turn meeting recordings into reviewed, evidence-backed action items.**

![Python](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/UI-Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![SQLite](https://img.shields.io/badge/DB-SQLite-003B57?logo=sqlite&logoColor=white)
![Groq](https://img.shields.io/badge/STT-Groq%20Whisper-F55036)
![Gemini](https://img.shields.io/badge/LLM-Gemini-8E75B2)

</div>

## ✨ What it does

| Feature | Details |
|---|---|
| 🎧 Audio or text input | Upload `.mp3`, `.wav` or a `.txt` transcript |
| ✅ Structured notes | Action items, decisions and open questions |
| 🔎 Evidence | Each extracted item links to transcript lines, with audio playback |
| 🛡️ Checks | Items with no valid line are dropped; owners and deadlines not found in those lines become `unknown` |
| 🧑‍⚖️ Human review | Add, edit, approve, cancel, delete and restore |
| 📨 Follow-up | Message built from approved, active items only |

## 🧠 How it works

```mermaid
flowchart LR
    A[Audio] --> B[ffmpeg: 16 kHz chunks] --> C[Groq Whisper]
    T[Text transcript] --> D
    C --> D[Gemini + Pydantic schema] --> E[Code checks] --> F[Human review] --> G[(SQLite)]
    F --> H[Follow-up message]
```

## 🚀 Run it

```bash
git clone https://github.com/prrajjakta/meeting_assistant_ai.git
cd meeting_assistant_ai
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

Create a `.env` file:

```text
GROQ_API_KEY=your-key
GEMINI_API_KEY=your-key
```

```bash
streamlit run app.py
```

## 📊 Evaluation

```bash
python eval.py
```

Reports precision, recall, and owner, deadline and status accuracy on the labelled transcripts in `eval_cases.json`.

## 📁 Structure

```text
main.py          transcription, extraction, verification
app.py           Streamlit review screen
core.py          files and review logic
database.py      SQLite storage
eval.py          scoring script
eval_cases.json  labelled transcripts
```

## ⚠️ Limitations

- Speakers are not identified, so "I'll do it" has an unknown owner.
- A valid line number does not prove the line supports the item, so review before approving.
- Audio is sent to Groq and transcripts to Google. Get consent before recording.

## Results

Gemini 3.5 Flash Lite on 40 short scripted transcripts (33 expected tasks):
37 cases passed, 97% precision, 97% recall.

- Extraction only; audio transcription is not measured.
- Some cases were used while improving the prompt and scorer.
- Known failures: a reassigned task can also appear as cancelled; one Hinglish task with no owner was missed.

## Screenshots

### Review action items and follow-up

![Review action items and follow-up](screenshots/review.png)

### Check every item against its source

![Check every item against its source](screenshots/evidence.png)

### Meeting summary with line references

![Meeting summary with line references](screenshots/summary.png)

### Dashboard across meetings

![Dashboard across meetings](screenshots/dashboard.png)

### Search and filter all tasks

![Search and filter all tasks](screenshots/tasks.png)

### Evaluation on 40 scripted transcripts

![Evaluation on 40 scripted transcripts](screenshots/evaluation.png)

*The summary example uses a recording from the AMI Meeting Corpus (CC BY 4.0).*
