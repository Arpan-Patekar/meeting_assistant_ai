<div align="center">

# 🎙️ MeetMind

### From conversations to clear commitments.

**An AI-powered, multilingual meeting assistant built for the Sarvam AI Hackathon.**

Turn meeting recordings and text transcripts into structured notes, traceable action items, decisions, questions, summaries, translations, and spoken follow-ups.

<br/>

[![Live Demo](https://img.shields.io/badge/Live%20Demo-Open%20MeetMind-ff7a1a?style=for-the-badge)](https://meeting-assistant-ai-7xka.onrender.com/)
[![Python](https://img.shields.io/badge/Python-3.12%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/API-FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Sarvam AI](https://img.shields.io/badge/Voice%20AI-Sarvam-ff7a1a?style=for-the-badge)](https://www.sarvam.ai/)

<br/>

**Listen less. Remember more. Follow through.**

</div>

---

## ✨ The idea

Meetings are full of decisions, deadlines, ownership changes, risks, and follow-up tasks. But after the call ends, someone still has to replay the recording, write the minutes, identify who owns what, translate information for teammates, and make sure nothing slips through the cracks.

That process is slow, inconsistent, and especially difficult when people speak in a mix of English, Hindi, and regional Indian languages.

**MeetMind turns a meeting conversation into a reviewable workspace.** It helps teams move from *“What did we discuss?”* to *“What happens next, who owns it, and when is it due?”*

## 🎯 The problem we're solving

- Important commitments get buried in long recordings and chat-like transcripts.
- Action items can be missed, assigned to the wrong person, or lose their deadlines.
- Multilingual and code-switched conversations create extra friction for teams.
- Meeting summaries often lack traceability to the original discussion.
- Sharing outcomes with a team takes additional writing, translation, and coordination.

## 💡 Our solution

MeetMind accepts an audio recording or a text transcript and uses AI to turn it into structured meeting intelligence.

| Input | Processing | Useful output |
|---|---|---|
| MP3 / WAV recording | Sarvam Saaras speech recognition | Transcript with speaker/time context where available |
| TXT transcript | Gemini-based information extraction | Action items, decisions, and open questions |
| Extracted meeting content | Evidence-linked review workflow | Items with supporting transcript line references |
| Meeting content | Sarvam Mayura translation | Translated meeting content |
| Follow-up or summary text | Sarvam Bulbul text-to-speech | Natural voice playback |

The goal is not to replace human judgement. MeetMind makes the important parts easier to find, inspect, correct, and share.

---

## 🖥️ Meet the product

### 1. Transcript and action items

Review the transcript alongside extracted actions. Each action displays its supporting transcript line, owner, and due date when available. Switch between Actions, Decisions, and Questions.

![MeetMind transcript and action items](screenshots/meetmind-action-items-transcript.webp)

### 2. Meeting summaries that retain context

The summary organizes the discussion into an overview, topics, and risks. Source line references help readers trace summary points back to the transcript. Summaries can also be read aloud.

![MeetMind meeting summary](screenshots/meetmind-meeting-summary.webp)

### 3. Multilingual and code-switched conversations

MeetMind is designed for Indian-language workflows, including Hinglish and Indic speech-to-text use cases. The interface supports selecting an output language, showing translated content, and working with mixed-language meeting material.

![MeetMind Hinglish and Odia workflow](screenshots/meetmind-hinglish-odia-workflow.webp)

### 4. Follow-ups and spoken summaries

Generate a follow-up message from the meeting workflow, copy it for sharing, or listen to it. The summary view also surfaces risks identified in the discussion.

![MeetMind follow-up and summary](screenshots/meetmind-summary-risks-followup.webp)

---

## 🔄 How it works

1. **Upload** an MP3, WAV, or TXT meeting file.
2. **Transcribe** audio with Sarvam Saaras.
3. **Extract** action items, decisions, and open questions with Google Gemini.
4. **Inspect** the extracted notes alongside transcript context and line references.
5. **Translate** meeting content with Sarvam Mayura into a supported output language.
6. **Listen** to follow-up content or summaries using Sarvam Bulbul.
7. **Summarize** the meeting into an overview, topics, and risks.

---

## 🧠 Sarvam AI integration

Sarvam is part of the product workflow, not just a badge on the README.

| Sarvam product | How MeetMind uses it |
|---|---|
| **Saaras** | Speech recognition for uploaded meeting audio |
| **Mayura** | Translation of meeting content into a selected language |
| **Bulbul** | Text-to-speech for follow-up messages and summaries |

The application also uses **Google Gemini** for structured extraction and summary-related intelligence.

> Model availability, language coverage, and output quality depend on the configured API services. Generated notes should be reviewed before being treated as official meeting records.

## 🏗️ Architecture

```mermaid
flowchart TD
    A[Meeting audio: MP3 / WAV] --> B[FastAPI application]
    T[Text transcript: TXT] --> B
    B --> C[Sarvam Saaras]
    C --> D[Transcript]
    D --> E[Google Gemini]
    E --> F[Actions, decisions, questions]
    D --> G[Evidence and line references]
    F --> H[Review workspace]
    G --> H
    H --> I[Meeting summary and follow-up]
    H --> J[Sarvam Mayura translation]
    I --> K[Sarvam Bulbul voice playback]
    J --> K
    H --> L[SQLite persistence]
```

### Technology stack

| Layer | Technology |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| Backend and API | Python, FastAPI |
| Speech recognition | Sarvam Saaras |
| Translation | Sarvam Mayura |
| Text-to-speech | Sarvam Bulbul |
| Structured extraction | Google Gemini |
| Audio processing | FFmpeg via `imageio-ffmpeg` |
| Data validation | Pydantic |
| Persistence | SQLite |

---

## 🏆 Sarvam AI Hackathon

**MeetMind was built for the Sarvam AI Hackathon**, with a focus on applying Indian-language AI and voice technology to a practical collaboration problem.

### Project fit

- **Problem area:** Meeting productivity, multilingual communication, and reliable follow-through.
- **Solution:** An AI-assisted workflow that converts meeting audio and transcripts into structured, reviewable outcomes.
- **Sarvam integration:** Saaras for speech recognition, Mayura for translation, and Bulbul for voice playback.
- **Intended users:** Teams, students, founders, project groups, and organizations that conduct meetings in English, Hindi, or Indian-language mixes.

**Track:** Open Initiative is the closest fit based on the project description. If the team selected a different track in the final submission form, update this line to match that selection.

### What the solution aims to improve

- Less manual effort turning recordings into minutes.
- Clearer visibility into owners and deadlines.
- Better access to meeting outcomes across language preferences.
- More traceable summaries through transcript line references.
- Easier sharing through generated follow-ups and audio playback.

### Build and test checkpoints

The hackathon announcements described optional daily checkpoints: **The Blueprint**, **It's Alive!**, **The Stranger Test**, and **Swap and Cheer!** These were intended to encourage teams to explain the problem, demonstrate a working Sarvam integration, test usability with a new user, and try another builder's project.

Add links or brief outcomes here only for checkpoints your team actually completed. Do not imply a checkpoint was submitted if it was not.

---

## 📊 Evaluation

The repository includes a scripted extraction evaluation (`eval.py`, `eval_cases.json`, and `eval_results.txt`).

The saved evaluation output records:

| Measure | Recorded result |
|---|---:|
| Scripted transcript cases | 40 |
| Expected tasks | 33 |
| Cases passed | 37 |
| Precision | 97% |
| Recall | 97% |
| Owner accuracy | 97% |
| Deadline accuracy | 100% |
| Status accuracy | 100% |

**How to interpret these numbers:** These are previously recorded results from a small, scripted extraction evaluation. They are not a fresh run and should not be interpreted as real-world accuracy or end-to-end performance. The evaluation measures text-based task extraction, not the complete audio transcription, translation, or text-to-speech pipeline. The test set was used during prompt and scorer development.

To run the evaluation locally:

```bash
python eval.py
```

The script makes model API calls. Check API availability and possible usage costs before running it.

---

## 🚀 Run MeetMind locally

### Requirements

- Python 3.12 or later
- A Sarvam API key
- A Google Gemini API key

### 1. Get the repository

```bash
git clone https://github.com/Arpan-Patekar/meeting_assistant_ai.git
cd meeting_assistant_ai
```

### 2. Create a virtual environment

```bash
python -m venv .venv
source .venv/bin/activate
```

On Windows:

```powershell
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API keys

Create a `.env` file in the project root:

```env
SARVAM_API_KEY=your-sarvam-api-key
GEMINI_API_KEY=your-gemini-api-key
```

Never commit `.env` or expose API keys in screenshots, recordings, or source control.

### 5. Start the server

```bash
python -m uvicorn index:app --reload
```

Open [http://127.0.0.1:8000](http://127.0.0.1:8000).

---

## 🔌 API endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| `GET` | `/` | Serve the application |
| `POST` | `/api/upload` | Upload and process a meeting file |
| `POST` | `/api/translate` | Translate meeting content |
| `POST` | `/api/tts` | Generate speech |
| `POST` | `/api/summary` | Generate a meeting summary |
| `POST` | `/api/review` | Review extracted meeting information |

---

## 📁 Project structure

```text
meeting_assistant_ai/
├── index.py             # FastAPI application and API routes
├── main.py              # Transcription and Gemini extraction
├── core.py              # Audio processing and review logic
├── summary.py           # Meeting summary generation
├── database.py          # SQLite persistence
├── static/
│   └── index.html       # Frontend interface
├── screenshots/         # Product screenshots used in this README
├── eval.py              # Extraction evaluation script
├── eval_cases.json      # Labelled evaluation transcripts
├── eval_results.txt     # Saved evaluation output
├── requirements.txt
├── pyproject.toml
└── vercel.json
```

---

## 👥 Team

Built collaboratively by:

| Team member | Contribution |
|---|---|
| **Prajakta** (`@prrajjakta`) | MeetMind team member |
| **Arpan Patekar** (`@Arpan-Patekar`) | MeetMind team member |

*Add each member's submission email in the official hackathon form, as requested by the organizers.*

---

## 🌐 Links

- **Live application:** [meeting-assistant-ai-7xka.onrender.com](https://meeting-assistant-ai-7xka.onrender.com/)
- **GitHub repository:** [Arpan-Patekar/meeting_assistant_ai](https://github.com/Arpan-Patekar/meeting_assistant_ai)

**Demo video:** Add the public link to the team's approximately two-minute demo video here once uploaded.

---

## 🔐 Privacy, limitations, and responsible use

- Review extracted notes before using them as official meeting records.
- Automated systems can miss context or infer an owner or deadline incorrectly. Unknown details should remain unconfirmed rather than being treated as facts.
- Audio and transcript content are sent to external AI services for processing. Obtain appropriate consent before recording or uploading meeting content.
- Do not upload confidential or sensitive meeting material unless your organization permits the use of the configured services.
- Keep API keys private and out of version control.

---

<div align="center">

### Built with voice, language, and a bias for follow-through.

**MeetMind · Sarvam AI Hackathon · 2026**

</div>
