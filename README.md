# Terminal Beats 🎵

Plays a song and types its lyrics live in your terminal, line by line. A small Python CLI project.

## Terminal preview

![Terminal Beats displaying coloured text output during its demo](docs/images/project-preview.jpg)

## Features

-  Typewriter effect, with its own typing speed and pause for each line
-  Coloured, indented lyrics with emoji decorations
-  Music plays in the background through `mpv` while the lyrics type
-  Still shows the lyrics if the audio file or `mpv` is missing

## Requirements

- Python 3.6+
- [mpv](https://mpv.io/) for audio
- A terminal with ANSI colour and emoji support

No Python packages are needed to run the script; it uses only the standard library.

Install `mpv`:

```bash
sudo pacman -S mpv      # Arch
sudo apt install mpv    # Debian / Ubuntu
brew install mpv        # macOS
```

## Usage

```bash
git clone https://github.com/Ayesha-Ramzan/Terminal_Beats.git
cd Terminal_Beats
python3 song.py
```

Run it from inside the project folder, because the audio file is looked up in the current directory.

The music stops when the last lyric has been typed. Press `Ctrl+C` to stop earlier.

## Customising

To use your own track, replace `background-music.mp3` or change `AUDIO_FILE` in `song.py`.

Lyrics are in the `song_lyrics` list at the bottom of `song.py`:

```python
{"text": "Your lyric here", "char_speed": 0.08, "line_pause": 2.0, "color": PINK, "indent": 3}
```

| Key | Meaning |
|---|---|
| `text` | The line to type |
| `char_speed` | Seconds between characters |
| `line_pause` | Seconds to wait after the line |
| `color` | `PINK`, `YELLOW` or `PURPLE` |
| `indent` | Number of leading spaces |

Timing is set by hand, so adjust `char_speed` and `line_pause` to match your track.

## Project structure

```
Terminal_Beats/
├── song.py                # Playback and lyrics
├── background-music.mp3   # Audio track
└── requirements.txt
```
