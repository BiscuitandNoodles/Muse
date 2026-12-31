#!/usr/bin/env python3
"""
BISCUIT & NOODLES - Episode 4 "Operation Shadow!" - one-click episode maker.

What this script does, start to finish, with NO manual steps:
  1. Uploads the two character reference sheets (Biscuit + Noodles).
  2. For each of the 7 scenes: creates a still picture of the scene using the
     reference sheets (so the characters look identical in every scene),
     then animates that picture into a real moving video clip with Kling AI
     (native voices + sound), using the EXACT dialogue lines from the script.
  3. Downloads all clips, joins them into one vertical video, burns in the
     English subtitles, and saves:  Ep4_Operation_Shadow.mp4

BEFORE YOU RUN (one-time setup, ~10 minutes):
  a) Install Python 3 from https://www.python.org/downloads/
     (on Windows, tick "Add Python to PATH" during install)
  b) Install FFmpeg:  Windows: https://www.gyan.dev/ffmpeg/builds/  (add to PATH)
                      Mac:     brew install ffmpeg
  c) In a terminal / command prompt, in THIS folder, run:
         pip install fal-client requests
  d) Create a free account at https://fal.ai  ->  Dashboard -> API Keys ->
     create a key. Add a few dollars of credit (pay-as-you-go, no subscription).
  e) Put your key on the FAL_KEY line below (between the quotes).
  f) Keep biscuit-fur-sheet.webp and noodles-fur-sheet.webp in this same folder.

RUN IT:
     python make_episode4.py

Cost: roughly $9-12 per full run at fal.ai prices (Dec 2026) - about $0.30 of
still pictures + about $0.14 per second of Kling video with sound.
If the script stops halfway, just run it again: finished scenes are kept and
NOT re-generated, so you never pay twice for the same scene.
"""

import base64
import os
import subprocess
import sys
import time

# --------------------------------------------------------------------------
# YOUR API KEY - paste it between the quotes:
FAL_KEY = ""
# --------------------------------------------------------------------------

HERE = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.join(HERE, "build")
os.makedirs(WORK, exist_ok=True)

# If the character sheets are stored as .b64 text files (the GitHub copy does
# this, because GitHub snapshots here carry text only), decode them back to
# the real .webp images before anything else. The text may be split into
# numbered parts (.b64.part1, .b64.part2, ...) - join those first.
import glob as _glob
for _sheet in ("biscuit-fur-sheet", "noodles-fur-sheet"):
    _webp = os.path.join(HERE, _sheet + ".webp")
    _b64 = _webp + ".b64"
    if not os.path.exists(_webp):
        if not os.path.exists(_b64):
            _parts = sorted(_glob.glob(_b64 + ".part*"))
            if _parts:
                with open(_b64, "w", encoding="utf-8") as _out:
                    for _p in _parts:
                        with open(_p, "r", encoding="utf-8") as _f:
                            _out.write(_f.read())
        if os.path.exists(_b64):
            with open(_b64, "r", encoding="utf-8") as _f, open(_webp, "wb") as _out:
                _out.write(base64.b64decode(_f.read()))

if FAL_KEY:
    os.environ["FAL_KEY"] = FAL_KEY
if not os.environ.get("FAL_KEY"):
    sys.exit("STOP: paste your fal.ai API key on the FAL_KEY line at the top of this file first.")

try:
    import requests
    import fal_client
except ImportError:
    sys.exit("STOP: run this first:  pip install fal-client requests")

