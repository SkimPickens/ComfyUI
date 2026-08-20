#This is an example that describes an image using a vision LLM through the Hugging Face
#Inference Providers router (https://huggingface.co/docs/inference-providers).
#It is a standalone script, unrelated to the ComfyUI server/API - it just shows how to call
#Hugging Face directly from Python. Set the HF_TOKEN environment variable before running it.

#NOTE: huggingface_hub (https://github.com/huggingface/huggingface_hub) - pip install huggingface_hub

import os
from huggingface_hub import InferenceClient

client = InferenceClient(
    api_key=os.environ["HF_TOKEN"],
)

stream = client.chat.completions.create(
    model="JonathanColetti/Qwen3.8-27B-Uncensored:fastest",
    messages=[
        {
            "role": "user",
            "content": [
                {
                    "type": "text",
                    "text": "Describe this image in one sentence."
                },
                {
                    "type": "image_url",
                    "image_url": {
                        "url": "https://cdn.britannica.com/61/93061-050-99147DCE/Statue-of-Liberty-Island-New-York-Bay.jpg"
                    }
                }
            ]
        }
    ],
    stream=True,
)

for chunk in stream:
    print(chunk.choices[0].delta.content, end="")
