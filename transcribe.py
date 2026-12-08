
import whisper
import sounddevice as sd
from scipy.io.wavfile import write

print("Loading Whisper model...")
model = whisper.load_model("base")
print("Model loaded successfully!")

print("\n1. Transcribe an existing audio file")
print("2. Record your voice using microphone")

choice = input("\nEnter your choice (1 or 2): ")

if choice == "1":
    audio_file = input("Enter audio file path: ")

elif choice == "2":
    duration = 10
    sample_rate = 16000

    print("\nRecording will start in 3 seconds...")
    import time
    time.sleep(3)

    print("Recording... Speak now!")
    recording = sd.rec(
        int(duration * sample_rate),
        samplerate=sample_rate,
        channels=1
    )
    sd.wait()

    write("recorded_audio.wav", sample_rate, recording)
    audio_file = "recorded_audio.wav"

    print("Recording completed!")

else:
    print("Invalid choice!")
    exit()

result = model.transcribe(audio_file)

transcribed_text = result["text"]

print("\nTRANSCRIPTION:")
print(transcribed_text)

with open("transcription.txt", "w", encoding="utf-8") as file:
    file.write(transcribed_text)

print("\nTranscription saved successfully!")

