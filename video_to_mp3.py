"""Convert course videos to MP3 audio files using ffmpeg.

This script scans the `videos/` directory and converts each file to an MP3
in `audios/`. It expects filenames that include a tutorial number and title,
e.g., "Tutorial #01 ｜ Intro [1080p].mp4", and will emit
"audios/01_Intro.mp3". Adjust parsing as needed for your naming scheme.
"""

import os
import subprocess

files = os.listdir("videos")
for file in files:
    # Parse tutorial number and title from filename; update if your naming differs
    tutorial_number = file.split(" [")[0].split(" #")[1]
    file_name = file.split(" ｜ ")[0]
    print(tutorial_number, file_name)
    subprocess.run(["ffmpeg", "-i", f"videos/{file}", f"audios/{tutorial_number}_{file_name}.mp3"])