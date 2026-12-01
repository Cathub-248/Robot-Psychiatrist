# Making Sound with the SunFounder Fusion HAT+

The Fusion HAT+ is the board that sits on top of the Raspberry Pi.
It has a tiny speaker on it. This guide shows you how to make it play sounds and music!

## Step 0: What you need

- A Raspberry Pi 5 with the Fusion HAT+ pushed on top
- The battery charged (or the Pi plugged in)
- A terminal window open (the black box where you type commands)

Good news: the Fusion HAT+ software is **already installed** on this Pi.
You can skip straight to Step 1.

## Step 1: Check that the Pi can see the board

Type this and press **Enter**:

```bash
fusion_hat info
```

You should see a box with the words `Name: Fusion Hat` in it.
If you do, the Pi can see the board. 🎉

Look for the line that says `Speaker State`.
If it says `Disabled`, the speaker is switched **off**. That is normal.
We'll turn it on in the next step.

## Step 2: Turn the speaker on

The speaker starts out switched off every time the Pi turns on.
Type this to switch it on:

```bash
fusion_hat speaker enable
```

## Step 3: Make a sound!

Type this:

```bash
aplay /usr/share/sounds/alsa/Front_Center.wav
```

You should hear a voice say **"Front Center"**. 🔊

Want a beep instead? Try this. It beeps for a few seconds:

```bash
speaker-test -t sine -f 440 -l 1
```

Want a quick all-in-one test? This command turns the speaker on, plays a sound,
then turns the speaker off again:

```bash
fusion_hat speaker test
```

## Step 4: Play a tune with Python

There is a little program called `melody.py` in this folder. It plays a
gentle tune that sounds like little bells. 🔔 Run it like this:

```bash
cd ~/src/Robot-Psychiatrist
python3 melody.py
```

### Make your own tune

Open `melody.py` in a text editor. Near the top you'll find this:

```python
TUNE = [
    ("E5", 1), ("G5", 1), ("C6", 2),
    ("B5", 1), ("G5", 1), ("A5", 2),
    ("F5", 1), ("A5", 1), ("G5", 1), ("E5", 1),
    ("D5", 1), ("E5", 1), ("C5", 4),
]
BEATS_PER_MINUTE = 90
```

Each `("E5", 1)` is one note:

- **The letter** (`A` to `G`) is which note to play.
  Add a `#` for the black piano keys, like `F#5`.
- **The number after the letter** is how high it is: `C6` is higher than `C5`.
- **The second number** is how long it lasts: `2` is twice as long as `1`.

Change `BEATS_PER_MINUTE` to make the whole tune faster (bigger number)
or slower (smaller number). Save the file, then run `python3 melody.py`
again to hear your new tune!

> Notes between `C4` and `C7` sound best on the little speaker.

## Step 5: Record your voice with the microphone 🎤

The Fusion HAT+ has a tiny microphone too. Let's record you and play it back!

First, get ready to talk. Then type this, press **Enter**, and say something
(like "Hello robot!"). It records for **5 seconds**, then stops by itself:

```bash
arecord -f S16_LE -r 16000 -c 1 -d 5 hello.wav
```

Now play it back:

```bash
aplay hello.wav
```

You should hear your own voice! 🗣️

- Want to record for longer? Change the `5` to more seconds.
- Sounds too quiet? Get closer to the board and talk a bit louder.
- Want a different name? Change `hello.wav` to something else, like `robot.wav`.

## Step 6: Make the robot talk 🗣️

Your robot can read words out loud! This is called **text to speech**.

Make a new file called `talk.py` and put this in it:

```python
from fusion_hat.tts import Piper

robot = Piper()
robot.set_model("en_US-amy-low")
robot.say("Hello! I am your robot. Nice to meet you!")
```

Run it:

```bash
python3 talk.py
```

Change the words inside the quotes to make it say anything you like!

> The very first time, it downloads the voice. That takes a few seconds.
> After that it's quick.

### Try other voices

Change `"en_US-amy-low"` to another voice, like `"en_US-ryan-low"` (a boy's
voice) or `"en_US-lessac-medium"`. To see all the English voices, run this:

```python
from fusion_hat.tts import Piper
print(Piper().available_models("en_US"))
```

Want a funny old-school robot voice? Use **Espeak** instead:

```python
from fusion_hat.tts import Espeak

robot = Espeak()
robot.set_pitch(80)    # 0 = deep voice, 99 = squeaky voice
robot.set_speed(150)   # 80 = slooow, 260 = super fast
robot.say("Beep boop. I am a robot.")
```

## Step 7: Make the robot listen 👂

Your robot can also hear what you say and turn it into words.
This is called **speech to text**.

Make a file called `listen.py`:

