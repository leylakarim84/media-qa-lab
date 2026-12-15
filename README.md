# Media QA Lab | Leyla Karimova

[Portfolio demo](https://leylakarim84.github.io/media-qa-lab/) · [GitHub profile](https://github.com/leylakarim84)

A browser-based review desk for subtitles, video and still images. Open index.html locally or use the GitHub Pages deployment. No build step, external dependencies or uploads.

## Try a newsroom review

1. Open Subtitles. Cue 2 starts 500 ms before the previous caption ends and runs at 41 characters per second. Moving it to 00:00:04,000 would resolve the overlap but leave even less reading time. Check the audio before shortening the text or changing the next cue.
2. Choose Video and click Try sample. The embedded FFmpeg test pattern cuts to black from 1 to 2 seconds. Four of the twelve sample points fall inside that cut. Play the clip to decide whether a transition needs attention.
3. Choose Images and click Try sample. The 900 × 410 waveform graphic illustrates why a low average brightness can be appropriate for a design.

## Implementation

Plain JavaScript parses UTF-8 SRT cues and counts Unicode code points after removing markup. Video uses HTMLMediaElement seeking. Canvas samples decoded RGB values for video and image checks. Files are processed in the current tab. The video sample is a VP8 WebM generated with FFmpeg. Video support depends on browser codecs.

The thresholds are review preferences. Sampling can miss short events, and the brightness estimate is not a calibrated broadcast measurement. No audio analysis or translation scoring is performed.

## Tests

Run `node test.cjs` from this folder to check syntax, SRT parsing, reading speed and brightness thresholds. Use the three sample workflows above for browser testing.

## Background

Leyla Karimova is a multimedia journalist and editor with experience in multilingual news production and AI media evaluation. This portfolio prototype was developed with AI assistance.
