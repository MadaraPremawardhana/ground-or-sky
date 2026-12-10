"""Render a clip from a list of sentences: each sentence is synthesised on its own (keeps its
own ! / ? intonation), then joined with natural pauses and loudness-normalised."""
import numpy as np, soundfile as sf, subprocess, re, os
from kokoro_onnx import Kokoro
K = None
def kokoro():
    global K
    if K is None: K = Kokoro("/home/claude/models/kokoro-v1.0.onnx", "/home/claude/models/voices-v1.0.bin")
    return K
VOICE = "bm_fable"
def pause_after(t):
    t = t.rstrip()
    if t.endswith("..."): return .42
    if t.endswith("!"): return .30
    if t.endswith("?"): return .38
    return .28
def render(segments, out_mp3, voice=VOICE):
    k = kokoro(); parts = []; sr = 24000
    for seg in segments:
        speed = 1.08 if seg.rstrip().endswith("!") and len(seg) < 40 else 1.0
        a, sr = k.create(seg, voice=voice, speed=speed, lang="en-gb")
        a = np.trim_zeros(a, "fb") if a.size else a
        parts.append(a); parts.append(np.zeros(int(sr * pause_after(seg)), dtype=np.float32))
    audio = np.concatenate(parts[:-1] + [np.zeros(int(sr*.12), dtype=np.float32)])
    tmp = out_mp3 + ".wav"; sf.write(tmp, audio, sr)
    subprocess.run(["ffmpeg","-loglevel","error","-y","-i",tmp,"-af","loudnorm=I=-16:TP=-1.5:LRA=11","-ac","1","-ar","24000","-b:a","64k",out_mp3], check=True)
    os.remove(tmp)
    return len(audio)/sr
