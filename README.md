# Terminal Beats 🎵

Plays a song and types its lyrics live in your terminal, line by line. A small Python CLI project.

## Demo video

https://github.com/user-attachments/assets/4376a30b-7688-450d-ba66-066bbc557965

## Two versions: mpv vs pygame

The lyrics, colours and timing are identical. Only the way music is played differs.

| | `song_mpv.py` | `song_pygame.py` |
|---|---|---|
| Audio player | External `mpv` program | `pygame.mixer` library inside Python |
| How it runs | Separate process (`subprocess.Popen`) | Inside the Python process |
| Install | `mpv` from your system package manager | `pip install -r requirements.txt` |
| Python packages | Standard library only | `pygame` |
| Start | `subprocess.Popen([...])` | `pygame.mixer.music.play()` |
| Stop | `process.terminate()` | `pygame.mixer.music.stop()` |
| If the player is missing | Lyrics play without sound | Script fails at `import pygame` |

See the difference in code:

```bash
diff song_mpv.py song_pygame.py
```

## Features

- Typewriter effect, with its own typing speed and pause for each line
- Coloured, indented lyrics with emoji decorations
- Music plays in the background through `mpv` or `pygame` while the lyrics type
- Still shows the lyrics if the audio file is missing

## Requirements

- Python 3.6+
- [mpv](https://mpv.io) for `song_mpv.py`
- [pygame](https://pygame.org) for `song_pygame.py`
- A terminal with ANSI colour and emoji support

## Installation & Usage

1. Clone the repository and enter the project folder:

```bash
git clone https://github.com/Ayesha-Ramzan/Terminal_Beats.git
cd Terminal_Beats
```

2. Install the dependency for the version you want.

For `song_pygame.py`:

```bash
pip install -r requirements.txt
```

*(On Arch Linux, you can also install it via `sudo pacman -S python-pygame`)*

For `song_mpv.py`, install `mpv` (on Arch Linux: `sudo pacman -S mpv`).

3. Run either script:

```bash
python3 song_mpv.py
python3 song_pygame.py
```

Run it from inside the project folder, because `background-music.mp3` is looked up in the current directory.

The music stops when the last lyric has been typed. Press `Ctrl+C` to stop earlier.

## Customising

To use your own track, replace `background-music.mp3` or change `AUDIO_FILE` in both scripts.

Lyrics are in the `song_lyrics` list at the bottom of each script. Edit both to keep them matching:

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

```text
Terminal_Beats/
├── song_mpv.py            # mpv version
├── song_pygame.py         # pygame version
├── background-music.mp3   # Audio track
└── requirements.txt       # Python dependencies (pygame)
```