```python
from fusion_hat.stt import Vosk

ears = Vosk(language="en-us")

print("Say something!")
words = ears.listen()
print("I heard:", words)
```

Run it with `python3 listen.py`, wait for **Say something!**, then talk.
When you stop talking, it prints what it heard.

> Talk clearly and stay close to the board. The robot won't always get every
> word right. That's normal!

## Step 8: Put them together, a copycat robot 🦜

This robot listens to you, then says the same thing back. Make `copycat.py`:

```python
from fusion_hat.stt import Vosk
from fusion_hat.tts import Piper

ears = Vosk(language="en-us")
mouth = Piper()
mouth.set_model("en_US-amy-low")

mouth.say("Say something and I will copy you!")

while True:
    words = ears.listen()
    if words:
        print("You said:", words)
        mouth.say(words)
```

Run it with `python3 copycat.py`. Press **Ctrl + C** to stop it.

**Ideas to try:**

- Make it answer questions:
  ```python
  if "your name" in words:
      mouth.say("My name is Robot!")
  ```
- Make it play `melody.py`'s tune when you say "music".
- Give it a **wake word**, so it only listens after you say "hey robot":
  ```python
  ears.set_wake_words(["hey robot"])
  ears.wait_until_heard()
  mouth.say("Yes? I'm listening!")
  ```

## Step 9: Turn the speaker off (optional)

```bash
fusion_hat speaker disable
```

## Help! I can't hear anything

Try these one at a time:

1. **Are you close enough?** The speaker is small and quiet.
   Stand right next to the Pi while you test it.
2. **Is the speaker switched on?** Run `fusion_hat speaker enable` again.
   (It switches itself off every time the Pi restarts.)
3. **Is the speaker plugged in?** Push the speaker's wire firmly into the
   speaker plug on the board.
4. **Is the volume turned down?** Run `alsamixer`. Use the **up arrow** key
   to turn it up, then press **Esc** to leave.
5. **Ask the board doctor.** Run `fusion_hat doctor`. It checks everything
   and shows a ✓ for good things and a ✗ for problems.
   - If you see `I2C MCU (0x17) ✗`, you can ignore it as long as
     `fusion_hat info` still shows a `Firmware Version`.
6. **Fix the sound settings.** Run `fusion_hat speaker setup`.
   It will ask for the Pi's password. After it's done, restart the Pi
   with `sudo reboot`.

---

## For grown-ups: how this Pi is set up

| Thing | Value |
|---|---|
| Computer | Raspberry Pi 5 Model B |
| Board | SunFounder Fusion HAT+ (firmware 1.0.2, driver 1.1.0) |
| Python library | `fusion_hat` 1.14.0 (source in `~/fusion-hat`) |
| Boot setting | `dtoverlay=sunfounder-fusionhat` in `/boot/firmware/config.txt` |
| Sound card | ALSA card `sndrpigooglevoi` ("Google voiceHAT SoundCard"). The HAT's I2S audio (speaker **and** mic) uses this driver |
| Microphone | Same card, device 0. Default capture goes through softvol "Fusion Hat Capture Volume" (+25 dB max). Tested: 16 kHz mono records real audio |
| Text to speech | `fusion_hat.tts`: `Piper` (neural, best quality; voices cached in `~/.piper_models`), `Espeak`, `Pico2Wave`, `OpenAI_TTS`. Creating any of them also turns the speaker on |
| Speech to text | `fusion_hat.stt.Vosk` (offline; wraps `sunfounder_voice_assistant`). Model `vosk-model-small-en-us-0.15` auto-downloads to `~/.vosk_models`. `listen()` returns the final text (or `""` for silence); `listen(stream=True)` yields partial results; `set_wake_words()` + `wait_until_heard()` for a wake word |
| More examples | `~/fusion-hat/examples/` (`tts_*.py`, `stt_vosk_*.py`, `voice_assistant.py`, `local_voice_chatbot.py`) |
| Sound settings | `/etc/asound.conf` makes the HAT the default ALSA device, with a softvol control called "Fusion Hat Playback Volume" |
| Speaker switch | `/sys/class/fusion_hat/fusion_hat/speaker` (`1` = on, `0` = off). It controls the amplifier and resets to `0` on boot |
| Control chip | I2C bus 1, address `0x17` (claimed by the kernel driver, so `i2cdetect` shows `UU`) |

To install everything on a fresh Pi:

```bash
curl -sSL https://raw.githubusercontent.com/sunfounder/fusion-hat/v1/install.sh | sudo bash
sudo reboot
fusion_hat speaker setup
```

To turn the speaker on in your own Python code without playing music:

```python
from fusion_hat.device import enable_speaker
enable_speaker()
```
