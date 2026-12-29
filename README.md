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
[![Google Drive](https://img.shields.io/badge/Drive-View_Files-0F9D58?style=for-the-badge&logo=googledrive&logoColor=white)](https://drive.google.com/drive/folders/1OJ70SuJHyjqF8qisVgDu2tcURSOIxLjd?usp=sharing)

<br/>

**Listen less. Remember more. Follow through.**

</div>

---


## ⚙️ Technology showcase

<div align="center">

<h2>Powered by Sarvam AI</h2>

<a href="https://www.sarvam.ai/">
  <img src="https://www.google.com/s2/favicons?domain=sarvam.ai&sz=128" width="90" alt="Sarvam AI">
</a>

<p><strong>Indian-language intelligence at the heart of MeetMind</strong></p>

<table>
<tr>
<td align="center" width="33%">
<h2>🎙️</h2>
<strong>Saaras</strong>
<p>Speech to Text</p>
</td>
<td align="center" width="33%">
<h2>🌐</h2>
<strong>Mayura</strong>
<p>Translation</p>
</td>
<td align="center" width="33%">
<h2>🔊</h2>
<strong>Bulbul</strong>
<p>Text to Speech</p>
</td>
</tr>
</table>

<h2>Engineered with</h2>

<h3>🧠 Artificial Intelligence</h3>

<table>
<tr>
<td align="center" width="300">
<img src="https://cdn.simpleicons.org/googlegemini/4285F4" width="65" alt="Google Gemini">
<h3>Google Gemini</h3>
Structured information extraction
</td>
</tr>
</table>

<h3>⚙️ Backend & Database</h3>

<table>
<tr>
<td align="center" width="200">
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/python/python-original.svg" width="65" alt="Python">
<h3>Python</h3>
Core application logic
</td>
<td align="center" width="200">
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/fastapi/fastapi-original.svg" width="65" alt="FastAPI">
<h3>FastAPI</h3>
REST API backend
</td>
<td align="center" width="200">
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/sqlite/sqlite-original.svg" width="65" alt="SQLite">
<h3>SQLite</h3>
Data persistence
</td>
</tr>
</table>

<h3>🎨 Frontend & User Experience</h3>

<table>
<tr>
<td align="center" width="200">
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/html5/html5-original.svg" width="65" alt="HTML5">
<h3>HTML5</h3>
Application structure
</td>
<td align="center" width="200">
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/css3/css3-original.svg" width="65" alt="CSS3">
<h3>CSS3</h3>
Visual experience
</td>
<td align="center" width="200">
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/javascript/javascript-original.svg" width="65" alt="JavaScript">
<h3>JavaScript</h3>
Interactive workflows
</td>
</tr>
</table>

<h3>🎧 Audio Processing & Cloud Infrastructure</h3>

<table>
<tr>
<td align="center" width="300">
<img src="https://cdn.simpleicons.org/ffmpeg/007808" width="65" alt="FFmpeg">
<h3>FFmpeg</h3>
Audio preprocessing
</td>
<td align="center" width="300">
<img src="https://cdn.simpleicons.org/render/46E3B7" width="65" alt="Render">
<h3>Render</h3>
Cloud deployment
</td>
</tr>
</table>

<h3>🛠️ Development & Version Control</h3>

<table>
<tr>
<td align="center" width="300">
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/git/git-original.svg" width="60" alt="Git">
<h3>Git</h3>
Version control
</td>
<td align="center" width="300">
<img src="https://cdn.simpleicons.org/github/888888" width="60" alt="GitHub">
<h3>GitHub</h3>
Collaboration and source hosting
</td>
</tr>
</table>

</div>

---

> [!CAUTION]
> Please read the [important notes before trying MeetMind](#-important-notes-before-trying-meetmind), mentioned at the end of this README.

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


## 🌟 Why MeetMind stands out

MeetMind is designed to turn conversations into actionable,
reviewable and accessible meeting intelligence.

| Capability | Value |
|---|---|
| 🇮🇳 Multilingual workflows | Designed for Indian-language and code-switched conversations |
| 🔍 Evidence-linked extraction | Trace extracted commitments back to supporting transcript lines |
| 🎯 Action-oriented intelligence | Capture actions, decisions and questions, not just summaries |
| 👤 Responsibility tracking | Identify owners and deadlines when available |
| 🔊 Voice-to-action-to-voice | Combine transcription, extraction, translation and speech |
| 🛡️ Human-in-the-loop review | Verify AI-generated information before acting |
| 📩 Follow-up generation | Turn meeting insights into shareable follow-up messages |

---

## 🎯 Real-world use cases

| Audience | How MeetMind helps |
|---|---|
| 🎓 Students | Organize group projects and academic responsibilities |
| 🚀 Startups | Capture stand-up discussions and product decisions |
| 💼 Project teams | Track commitments, owners and deadlines |
| 🌐 Multilingual workplaces | Make meeting insights accessible across language preferences |
| 🤝 Community organizations | Convert discussions into structured follow-ups |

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
├── requirements.txt
├── pyproject.toml
└── vercel.json
```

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

---


## 🔮 Future roadmap

MeetMind is a working hackathon prototype with opportunities
for continued engineering and product development.

### Phase 1 — Reliability

- [ ] Fix frontend session-state issues
- [ ] Improve hosting reliability and cold-start latency
- [ ] Improve error handling and processing feedback
- [ ] Support larger audio recordings

### Phase 2 — Meeting intelligence

- [ ] Speaker identification
- [ ] Automatic deadline normalization
- [ ] Improved handling of ambiguous commitments
- [ ] Search across previous meetings

### Phase 3 — Collaboration and productivity

- [ ] Calendar and task-management integrations
- [ ] Collaborative meeting workspaces
- [ ] Automated meeting reminders
- [ ] Additional export and sharing options

These are proposed improvements, not currently implemented features.

---

## ⚠️ Important notes before trying MeetMind

**❗ Server cold start:** Render's free-tier server may spin down after 15 minutes of inactivity. The initial visit may take approximately 50–60 seconds or longer.

*(Future fix: Always-on hosting and improved deployment infrastructure.)*

**❗ Audio upload limit:** Individual audio uploads are currently limited to **100 MB**.

*(Future fix: Larger uploads, audio compression and background processing.)*

**❗ Processing multiple meetings:** Perform a hard refresh before uploading another meeting if you intend to generate its summary. Save any unsaved results before refreshing.

- **Mac (Chrome/Firefox):** `Cmd + Shift + R`
- **Mac (Safari):** `Option + Cmd + R`
- **Windows/Linux:** `Ctrl + Shift + R`

*(Future fix: Independent meeting sessions and automatic frontend state resets.)*

---

## 👥 Meet the minds behind MeetMind

<div align="center">

<h2>Team MeetMind</h2>

<p><em>Two builders. One shared vision.</em></p>

<table>
<tr>
<td align="center" width="300">
<a href="https://github.com/prrajjakta">
<img src="https://github.com/prrajjakta.png?size=200" width="140" alt="Prajakta Padwalkar">
</a>
<h2>Prajakta Padwalkar</h2>
<p>Co-creator & Developer</p>
<a href="https://github.com/prrajjakta">
<img src="https://img.shields.io/badge/GitHub-prrajjakta-181717?style=for-the-badge&logo=github" alt="Prajakta GitHub">
</a>
</td>
<td align="center" width="300">
<a href="https://github.com/Arpan-Patekar">
<img src="https://github.com/Arpan-Patekar.png?size=200" width="140" alt="Arpan Patekar">
</a>
<h2>Arpan Patekar</h2>
<p>Co-creator & Developer</p>
<a href="https://github.com/Arpan-Patekar">
<img src="https://img.shields.io/badge/GitHub-Arpan--Patekar-181717?style=for-the-badge&logo=github" alt="Arpan GitHub">
</a>
</td>
</tr>
</table>

<br>

<h3>Every voice matters. Every decision counts.</h3>

<p><em>Every commitment deserves follow-through.</em></p>

<strong>Built for the Sarvam AI Hackathon · December 2026</strong>

</div>
