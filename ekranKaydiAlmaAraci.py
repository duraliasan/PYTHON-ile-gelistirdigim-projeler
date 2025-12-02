import tkinter as tk
from tkinter import messagebox
import pyautogui
import numpy as np
import cv2
import sounddevice as sd
import soundfile as sf
import threading
import datetime
import os
from ffmpeg import input as ffmpeg_input, output as ffmpeg_output
import shutil

# --- Genel Ayarlar ---
screen_size = pyautogui.size()
fourcc = cv2.VideoWriter_fourcc(*"mp4v")
download_path = "C:/Users/dural/Downloads"

recording = False
video_writer = None
audio_data = []
mic_stream = None
pc_stream = None

# --- Ses Kaydı ---
def audio_record_thread(mic_enabled, pc_enabled):
    global audio_data

    samplerate = 44100
    channels = 2
    audio_data = []

    def callback(indata, frames, time, status):
        audio_data.append(indata.copy())

    # Mik veya PC sesi aygıtını seç
    if mic_enabled:
        device = None  # varsayılan mikrofon
    elif pc_enabled:
        device = "CABLE Output (VB-Audio Virtual Cable)"
    else:
        return

    with sd.InputStream(samplerate=samplerate, channels=channels, device=device, callback=callback):
        while recording:
            sd.sleep(100)

    sf.write("temp_audio.wav", np.concatenate(audio_data), samplerate)

# --- Ekran Kaydı ---
def screen_record_thread():
    global video_writer, recording

    timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    output_path = os.path.join(download_path, f"screen_record_{timestamp}.mp4")

    video_writer = cv2.VideoWriter("temp_video.mp4", fourcc, 30.0, screen_size)

    while recording:
        img = pyautogui.screenshot()
        frame = cv2.cvtColor(np.array(img), cv2.COLOR_BGR2RGB)
        video_writer.write(frame)

    video_writer.release()

    if mic_var.get() or pc_var.get():
        merge_audio_video(output_path)
    else:
        shutil.move("temp_video.mp4", output_path)

    status_label.config(text="Kayıt tamamlandı.")
    messagebox.showinfo("Kayıt", f"Kayıt tamamlandı:\n{output_path}")

# --- Ses ve Video Birleştirme ---
def merge_audio_video(output_path):
    try:
        (
            ffmpeg_input("temp_video.mp4")
            .output("temp_final.mp4", **{"c:v": "copy", "c:a": "aac"}, audio="temp_audio.wav")
            .run(overwrite_output=True, quiet=True)
        )

        os.rename("temp_final.mp4", output_path)
        os.remove("temp_video.mp4")
        os.remove("temp_audio.wav")
    except Exception as e:
        messagebox.showerror("Hata", f"Birleştirme hatası: {e}")

# --- Başlat / Durdur ---
def start_recording():
    global recording

    if recording:
        return

    recording = True
    status_label.config(text="Kayıt alınıyor...")

    threading.Thread(target=screen_record_thread, daemon=True).start()
    if mic_var.get() or pc_var.get():
        threading.Thread(target=audio_record_thread, args=(mic_var.get(), pc_var.get()), daemon=True).start()

def stop_recording():
    global recording
    recording = False
    status_label.config(text="Kayıt durduruldu...")

# --- GUI ---
root = tk.Tk()
root.title("Ekran Kaydedici")
root.geometry("300x250")

mic_var = tk.BooleanVar()
pc_var = tk.BooleanVar()

tk.Checkbutton(root, text="Mikrofon Sesi", variable=mic_var).pack(pady=5)
tk.Checkbutton(root, text="Bilgisayar Sesi", variable=pc_var).pack(pady=5)

tk.Button(root, text="Kaydı Başlat", command=start_recording, bg="green", fg="white", width=20).pack(pady=10)
tk.Button(root, text="Kaydı Durdur", command=stop_recording, bg="red", fg="white", width=20).pack(pady=5)

status_label = tk.Label(root, text="Hazır", fg="blue")
status_label.pack(pady=10)

root.mainloop()
