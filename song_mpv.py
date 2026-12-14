import time
import sys
import os
import shutil
import subprocess

# ==========================================
# CONFIGURATION & CONSTANTS
# ==========================================

RESET = '\033[0m'
PINK   = '\033[95m'
YELLOW = '\033[93m'
PURPLE = '\033[35m'

DECORATIONS = ["📖", "💻", "🖥️", "⌨️", "🧠", "🔢"]

AUDIO_FILE = "background-music.mp3"


# ==========================================
# AUDIO (MPV)
# ==========================================

def start_music(file_path):
    """
    Starts playing the mp3 in a separate mpv process (non-blocking).
    Returns the process handle so we can stop it later, or None.
    """
    if not os.path.exists(file_path):
        print(f"[!] Audio file not found: {file_path} — playing lyrics without sound.")
        return None

    if shutil.which("mpv") is None:
        print("[!] 'mpv' not found. Install it with your package manager (Arch: sudo pacman -S mpv)")
        return None

    return subprocess.Popen(
        ["mpv", "--no-video", "--really-quiet", "--no-input-terminal", file_path],
        stdin=subprocess.DEVNULL,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )


# ==========================================
# LYRICS PLAYBACK
# ==========================================

def play_song(lyrics_data):
    """
    Plays the song line by line with typewriter effect, custom speeds,
    per-line color, per-line indent, and spacing so each line lands
    like a separate step.
    """
    print()

    for i, line_info in enumerate(lyrics_data):
        text = line_info["text"]
        char_speed = line_info["char_speed"]
        line_pause = line_info["line_pause"]
        color = line_info["color"]
        indent = line_info["indent"]

        icon = DECORATIONS[i % len(DECORATIONS)]

        sys.stdout.write(" " * indent)
        sys.stdout.write(f"{color}{icon}  ")
        sys.stdout.flush()

        for char in text:
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(char_speed)

        sys.stdout.write(RESET)
        print()          # end current line
        print()          # blank line = visible gap before next lyric
        time.sleep(line_pause)

    print(f"{PINK} #Ash-ch{RESET}\n")


# ==========================================
# EXECUTION
# ==========================================

if __name__ == "__main__":

    song_lyrics = [
        {"text": "Jaagi jaagi soyi na main saari raat, tere liye  >>📖✨", "char_speed": 0.09, "line_pause": 3.5, "color": PINK, "indent": 0},
        {"text": "Bheegi bheegi palkein meri udaas, tere liye >>💻🥺", "char_speed": 0.08, "line_pause": 3.5, "color": YELLOW, "indent": 6},
        {"text": "Haan jaagi jaagi soyi na main saari raat, tere liye ⌨️💔", "char_speed": 0.11, "line_pause": 1.5, "color": YELLOW, "indent": 3},
        {"text": "Bheegi bheegi palkein meri udaas, tere liye >>🖥️🥀", "char_speed": 0.08, "line_pause": 3.5, "color": PURPLE, "indent": 6},
        {"text": "Akhiyan bichayi maine, tere liye 🧠🛤️", "char_speed": 0.08, "line_pause": 1.5, "color": PURPLE, "indent": 3},
        {"text": "Duniya bhulayi maine, tere liye 🔢🚫", "char_speed": 0.08, "line_pause": 2.5, "color": PINK, "indent": 0},
    ]

    music_process = start_music(AUDIO_FILE)

    try:
        play_song(song_lyrics)
    finally:
        if music_process:
            music_process.terminate()
            music_process.wait()
