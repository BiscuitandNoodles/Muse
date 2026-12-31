# Biscuit & Noodles — Episode 4 "Operation Shadow!" (auto-maker)

This repository builds the full Episode 4 cartoon by itself on GitHub's
servers. No laptop work, no editing: one button runs everything — scene
pictures from the character sheets, Kling AI animation with voices,
subtitles, stitching — and the finished MP4 comes back as a download.

## One-time setup (2 minutes)

1. Create a free account at [fal.ai](https://fal.ai), add a few dollars of
   credit (pay-as-you-go), and create an API key
   (Dashboard → API Keys).
2. In this GitHub repo: **Settings → Secrets and variables → Actions →
   New repository secret**
   - Name: `FAL_KEY`
   - Value: your fal.ai API key
3. That's it. The key stays hidden inside GitHub; it is never in the code.

## Make the episode

1. Go to the **Actions** tab → **Make Episode 4** → **Run workflow**.
2. Wait for the run to finish (roughly 30–60 minutes — 7 scenes).
3. Open the finished run and download the **Ep4_Operation_Shadow** artifact.
4. Send the MP4 to Muse for checking and publishing.

Cost: about $9–12 per run at fal.ai prices (Dec 2026). Re-running is safe:
finished scenes are kept, so a second run only pays for what's missing.

## Files

- `make_episode4.py` — the whole pipeline, with the locked Episode 4 script
  (exact dialogue lines) inside.
- `biscuit-fur-sheet.webp.b64.part1..4`, `noodles-fur-sheet.webp.b64.part1..4`
  — the canonical character reference sheets, stored as text (base64, split
  into parts) so they travel with the code; the script joins and decodes them
  back into the real images automatically when it runs. Never replace these;
  they keep Biscuit and Noodles identical in every scene and every episode.
- `.github/workflows/make-episode4.yml` — the one-button runner.
