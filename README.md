# transcript-extractor

A small, open toolkit for turning podcast and video speech into searchable,
quotable text — built by Chris Moisis (Gold Coast, Australia) for research work.

Version 0.1.0 — early release. It works; it is still being polished.

## What it does

1. **Get the words.** Podcast audio (e.g. from a Buzzsprout RSS feed) is
   transcribed locally with Whisper. YouTube videos are pulled with `yt-dlp`,
   preferring the published captions where they exist.
2. **`vtt2txt.py`** — converts YouTube `.vtt` caption files into clean
   timestamped text (`[HH:MM:SS] words…`), merging the rolling duplicate lines
   auto-captions produce.
3. **`extract.py`** — prints just the spoken text between two timestamps, so a
   passage can be checked or quoted precisely.
4. **`scan.py`** — scans transcripts for a pattern list of slurs, group labels
   and threat phrases, printing each hit with context. Built for hate-speech
   research and moderation: the list contains offensive terms because those
   are what it hunts for. A hit is a flag for a human to read in context,
   never a verdict on its own.

## Make the search your own

`scan.py` reads its search terms from **`terms.txt`** — a plain-text file,
one term or phrase per line. Open it in any text editor: add lines, delete
lines, or point the script at a completely different list
(`python3 scan.py "transcripts/*.txt" my-terms.txt`). End a term with `*`
to match any word starting with it (`deport*` finds deport, deported,
deportation). No code knowledge needed.

## You need

- Python 3
- `yt-dlp` (for YouTube audio/captions)
- A Whisper implementation (e.g. faster-whisper) for audio transcription

## Licence

MIT — see `LICENSE`. Use it for good: research, moderation, accessibility,
journalism. If it helps you hold someone to their own words, it has done its job.

Copyright Chris Moisis 2026
