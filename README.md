<div align="center">

# 🎙️ MeetMind

**Turn meeting recordings into reviewed, evidence-backed meeting notes.**

![Python](https://img.shields.io/badge/Python-3.12+-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/API-FastAPI-009688?logo=fastapi&logoColor=white)
![SQLite](https://img.shields.io/badge/Database-SQLite-003B57?logo=sqlite&logoColor=white)
![Sarvam](https://img.shields.io/badge/Speech-Sarvam-6A5ACD)
![Gemini](https://img.shields.io/badge/AI-Google%20Gemini-8E75B2)

</div>

## What it does

MeetMind turns meeting audio or text transcripts into structured meeting notes that people can review and use.

- **Audio and text input:** Upload MP3, WAV, or TXT files.
- **Transcription:** Uses Sarvam Saaras for audio transcription.
- **Structured extraction:** Uses Google Gemini to identify action items, decisions, and open questions.
- **Evidence and review:** Review extracted information and its supporting transcript context.
- **Translation:** Translate meeting content with Sarvam Mayura.
- **Text-to-speech:** Listen to generated speech with Sarvam Bulbul.
- **Summaries and follow-ups:** Generate a meeting summary and follow-up content.

## How it works

1. Upload an audio recording or text transcript.
2. Audio is processed using Sarvam speech recognition.
3. Google Gemini extracts structured meeting information.
4. Review the extracted notes and action items.
5. Translate meeting content or listen to generated speech.
6. Generate a meeting summary and follow-up message.

## Technology stack

| Component | Technology |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| Backend | Python, FastAPI |
| Speech recognition | Sarvam Saaras |
| Information extraction | Google Gemini |
| Translation | Sarvam Mayura |
| Text-to-speech | Sarvam Bulbul |
| Audio processing | FFmpeg via imageio-ffmpeg |
| Structured data | Pydantic |
| Persistence | SQLite |

## Run locally

### Requirements

- Python 3.12 or later
- A Sarvam API key
- A Google Gemini API key

### 1. Get the project

```bash
git clone https://github.com/Arpan-Patekar/meeting_assistant_ai.git
cd meeting_assistant_ai
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv
source .venv/bin/activate
```

On Windows, activate it with:

```powershell
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API keys

Create a `.env` file in the project root:

```text
SARVAM_API_KEY=your-sarvam-api-key
GEMINI_API_KEY=your-gemini-api-key
```

Do not commit `.env` or share your API keys.

### 5. Start the application

```bash
python -m uvicorn index:app --reload
```

Open [http://127.0.0.1:8000](http://127.0.0.1:8000) in your browser.

## API endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Serve the application |
| POST | `/api/upload` | Upload and process a meeting file |
| POST | `/api/translate` | Translate meeting content |
| POST | `/api/tts` | Generate speech |
| POST | `/api/summary` | Generate a meeting summary |
| POST | `/api/review` | Review extracted meeting information |

## Project structure

```text
index.py           FastAPI application and API routes
main.py            Transcription and Gemini extraction
core.py            Audio processing and review logic
summary.py         Meeting summary generation
database.py        SQLite persistence
static/
  index.html       Frontend interface
eval.py            Extraction evaluation script
eval_cases.json    Labelled evaluation transcripts
eval_results.txt   Saved evaluation output
```

## Evaluation

The saved evaluation output records results from 40 scripted transcripts containing 33 expected tasks:

- 37 cases passed.
- Precision: 97%.
- Recall: 97%.
- Owner accuracy: 97%.
- Deadline accuracy: 100%.
- Status accuracy: 100%.

These are previously recorded results for the scripted extraction evaluation. They are not a fresh run and should not be interpreted as real-world accuracy or end-to-end performance for transcription, translation, or speech generation. The test set is small and was used during prompt and scorer development.

To run the evaluation script:

```bash
python eval.py
```

The script makes model API calls. Check API availability and potential usage costs before running it.

## Limitations and privacy

- Extracted notes should be reviewed before being treated as final meeting records.
- Automated extraction can miss context or assign an unknown owner when the transcript does not make responsibility clear.
- Audio and meeting text are sent to the relevant external AI services for processing. Obtain appropriate consent before recording or uploading meeting content.
- Keep API keys private and out of version control.

## Live application

[MeetMind](https://meeting-assistant-ai-7xka.onrender.com)
