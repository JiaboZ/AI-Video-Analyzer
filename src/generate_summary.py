captions = [
    "a man walking on the street",
    "two people sitting in a cafe"
]

summary = "This video shows " + ", then ".join(captions)

with open("output/video_summary.txt", "w") as f:
    f.write(summary)

print("Summary generated.")