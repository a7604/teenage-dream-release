# Release page: Teenage Dream

A one-page release site for a single, built as a reusable template for a studio's releases.

It has the cover, a player, the lyric video, credits and streaming links. The visuals react to the music: a ring of bars around the cover, a spinning vinyl, and a waveform you can click to seek. The song is analysed ahead of time, so this works even when the page is opened straight from disk.

**Live:** https://a7604.github.io/teenage-dream-release/

> Concept page for a portfolio task. Not affiliated with the artist or their label.

## Run it

It's one HTML file with no build step and no dependencies.

```bash
python3 -m http.server 8123
```

Open http://localhost:8123. Opening `index.html` directly also works; the video then opens on YouTube, because embeds need a real origin.

## Use it for another release

1. Put the track and cover next to `index.html`, then update the `<audio src>`, the `<img>` paths, the title, credits and links.
2. Generate the visual data from the track. This needs `ffmpeg` and `numpy`:

   ```bash
   python3 tools/analyze.py your-track.m4a
   ```

3. Paste the output into the `<script id="audio-data">` block in `index.html`.

## What's in it

- **Welcome screen.** Clicking it counts as the user's go-ahead, so the song can start with sound.
- **Music-reactive visuals.** They use a 140-bar waveform plus a 16-band spectrum at 15 fps, stored inline as one character per value.
- **Player.**
  - Play/pause, a waveform seek bar (a real range input, so it works with a keyboard and screen readers), and a mini player that appears once you scroll past the hero.
  - Lock-screen controls through the Media Session API.
- **Lyric video.** It loads as a thumbnail first; the YouTube player only loads when you click it.
- **Accessibility and responsiveness.**
  - Aims for WCAG AA: a skip link, the page behind the welcome screen can't take focus until you enter, visible focus, 44px tap targets, and reduced-motion support.
  - Responsive on phones (portrait and landscape), tablets and desktop. Nothing animates while the song is paused.
