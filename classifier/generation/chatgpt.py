"""One place that calls ChatGPT for Part 2, and keeps a record of every call.

Every call saves one JSON file under <out_dir>/raw/ with the model, the settings,
the exact prompt that was sent, the reply and the token counts. These files are
the record of the generation run.

The API key is read from the environment variable OPENAI_API_KEY. In Colab, the
notebook copies it there from Colab Secrets. Never write the key into a file.
"""
import hashlib
import json
import os
import time
from pathlib import Path

MODEL = "gpt-6.2-sol"
EFFORT = "medium"          # reasoning effort
MAX_OUTPUT_TOKENS = 20000  # room for the reasoning and the JSON reply
TRIES = 3

HERE = Path(__file__).resolve().parent
PROMPTS = HERE / "prompts"


def fill(prompt_file, **values):
    """Read a prompt file and fill in its {placeholders}."""
    text = (PROMPTS / prompt_file).read_text()
    for key, value in values.items():
        text = text.replace("{" + key + "}", str(value))
    return text


def _client():
    from openai import OpenAI
    if not os.environ.get("OPENAI_API_KEY"):
        raise SystemExit("OPENAI_API_KEY is not set. In Colab, add it under Secrets (key icon).")
    return OpenAI()


def ask(prompt, tag, out_dir, prompt_file="", model=MODEL, effort=EFFORT, client=None):
    """Send one prompt, save the record, and return the reply parsed as JSON."""
    client = client or _client()
    raw_dir = Path(out_dir) / "raw"
    raw_dir.mkdir(parents=True, exist_ok=True)
    last_error = None
    for attempt in range(1, TRIES + 1):
        try:
            response = client.responses.create(
                model=model,
                input=prompt,
                reasoning={"effort": effort},
                text={"format": {"type": "json_object"}},
                max_output_tokens=MAX_OUTPUT_TOKENS,
            )
            status = getattr(response, "status", "completed")
            text = response.output_text
            if status != "completed":
                raise RuntimeError(f"reply not completed (status {status}); it may be cut off")
            parsed = json.loads(text)
            usage = getattr(response, "usage", None)
            record = {
                "tag": tag,
                "time": time.strftime("%Y-%m-%d %H:%M:%S %Z"),
                "model_requested": model,
                "model_returned": getattr(response, "model", ""),
                "reasoning_effort": effort,
                "max_output_tokens": MAX_OUTPUT_TOKENS,
                "prompt_file": prompt_file,
                "prompt_sha256": hashlib.sha256(prompt.encode()).hexdigest()[:16],
                "prompt": prompt,
                "reply": text,
                "input_tokens": getattr(usage, "input_tokens", None),
                "output_tokens": getattr(usage, "output_tokens", None),
                "attempt": attempt,
            }
            (raw_dir / f"{tag}.json").write_text(json.dumps(record, indent=1, ensure_ascii=False))
            return parsed
        except Exception as error:  # network error, cut-off reply or reply that is not JSON
            last_error = error
            print(f"  attempt {attempt} for {tag} failed: {error}", flush=True)
            time.sleep(5 * attempt)
    raise RuntimeError(f"{tag}: no usable reply after {TRIES} attempts: {last_error}")
