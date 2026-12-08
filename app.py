
import tkinter as tk
from tkinter import filedialog
import whisper

model = whisper.load_model("base")

def upload_audio():
    file_path = filedialog.askopenfilename(
        filetypes=[("Audio Files", "*.wav *.mp3 *.m4a")]
    )
    if file_path:
        result = model.transcribe(file_path)
        output.delete("1.0", tk.END)
        output.insert(tk.END, result["text"])

def save_text():
    with open("transcription.txt", "w", encoding="utf-8") as file:
        file.write(output.get("1.0", tk.END))

window = tk.Tk()
window.title("Speech to Text Application")
window.geometry("500x400")

heading = tk.Label(
    window, text="Speech to Text Converter",
    font=("Arial", 18, "bold")
)
heading.pack(pady=15)

upload_button = tk.Button(
    window, text="Upload Audio",
    command=upload_audio
)
upload_button.pack(pady=10)

output = tk.Text(window, height=12, width=55)
output.pack(pady=10)

save_button = tk.Button(
    window, text="Save Transcription",
    command=save_text
)
save_button.pack(pady=10)

window.mainloop()
