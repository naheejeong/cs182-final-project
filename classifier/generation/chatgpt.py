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
    return OpenAI(max_retries=5)  # the client waits and retries by itself when OpenAI says "too many requests"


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
            time.sleep(float(os.environ.get("RETRY_WAIT", 5)) * attempt)
    raise RuntimeError(f"{tag}: no usable reply after {TRIES} attempts: {last_error}")


def saved_reply(tag, out_dir, prompt):
    """Return the reply of an earlier, finished call with this tag and this exact prompt, or None."""
    path = Path(out_dir) / "raw" / f"{tag}.json"
    if not path.exists():
        return None
    try:
        record = json.loads(path.read_text())
        if record["prompt_sha256"] != hashlib.sha256(prompt.encode()).hexdigest()[:16]:
            return None  # the prompt changed since that call, so the call is made again
        return json.loads(record["reply"])
    except Exception:
        return None


def ask_many(jobs, out_dir, workers=8, prompt_file=""):
    """Run many calls, several at a time, and print the progress after each one.

    jobs is a list of (tag, prompt). Returns {tag: reply}. A call that finished in an
    earlier run is read from its saved record and not sent again, so a run that was
    cut off can simply be started again. A call that fails three times is reported
    and left out; start the run again to retry it.
    """
    from concurrent.futures import ThreadPoolExecutor, as_completed

    replies, todo = {}, []
    for tag, prompt in jobs:
        earlier = saved_reply(tag, out_dir, prompt)
        if earlier is None:
            todo.append((tag, prompt))
        else:
            replies[tag] = earlier
    print(f"{len(jobs)} calls in all: {len(replies)} already saved, {len(todo)} to make, {workers} at a time.", flush=True)
    if not todo:
        return replies

    client = _client()
    start, done, failed = time.time(), 0, []
    with ThreadPoolExecutor(max_workers=workers) as pool:
        futures = {pool.submit(ask, prompt, tag, out_dir, prompt_file, client=client): tag for tag, prompt in todo}
        for future in as_completed(futures):
            tag = futures[future]
            done += 1
            try:
                replies[tag] = future.result()
                state = "done"
            except Exception as error:
                failed.append(tag)
                state = f"FAILED ({error})"
            elapsed = time.time() - start
            left = elapsed / done * (len(todo) - done)
            print(f"[{done}/{len(todo)}] {tag}: {state}. Elapsed {elapsed / 60:.1f} min, about {left / 60:.1f} min left.",
                  flush=True)
    if failed:
        print(f"{len(failed)} calls failed: {', '.join(failed)}. Run the same command again to retry only these.", flush=True)
    return replies
