"""Render an OUTCAST reel with an AI voiceover and on-screen subtitles. Code only: no AI video.

  python3 factory/tools/voice_reel.py SPEC.json ID OUT.mp4 [--voice am_michael]

SPEC.json uses reel-kit's format (see reel-kit/README.md). Add "vo" to any shot: the line is
spoken by the free local Kokoro voice and shown on screen as that shot's subtitle (it replaces
"txt"). Shot lengths grow to fit the line and snap to 0.5 s so cuts stay on the beat.
The beat is lowered under the voice. Needs factory/tools/setup.sh to have run once.
"""
import sys, os, json, math, subprocess, tempfile, wave
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
MODELS = os.environ.get("KOKORO_DIR", os.path.expanduser("~/.cache/kokoro"))
sys.path.insert(0, os.path.join(ROOT, "reel-kit"))


def split_lines(text, width=24):
    """Break a subtitle into short lines so it fits the 940 px text box."""
    out, line = [], ""
    for w in text.split():
        if line and len(line) + 1 + len(w) > width:
            out.append(line)
            line = w
        else:
            line = (line + " " + w).strip()
    return "\n".join(out + [line])


def main():
    args = sys.argv[1:]
    voice = "am_michael"
    if "--voice" in args:
        i = args.index("--voice")
        voice = args[i + 1]
        del args[i:i + 2]
    spec_path, rid, out = args
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    spec = json.load(open(spec_path))[rid]

    from kokoro_onnx import Kokoro
    tts = Kokoro(os.path.join(MODELS, "kokoro-v1.0.onnx"), os.path.join(MODELS, "voices-v1.0.bin"))

    clips, t = [], 0.0
    for s in spec["shots"]:
        if s.get("vo"):
            audio, sr = tts.create(s["vo"], voice=voice, speed=1.05, lang="en-us")
            need = len(audio) / sr + 0.4
            s["d"] = max(s["d"], math.ceil(need * 2) / 2)
            s["txt"] = split_lines(s["vo"])
            s.setdefault("ty", 1450)
            clips.append((t + 0.15, audio, sr))
        t += s["d"]

    import reel
    with tempfile.TemporaryDirectory() as d:
        silent = os.path.join(d, "v.mp4")
        tmp_spec = os.path.join(d, "s.json")
        json.dump({rid: spec}, open(tmp_spec, "w"))
        subprocess.run([sys.executable, os.path.join(ROOT, "reel-kit", "reel.py"), tmp_spec, rid, silent], check=True)
        if not clips:
            os.replace(silent, out)
            print("ok", out, "(no voiceover)")
            return
        sr = clips[0][2]
        track = np.zeros(int((t + 1) * sr), np.float32)
        for start, a, _ in clips:
            i = int(start * sr)
            track[i:i + len(a)] += a[: len(track) - i]
        track = np.clip(track * 0.95, -1, 1)
        vo = os.path.join(d, "vo.wav")
        with wave.open(vo, "wb") as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
            w.writeframes((track * 32767).astype("<i2").tobytes())
        ff = reel.imageio_ffmpeg.get_ffmpeg_exe()
        subprocess.run([ff, "-y", "-loglevel", "error", "-i", silent, "-i", vo, "-filter_complex",
                        "[0:a]volume=0.35[b];[1:a]volume=1.6[v];[b][v]amix=inputs=2:duration=first:normalize=0[a]",
                        "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k",
                        "-movflags", "+faststart", out], check=True)
    print("ok", out, round(t, 1), "s", os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
