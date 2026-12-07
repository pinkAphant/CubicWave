import argparse
import json
import os
from pathlib import Path

import fal_client

ROOT = Path(__file__).resolve().parent
DATASETS = {
    "landscape": "https://v3b.fal.media/files/b/0ab467e4/RNs7HFawHzMK9Gylx0L99_kolmogorov-landscape.zip",
    "person": "https://v3b.fal.media/files/b/0ab467e4/jYZTGDO1JcOMXJnE9AYmC_kolmogorov-person.zip",
    "vehicle": "https://v3b.fal.media/files/b/0ab467e4/sT8uBH9icNi9p5HDlNUv8_kolmogorov-vehicle.zip",
}


def main():
    parser = argparse.ArgumentParser(description="Train one Kolmogorov Krea 2 style LoRA.")
    parser.add_argument("name", choices=sorted(DATASETS))
    parser.add_argument("--zip", dest="zip_path", type=Path, help="Local Round-2 dataset .zip from Arena Voter (uploads via fal_client).")
    parser.add_argument("--tag", default="", help="Optional suffix for weights receipt filename (e.g. round2).")
    parser.add_argument("--steps", type=int, default=1000)
    parser.add_argument("--resolution", type=int, choices=(768, 1024), default=1024)
    parser.add_argument("--learning-rate", type=float, default=0.0005)
    args = parser.parse_args()

    if not os.environ.get("FAL_KEY"):
        raise SystemExit("FAL_KEY is not set in this runtime. No request was submitted.")
    if not 50 <= args.steps <= 10000:
        raise SystemExit("steps must be between 50 and 10000.")

    output_dir = ROOT / "weights"
    output_dir.mkdir(exist_ok=True)
    suffix = f"-{args.tag}" if args.tag else ("-round2" if args.zip_path else "")
    stem = f"{args.name}-{args.steps}steps-{args.resolution}{suffix}"
    request_path = output_dir / f"{stem}.request.json"
    result_path = output_dir / f"{stem}.result.json"
    if args.zip_path:
        if not args.zip_path.is_file():
            raise SystemExit(f"Dataset zip not found: {args.zip_path}")
        print(f"Uploading {args.zip_path} to fal storage...", flush=True)
        data_url = fal_client.upload_file(str(args.zip_path))
    else:
        data_url = DATASETS[args.name]
    arguments = {
        "images_data_url": data_url,
        "steps": args.steps,
        "resolution": args.resolution,
        "learning_rate": args.learning_rate,
        "auto_captioning": "Off",
        "trigger_phrase": "",
    }

    def record_request(request_id):
        request_path.write_text(json.dumps({
            "name": args.name,
            "request_id": request_id,
            "endpoint": "fal-ai/krea-2-trainer",
            "arguments": arguments,
        }, indent=2))
        print(f"Queued {args.name}; request ID saved to {request_path}", flush=True)

    print(f"Submitting {args.name}: {args.steps} steps at {args.resolution}.", flush=True)
    result = fal_client.subscribe(
        "fal-ai/krea-2-trainer",
        arguments=arguments,
        with_logs=True,
        on_enqueue=record_request,
    )
    result_path.write_text(json.dumps({
        "name": args.name,
        "endpoint": "fal-ai/krea-2-trainer",
        "arguments": arguments,
        "result": result,
    }, indent=2))
    print(json.dumps(result, indent=2), flush=True)
    print(f"Completed. Result saved to {result_path}", flush=True)


if __name__ == "__main__":
    main()
