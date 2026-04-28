import os
import subprocess
import threading
import tkinter as tk
from tkinter import filedialog
from flask import Flask, jsonify, request
from flask_cors import CORS
import webbrowser
import re

app = Flask(__name__)
CORS(app)

# FFmpeg yolunu buraya yazın
FFMPEG_EXE = r"C:\ffmpeg.exe"
render_data = {"log": "", "progress": 0, "status": "idle"}
ffmpeg_process = None

def select_dialog(mode):
    root = tk.Tk()
    root.withdraw()
    root.attributes("-topmost", True)
    types = [("Video", "*.mp4")] if mode == 'video' else [("Görsel", "*.png;*.jpg;*.webp")]
    path = filedialog.askopenfilename(filetypes=types)
    root.destroy()
    return path

def get_video_duration(file):
    cmd = [FFMPEG_EXE, '-i', file]
    result = subprocess.Popen(cmd, stderr=subprocess.PIPE, stdout=subprocess.PIPE, universal_newlines=True)
    out, err = result.communicate()
    match = re.search(r"Duration:\s+(\d+):(\d+):(\d+.\d+)", err)
    if match:
        return int(match.group(1)) * 3600 + int(match.group(2)) * 60 + float(match.group(3))
    return 1

@app.route('/get-path', methods=['POST'])
def get_path():
    mode = request.json.get('mode')
    return jsonify({"path": select_dialog(mode)})

@app.route('/render', methods=['POST'])
def start_render():
    global render_data, ffmpeg_process
    render_data = {"log": "Initializing...", "progress": 0, "status": "rendering"}
    data = request.json
    
    video = data.get('video')
    logo = data.get('logo')
    text = data.get('text', '')
    total_duration = get_video_duration(video)
    
    # FFmpeg Filtre Zinciri
    filters = []
    # Logo Katmanı (Eğer varsa)
    if logo:
        lx, ly = data['logo_pos']
        lw, lh = data['logo_size']
        filters.append(f"[1:v]scale={lw}:{lh}[l];[0:v][l]overlay={lx}:{ly}[v1]")
    else:
        filters.append("[0:v]copy[v1]")
    
    # Yazı Katmanı (Eğer varsa)
    if text:
        tx, ty = data['text_pos']
        t_color = data.get('text_color', 'white').replace('#', '0x')
        t_size = data.get('text_size', 40)
        filters.append(f"[v1]drawtext=fontfile='C\\\\:/Windows/Fonts/arialbd.ttf':text='{text}':x={tx}:y={ty}:fontsize={t_size}:fontcolor={t_color}:shadowcolor=black@0.6:shadowx=3:shadowy=3")

    output = os.path.splitext(video)[0] + "_EBS_PREMIUM_OUTPUT.mp4"
    cmd = [FFMPEG_EXE, '-y', '-i', video, '-i', logo if logo else video, 
           '-filter_complex', ";".join(filters), '-c:v', 'libx264', '-preset', 'ultrafast', output]

    def run_ffmpeg():
        global ffmpeg_process
        ffmpeg_process = subprocess.Popen(cmd, stderr=subprocess.STDOUT, stdout=subprocess.PIPE, universal_newlines=True, encoding='utf-8')
        for line in ffmpeg_process.stdout:
            render_data["log"] = line
            time_match = re.search(r"time=(\d+):(\d+):(\d+.\d+)", line)
            if time_match:
                current_time = int(time_match.group(1)) * 3600 + int(time_match.group(2)) * 60 + float(time_match.group(3))
                render_data["progress"] = min(100, round((current_time / total_duration) * 100))
        render_data["status"] = "finished"

    threading.Thread(target=run_ffmpeg).start()
    return jsonify({"status": "success"})

@app.route('/status')
def status():
    return jsonify(render_data)

@app.route('/control', methods=['POST'])
def control():
    global ffmpeg_process
    if request.json.get('action') == "stop" and ffmpeg_process:
        ffmpeg_process.terminate()
        render_data["status"] = "stopped"
    return jsonify({"status": "ok"})

if __name__ == '__main__':
    webbrowser.open('file:///' + os.path.realpath('index.html'))
    app.run(port=5000)