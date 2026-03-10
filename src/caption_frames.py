import os
import json
from PIL import Image
from transformers import BlipProcessor, BlipForConditionalGeneration

processor = BlipProcessor.from_pretrained(
    "Salesforce/blip-image-captioning-base"
)

model = BlipForConditionalGeneration.from_pretrained(
    "Salesforce/blip-image-captioning-base"
)

frame_folder = "frames"

results = []

for file in os.listdir(frame_folder):

    if file.endswith(".jpg"):

        path = os.path.join(frame_folder, file)

        image = Image.open(path).convert("RGB")

        inputs = processor(image, return_tensors="pt")

        out = model.generate(**inputs)

        caption = processor.decode(out[0], skip_special_tokens=True)

        print(file, caption)

        results.append({
            "frame": file,
            "caption": caption
        })

with open("output/captions.json", "w") as f:
    json.dump(results, f, indent=4)

print("Captions saved.")