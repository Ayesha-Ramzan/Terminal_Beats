# Terminal Beats 🎵

Plays a song and types its lyrics live in your terminal, line by line. A small Python CLI project.

## Demo video

https://github.com/user-attachments/assets/4376a30b-7688-450d-ba66-066bbc557965

## Features

- Typewriter effect, with its own typing speed and pause for each line
- Coloured, indented lyrics with emoji decorations
- Music plays in the background through `pygame` while the lyrics type
- Still shows the lyrics if the audio file is missing

## Requirements

- Python 3.6+
- [pygame](https://pygame.org) for audio playback
- A terminal with ANSI colour and emoji support

## Installation & Usage

1. Clone the repository and enter the project folder:

```bash
git clone https://github.com/Ayesha-Ramzan/Terminal_Beats.git
cd Terminal_Beats
```

2. Install the required dependency:

```bash
pip install -r requirements.txt
```

*(On Arch Linux, you can also install it via `sudo pacman -S python-pygame`)*

3. Run the script:

```bash
python3 song.py
```

Run it from inside the project folder, because `background-music.mp3` is looked up in the current directory.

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

```text
Terminal_Beats/
├── song.py                # Playback and lyrics
├── background-music.mp3   # Audio track
└── requirements.txt       # Python dependencies (pygame)
```
