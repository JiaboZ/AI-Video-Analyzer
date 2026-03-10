import subprocess
import os

os.makedirs("frames", exist_ok=True)

command = [
    "ffmpeg",
    "-i",
    "videos/sample_video.mp4",
    "-vf",
    "fps=1",
    "frames/frame_%04d.jpg"
]

subprocess.run(command)

print("Frames extracted.")