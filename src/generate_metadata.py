import json

data = {
    "video": "sample_video.mp4",
    "scenes": [
        {
            "scene_id": 1,
            "description": "a man walking on the street",
            "tags": ["man", "walking", "street"]
        }
    ]
}

with open("output/metadata.json", "w") as f:
    json.dump(data, f, indent=4)

print("Metadata generated.")