# Media QA Lab · Leyla Karimova

[Open the portfolio](https://leylakarim84.github.io/media-qa-lab/) or open index.html in a modern browser. The web tools run locally. No server or build step is required.

## Review a short news edit

| Tool | Sample to try | Editorial decision |
| --- | --- | --- |
| Audio | Find the quiet interval at 3–4 seconds and the full-scale peaks near 6 seconds. | Listen to the original before diagnosing clipping. |
| Compare images | Compare NEWS / 07 with NEWS / 08. Drag the threshold and export the difference map. | Check that the edition number is the only intended revision. |
| Subtitles | Cue 2 overlaps by 500 ms and runs at 41 characters per second. | Try 04,000 to 05,000 with “Use the north gate.” to see both flags clear. Check wording and timing against the recording before delivery. |
| Video & frames | Four of twelve samples fall in a one-second black interval in the FFmpeg test clip. | Scrub to the cut and export a frame for review. |
| Exposure | Inspect a dark graphic with a bright lower third. | Check legibility before changing brightness. |

Each browser tool exports a text report. Technical notes under each tool explain thresholds. Use short clips in browser-supported formats. Sampling can miss short defects. Decoded audio can use much more memory than the file. Pixel comparison requires aligned images with identical dimensions.

## Python and FFmpeg

Install Python 3.9+ and FFmpeg with H.264 (libx264) and AAC encoding on PATH. In Terminal, run one command at a time with your own input filename.

```sh
python3 media.py convert clip.mov output.mp4
python3 media.py compress clip.mov compact.mp4
python3 media.py resize clip.mov preview.mp4
python3 media.py audio clip.mov track.wav
```

Conversion uses CRF 20 and compression uses CRF 28. A smaller output is not guaranteed. Resize fits inside 1280 × 720, including upscaling. Audio extracts the first audio track as 16-bit PCM. Use a new output path each time. The script is also embedded in the website for download.

## Verification

Run `node test.cjs` beside index.html for JavaScript syntax and algorithm checks covering timing, brightness, channel levels, silence and pixel differences. Use the sample workflows above for manual browser checks.

## About

Leyla Karimova is a multimedia journalist and editor with experience in multilingual news production and AI media evaluation. This portfolio was developed with AI assistance.
