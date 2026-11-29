#!/usr/bin/env python3
"""Generate clean Polish neural narration clips and exact durations for the KapiKluska film."""
import asyncio
import json
import pathlib
import subprocess

import edge_tts

ROOT = pathlib.Path(__file__).resolve().parent
OUT = ROOT / "out"
SCRIPT = ROOT / "script.json"
VOICE = "pl-PL-MarekNeural"
RATE = "-6%"
PITCH = "+0Hz"
VOLUME = "+0%"

def duration(path: pathlib.Path) -> float:
    return float(subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1", str(path)
    ], text=True).strip())

async def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    scenes = json.loads(SCRIPT.read_text(encoding="utf-8"))
    voices = await edge_tts.list_voices()
    if not any(v.get("ShortName") == VOICE for v in voices):
        raise RuntimeError(f"Polish neural voice unavailable: {VOICE}")
    timing = {"voice": VOICE, "rate": RATE, "pitch": PITCH, "scenes": []}
    for i, scene in enumerate(scenes, 1):
        if len(scene["pl"]) != len(scene["en"]):
            raise ValueError(f"PL/EN subtitle mismatch in scene {i}")
        row = {"scene": i, "sentences": []}
        for j, text in enumerate(scene["pl"], 1):
            target = OUT / f"voice_{i:02d}_{j:02d}.mp3"
            communicate = edge_tts.Communicate(
                text=text, voice=VOICE, rate=RATE, pitch=PITCH, volume=VOLUME
            )
            await communicate.save(str(target))
            if not target.exists() or target.stat().st_size < 2048:
                raise RuntimeError(f"Empty or invalid TTS output: {target.name}")
            seconds = duration(target)
            if seconds < 0.8:
                raise RuntimeError(f"Suspiciously short narration clip: {target.name}")
            row["sentences"].append({
                "pl": text, "en": scene["en"][j - 1],
                "file": target.name, "duration": round(seconds, 4)
            })
            print(f"{target.name}: {seconds:.2f}s", flush=True)
            await asyncio.sleep(0.18)
        timing["scenes"].append(row)
    (OUT / "timings.json").write_text(
        json.dumps(timing, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"Generated {sum(len(s['sentences']) for s in timing['scenes'])} Polish neural clips.")
    print(f"Voice: {VOICE}; rate: {RATE}; pitch: {PITCH}")

if __name__ == "__main__":
    asyncio.run(main())
