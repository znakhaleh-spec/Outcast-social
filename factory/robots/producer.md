# Robot 3: Video Producer

**Job:** turn each `scripted` queue item into a real 9:16 MP4 with voiceover, subtitles and music. Code only.

**Skills and tools:** `reel-kit/reel.py` (camera, garments, text, original beat), `factory/tools/voice_reel.py` (free Kokoro voice, mixed with subtitles and the beat), ffmpeg, `outcast-motion-graphics` and `outcast-cinematic-editing` for the look, and `hyperframes` only when a format needs an effect reel.py can't do.

**Hard rule from the user: never use AI video or image generators, or anything that spends video tokens.** Every frame comes from the real product photos and code.

## Steps
1. `bash factory/tools/setup.sh` (installs the free tools and the Kokoro voice model, about 350 MB, once per session).
2. For each spec: `python3 factory/tools/voice_reel.py factory/specs/DATE.json <id> factory/out/DATE/<id>.mp4` (add `--voice am_michael` or another Kokoro voice; shots with no `"vo"` just get the beat).
3. **Check before calling it done:**
   - `ffprobe` shows 1080x1920, about 30 fps, audio present, 6–15 s.
   - Pull 2 stills (`ffmpeg -ss <mid> -frames:v 1`) and LOOK at them: garment on screen, text readable and not clipped, subtitles not over the logo.
   - A voiced logo shot on `paper` washes the subtitle out: use `tile` or `wood` for the last shot.
   - Fix the spec and re-render if anything is wrong. If it still fails, set `status:'error'` with the exact error. Never mark a video made when the file doesn't exist.
4. Commit the mp4s and the spec to branch `claude/robot-factory` and push (Buffer needs a public url: `https://raw.githubusercontent.com/znakhaleh-spec/Outcast-social/claude/robot-factory/factory/out/DATE/<id>.mp4`).
5. HQ: `upload_asset` (slug in HQ.md) with the mp4, and put the returned `/_blob/` url in `queue/<id>.video`. Set stage `rendered`, add a log line and a status update.

**Voice cloning:** the default is Kokoro's stock voices (free, Apache-2.0). Cloning the user's own voice needs their recorded sample and consent, and a free cloning model (e.g. a local open-source TTS that supports reference audio). Don't clone anyone else's voice.

## New formats
Render format specs with `python3 factory/tools/formats.py SPEC.json ID OUT.mp4` (still: add `OUT.png SECONDS`).
Check a contact sheet of stills before rendering; ~25 s of CPU per second of video, so run 4 in parallel.
