import json
from pathlib import Path

import fal_client

ROOT = Path.home() / "kolmogorov-lora" / "weights"
ENDPOINT = "fal-ai/krea-2-trainer"

ARGUMENTS = {
    "images_data_url": "https://v3b.fal.media/files/b/0ab467e4/RNs7HFawHzMK9Gylx0L99_kolmogorov-landscape.zip",
    "steps": 1000,
    "resolution": 1024,
    "learning_rate": 0.0005,
    "auto_captioning": "Off",
    "trigger_phrase": "",
}


def on_enqueue(request_id):
    path = ROOT / "landscape.request.json"
    path.write_text(json.dumps({
        "request_id": request_id,
        "endpoint": ENDPOINT,
        "arguments": ARGUMENTS,
    }, indent=2))
    print(f"\nQueued request: {request_id}", flush=True)
    print(f"Request ID saved to: {path}", flush=True)


print("Submitting landscape training: 1000 steps at 1024.", flush=True)

result = fal_client.subscribe(
    ENDPOINT,
    arguments=ARGUMENTS,
    with_logs=True,
    on_enqueue=on_enqueue,
)

result_path = ROOT / "landscape.result.json"
result_path.write_text(json.dumps(result, indent=2, default=str))

print(json.dumps(result, indent=2, default=str), flush=True)
print(f"Completed. Result saved to: {result_path}", flush=True)