if subprocess.call(["ffmpeg", "-version"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL) != 0:
    sys.exit("STOP: ffmpeg is not installed or not on PATH. See the instructions at the top of this file.")

# ---------------------------------------------------------------------------
# The look - used in every prompt so all scenes match.
STYLE = (
    "Handmade needle-felted wool puppets with thick natural fur, visible fur strands and whiskers, "
    "imperfect handmade miniature playground set, warm natural sunlight, choppy stop-motion stepping "
    "movement, phone-filmed warmth. NEVER glossy CGI, never plastic, never smooth 3D render. "
    "Vertical 9:16. Child-safe and gentle. No text, no words, no subtitles, no watermark in the picture. "
    "ONE single full-frame scene showing ONE moment in time - never a collage, never split-screen, "
    "never multiple panels, never a storyboard grid, never a character sheet layout."
)
NOODLES = "NOODLES: tiny pug puppy, huge floppy ears, enormous sparkling eyes WIDE OPEN, bright, excited and happy, tiny blue superhero cape, hyper and bouncy"
BISCUIT = "BISCUIT: extremely chubby round orange tabby cat, tiny red bow tie, sleepy half-closed eyes, lazy and deadpan"

# ---------------------------------------------------------------------------
# THE SCRIPT - Episode 4 "Operation Shadow!" (locked - exact dialogue lines)
# Each scene: still = the picture to create, video = the motion + spoken lines,
# lines = the subtitles (speaker, exact text), seconds = clip length.
SCENES = [
    {
        "name": "S1_hook",
        "seconds": 10,
        "still": f"Sunny playground with a small slide and soft mats. {NOODLES} fills the frame in a huge close-up, whisper-shouting with excitement. On the soft ground behind him his shadow looks HUGE. {STYLE}",
        "video": (
            f"{NOODLES} whisper-shouts in a squeaky fast excited puppy voice: 'Operation Shadow is a GO!' "
            "He turns around, sees his huge shadow on the ground behind him, gasps and squeaks: 'It's FOLLOWING me!' "
            f"Cut to {BISCUIT} napping in the shade under the slide on a soft mat; one eye opens slowly and he says in a slow deep lazy deadpan voice: "
            "'I shall supervise... from this nap.' Real stop-motion puppet movement, movement every 2 seconds, playful pop sound effects, light cheerful original music."
        ),
        "lines": [("NOODLES", "Operation Shadow is a GO!"),
                  ("NOODLES", "It's FOLLOWING me!"),
                  ("BISCUIT", "I shall supervise... from this nap.")],
    },
    {
        "name": "S2_build1",
        "seconds": 10,
        "still": f"Sunny playground, soft mats. {NOODLES} tiptoeing away very slowly, looking back over his shoulder; his big shadow on the ground tiptoes in the same pose. {BISCUIT} asleep under the slide in the background. {STYLE}",
        "video": (
            f"{NOODLES} tiptoes away very slowly; his shadow on the ground tiptoes too, copying him exactly. "
            "He tiptoes faster; the shadow tiptoes faster. He freezes; the shadow freezes. A squeak/pop sound on every step. "
            "Noodles whispers in his squeaky puppy voice: 'Stop copying me!' Biscuit snores under the slide. "
            "Real stop-motion puppet movement, funny comic timing."
        ),
        "lines": [("NOODLES", "Stop copying me!")],
    },
    {
        "name": "S3_build2",
        "seconds": 10,
        "still": f"Sunny playground, soft mats. {NOODLES} mid tiny-hop to the left; his shadow hops with him on the ground. {BISCUIT} asleep on his side nearby, his big round belly in the sunlight. {STYLE}",
        "video": (
            f"{NOODLES} does a tiny hop to the left, landing on a soft mat with a boing sound; his shadow hops left too. "
            "He hops right; the shadow hops right. Then Noodles looks straight at the camera and asks in his squeaky excited voice: "
            "'Can YOU see my shadow? Point to it!' He pauses, waiting. The shadow is now stretched across Biscuit's big round belly "
            f"as Biscuit rolls over in his sleep. {BISCUIT}, eyes still closed, says deadpan: 'It is on the king.' "
            "Real stop-motion puppet movement, boing sound on every hop."
        ),
        "lines": [("NOODLES", "Can YOU see my shadow? Point to it!"),
                  ("BISCUIT", "It is on the king.")],
    },
    {
        "name": "S4_adbreak",
        "seconds": 10,
        "still": f"Sunny playground. {NOODLES} proudly holding up a pair of tiny bright toy socks. {BISCUIT} lying beside him, one paw raised wearing a tiny sock, eyes half closed. Cheerful and silly. {STYLE}",
        "video": (
            "Cheerful jingle. "
            f"{NOODLES} holds up tiny bright socks and announces in his squeaky excited voice: 'Squeaky Shadow Socks! Every step goes SQUEAK!' "
            "He takes three steps and every step squeaks loudly; his shadow steps with him. "
            f"{BISCUIT}, without moving his body, lifts one paw wearing a sock and says deadpan: 'Squeak. Supervised.' "
            "Real stop-motion puppet movement, playful squeak sound effects."
        ),
        "lines": [("NOODLES", "Squeaky Shadow Socks! Every step goes SQUEAK!"),
                  ("BISCUIT", "Squeak. Supervised."),
                  ("", "Squeaky Shadow Socks - a pretend toy!")],
    },
    {
        "name": "S5_twist",
        "seconds": 10,
        "still": f"Sunny playground, soft mats. {NOODLES} standing proudly with his big dark shadow stretched on the ground beside him. A soft white cloud is drifting toward the sun. {BISCUIT} asleep in the background. {STYLE}",
        "video": (
            "A soft white cloud drifts across the sun; the light dims and Noodles' shadow VANISHES from the ground. "
            f"{NOODLES} looks left, right, under his paws, spinning around searching, and says sadly in a quiet squeaky voice: 'Shadow? Where did you go?' "
            "He sits down small and wobbly, ears drooping, and whispers: 'I... I miss him.' "
            "Then the sun peeks back, the light brightens and the shadow RETURNS. Noodles slowly waves one paw - the shadow waves back. "
            "Noodles gasps, grins huge and says: 'He's not scary... he's MY friend! He copies my brave!' "
            "He strikes a brave little hero pose, chest out, cape fluttering; his shadow does a GIANT hero pose. "
            "Real stop-motion puppet movement throughout, gentle emotional music."
        ),
        "lines": [("NOODLES", "Shadow? Where did you go?"),
                  ("NOODLES", "I... I miss him."),
                  ("NOODLES", "He's not scary... he's MY friend! He copies my brave!")],
    },
    {
        "name": "S6_ending",
        "seconds": 10,
        "still": f"Sunny playground with a small slide and a low climbing dome with thick soft mats below. {NOODLES} standing proudly at the top of one low step, his big brave shadow beside him. {BISCUIT} watching with both eyes open, warm expression. {STYLE}",
        "video": (
            f"{NOODLES}, still a little wobbly, climbs ONE low step of the climbing dome (thick soft mat below) and slides down the small slide "
            "into the soft mat, laughing, his big brave shadow beside him the whole way. "
            f"{BISCUIT} opens both eyes and says deadpan but warm: 'Brave... and still a nap.' "
            "Noodles turns to the camera and says proudly: 'Being brave means trying, even when you feel wobbly!' Both of them laugh together. "
            "Real stop-motion puppet movement, happy warm ending."
        ),
        "lines": [("BISCUIT", "Brave... and still a nap."),
                  ("NOODLES", "Being brave means trying, even when you feel wobbly!")],
    },
    {
        "name": "S7_teaser",
        "seconds": 5,
        "still": f"Playground ground in warm sunlight. A huge KITE shadow shaped a little like a dragon is swooping across the ground. {NOODLES} in a huge face close-up, gasping with excitement, same framing as the opening hook. {STYLE}",
        "video": (
            "A kite shadow swoops across the ground like a dragon. "
            f"{NOODLES}' huge face fills the frame, gasping with excitement, and he shouts in his squeaky voice: 'Tomorrow... Operation Kite is a GO!' "
            "Real stop-motion puppet movement, playful dramatic whoosh sound."
        ),
        "lines": [("NOODLES", "Tomorrow... Operation Kite is a GO!")],
    },
]

IMAGE_MODEL = "fal-ai/nano-banana/edit"                       # still pictures from reference sheets
VIDEO_MODEL = "fal-ai/kling-video/v2.6/pro/image-to-video"     # Kling 2.6 Pro, native sound


def fal_call(model, arguments):
    """Call a fal model; if optional arguments are rejected, retry with the basics only."""
    try:
        return fal_client.subscribe(model, arguments=arguments, with_logs=False)
    except Exception as e:
        print(f"   (retrying with basic settings after: {e})")
        basic = {k: arguments[k] for k in ("prompt", "image_url", "image_urls") if k in arguments}
        return fal_client.subscribe(model, arguments=basic, with_logs=False)


def download(url, path):
    r = requests.get(url, timeout=300)
    r.raise_for_status()
    with open(path, "wb") as f:
        f.write(r.content)


def srt_time(seconds):
    ms = int(round(seconds * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def main():
    print("Uploading character reference sheets...")
    biscuit_url = fal_client.upload_file(os.path.join(HERE, "biscuit-fur-sheet.webp"))
    noodles_url = fal_client.upload_file(os.path.join(HERE, "noodles-fur-sheet.webp"))

    clip_paths = []
    srt_blocks = []
    clock = 0.0

    for i, scene in enumerate(SCENES, start=1):
        clip = os.path.join(WORK, f"{scene['name']}.mp4")
        if os.path.exists(clip) and os.path.getsize(clip) > 10000:
            print(f"[{i}/7] {scene['name']}: already made, keeping it (no charge).")
        else:
            print(f"[{i}/7] {scene['name']}: creating the scene picture...")
            still = fal_call(IMAGE_MODEL, {
                "prompt": scene["still"],
                "image_urls": [biscuit_url, noodles_url],
                "aspect_ratio": "9:16",
            })
            still_url = still["images"][0]["url"]
            print(f"[{i}/7] {scene['name']}: animating with Kling (this takes a few minutes)...")
            result = fal_call(VIDEO_MODEL, {
                "prompt": scene["video"],
                "image_url": still_url,
                "duration": str(scene["seconds"]),
                "aspect_ratio": "9:16",
                "generate_audio": True,
            })
            download(result["video"]["url"], clip)
            print(f"[{i}/7] {scene['name']}: done.")
        clip_paths.append(clip)

        # Subtitle timing: share the scene's seconds between its lines by length.
        lines = scene["lines"]
        total_chars = sum(max(len(text), 8) for _, text in lines) or 1
        t = clock
        for speaker, text in lines:
            dur = scene["seconds"] * max(len(text), 8) / total_chars
            label = text  # subtitles show ONLY the spoken words - no character names (user rule, Dec 31)
            srt_blocks.append((t, t + dur, label))
            t += dur
        clock += scene["seconds"]
        time.sleep(2)

    # Write the subtitle file.
    srt_path = os.path.join(WORK, "ep4_subtitles.srt")
    with open(srt_path, "w", encoding="utf-8") as f:
        for n, (start, end, label) in enumerate(srt_blocks, start=1):
            f.write(f"{n}\n{srt_time(start)} --> {srt_time(end)}\n{label}\n\n")

    # Join the clips.
    list_path = os.path.join(WORK, "clips.txt")
    with open(list_path, "w") as f:
        for p in clip_paths:
            f.write(f"file '{p}'\n")
    joined = os.path.join(WORK, "joined.mp4")
    subprocess.run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", list_path,
                    "-c", "copy", joined], check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    # Burn in the subtitles and finish.
    final = os.path.join(HERE, "Ep4_Operation_Shadow.mp4")
    style = "FontSize=13,PrimaryColour=&HFFFFFF,OutlineColour=&H80000000,Outline=1.5,Alignment=2,MarginV=36"
    subprocess.run(["ffmpeg", "-y", "-i", joined,
                    "-vf", f"subtitles='{srt_path}':force_style='{style}'",
                    "-c:a", "copy", final], check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    print()
    print(f"FINISHED! Your episode is here:  {final}")
    print(f"Total length: about {int(clock)} seconds. Send this file back to Muse for checking and publishing.")


if __name__ == "__main__":
    main()
