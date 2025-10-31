"""Transcribe MP3 audio files to JSON chunks using Whisper.

For each audio file in `audios/`, this script uses the Whisper `large-v2`
model to transcribe and translate speech to English (`task="translate"`).
It writes a JSON per audio to `jsons/` containing segment-level chunks with
metadata: course number, title, start/end timestamps, and text.
"""

import whisper
import json
import os

model = whisper.load_model("large-v2")  # adjust to a smaller model if needed

audios = os.listdir("audios")  # iterate over all MP3 files in the folder

for audio in audios:
    # Expected filename format from `video_to_mp3.py`: "{number}_{title}.mp3"
    if ("_" in audio):
        number = audio.split("_")[0]
        title = audio.split("_")[1][:-4]
        print(number, title)
        # Transcribe and translate to English; set language to original speech language if known
        result = model.transcribe(
            audio=f"audios/{audio}",
            # audio = f"audios/sample.mp3",
            language="hi",
            task="translate",
            word_timestamps=False,
        )

        chunks = []
        for segment in result["segments"]:
            chunks.append({
                "number": number,
                "title": title,
                "start": segment["start"],
                "end": segment["end"],
                "text": segment["text"],
            })

        chunks_with_metadata = {"chunks": chunks, "text": result["text"]}

        with open(f"jsons/{audio}.json", "w") as f:
            json.dump(chunks_with_metadata, f)