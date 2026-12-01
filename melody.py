"""Play a gentle, bell-like tune on the Fusion HAT+ speaker."""
import array
import math
import subprocess
import tempfile
import wave

from fusion_hat.device import enable_speaker

# ---- The tune: change these to make your own! ----
# Each line is (note, how many beats it lasts).
TUNE = [
    ("E5", 1), ("G5", 1), ("C6", 2),
    ("B5", 1), ("G5", 1), ("A5", 2),
    ("F5", 1), ("A5", 1), ("G5", 1), ("E5", 1),
    ("D5", 1), ("E5", 1), ("C5", 4),
]
BEATS_PER_MINUTE = 90
# ---------------------------------------------------

RATE = 44100
NAMES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]


def frequency(note):
    """Turn a note name like 'A4' into how fast it wiggles (Hz)."""
    name, octave = note[:-1], int(note[-1])
    steps_from_a4 = NAMES.index(name) - 9 + (octave - 4) * 12
    return 440 * 2 ** (steps_from_a4 / 12)


def make_tune():
    beat = 60 / BEATS_PER_MINUTE
    total = sum(beats for _, beats in TUNE) * beat + 3  # extra time to ring out
    sound = [0.0] * int(total * RATE)

    start = 0.0
    for note, beats in TUNE:
        f = frequency(note)
        ring = 2.5  # every note rings like a bell, even after the next one starts
        for i in range(int(ring * RATE)):
            t = i / RATE
            fade_in = min(1.0, t / 0.01)          # soft start, no click
            fade_out = math.exp(-3 * t)          # slowly dies away
            tone = (math.sin(2 * math.pi * f * t)
                    + 0.3 * math.sin(2 * math.pi * 2 * f * t) * math.exp(-4 * t)
                    + 0.1 * math.sin(2 * math.pi * 3 * f * t) * math.exp(-6 * t))
            j = int(start * RATE) + i
            if j < len(sound):
                sound[j] += 0.25 * fade_in * fade_out * tone
        start += beats * beat

    # A little echo, like singing in a big hall.
    delay = int(0.3 * RATE)
    for j in range(delay, len(sound)):
        sound[j] += 0.3 * sound[j - delay]

    loudest = max(abs(s) for s in sound)
    return array.array("h", (int(s / loudest * 0.8 * 32767) for s in sound))


def main():
    enable_speaker()
    with tempfile.NamedTemporaryFile(suffix=".wav") as f:
        with wave.open(f.name, "wb") as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(RATE)
            w.writeframes(make_tune().tobytes())
        subprocess.run(["aplay", "-q", f.name])


if __name__ == "__main__":
    main()
