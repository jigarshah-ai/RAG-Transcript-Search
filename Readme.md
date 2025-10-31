## RAG-based AI Teaching Assistant

This project builds a lightweight Retrieval-Augmented Generation (RAG) workflow to answer questions about your own course videos. It converts videos to audio, transcribes and translates them into JSON subtitles, generates vector embeddings, and then queries an LLM with the most relevant chunks to produce helpful, time-stamped answers.

### Features
- Video to MP3 conversion using `ffmpeg`
- Transcription and translation to English using `openai-whisper`
- Chunked JSON generation with timestamps and titles
- Embedding generation using a local embedding model via `Ollama`
- Similarity search over chunks using cosine similarity
- Prompt construction and LLM inference via `Ollama`

---

### Prerequisites
- Python 3.9+
- `ffmpeg` installed and available on PATH
- `Ollama` running locally (`bge-m3` for embeddings and a chat model like `llama3.2`)
- Python packages: `openai-whisper`, `numpy`, `pandas`, `scikit-learn`, `joblib`, `requests`

Install Python deps:

```bash
pip install openai-whisper numpy pandas scikit-learn joblib requests
```

Install and run Ollama, then pull required models:

```bash
ollama pull bge-m3
ollama pull llama3.2
ollama serve
```

---

### Repository Structure
- `videos/`            Your input video files
- `audios/`            Generated MP3 audio files
- `jsons/`             Transcripts as JSON
- `video_to_mp3.py`    Convert videos → MP3 (via `ffmpeg`)
- `mp3_to_json.py`     Transcribe MP3s → JSON (Whisper)
- `preprocess_json.py` Create embeddings and save dataframe (`embeddings.joblib`)
- `process_incoming.py`RAG query pipeline (retrieval + prompt + LLM)
- `prompt.txt`         Last generated prompt (for debugging)
- `response.txt`       Last LLM response (for debugging)

Create folders if missing:

```bash
mkdir -p videos audios jsons
```

---

### Usage
1) Collect your course videos
- Place video files in the `videos/` folder.

2) Convert videos to MP3

```bash
python video_to_mp3.py
```

This script expects filenames that contain a tutorial number and title (e.g., `Tutorial #01 ｜ Intro [1080p].mp4`) and will create `audios/01_Intro.mp3`.

3) Transcribe MP3s to JSON

```bash
python mp3_to_json.py
```

This uses Whisper (`large-v2`) with `task="translate"` to translate to English and writes transcript chunks to `jsons/{audio}.json`.

4) Generate embeddings and persist dataframe

```bash
python preprocess_json.py
```

This compiles all chunks across JSONs, calls the local `bge-m3` embedding model via `Ollama`, and saves a `pandas` dataframe with metadata and embeddings to `embeddings.joblib`.

5) Ask questions (RAG pipeline)

```bash
python process_incoming.py
```

Enter a question at the prompt. The script retrieves the top similar chunks, constructs a prompt, queries the LLM (e.g., `llama3.2`), prints, and saves the response.

---

### Configuration Notes
- Ollama endpoints are assumed at `http://localhost:11434`.
- Embedding model: `bge-m3`
- Generation model: `llama3.2` (can be changed in `process_incoming.py`)
- Whisper model: `large-v2` (can be changed in `mp3_to_json.py`)

---

### Tips for Better Results
- Ensure your videos have clear audio for accurate transcription.
- Keep chunk sizes natural; Whisper segments are used as-is.
- Use descriptive file names so `video_to_mp3.py` can parse number/title.

---

### Pushing to GitHub
Initialize the repository, commit, and push:

```bash
git init
git add .
git commit -m "Initial commit: RAG teaching assistant pipeline"
git branch -M main
git remote add origin https://github.com/<your-username>/<your-repo>.git
git push -u origin main
```

Consider adding a `.gitignore` (e.g., to ignore `__pycache__/`, `*.joblib`, large media files) before the first commit.

---

### License
Add your preferred license (MIT, Apache-2.0, etc.).

