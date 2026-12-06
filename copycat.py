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
