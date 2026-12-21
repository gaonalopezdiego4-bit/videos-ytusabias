"""Genera pistas de suspenso originales (sin muestras ajenas) para los videos de terror.
Uso: python3 musica/generar_musica_terror.py   -> musica/terror-02..04.mp3
Requiere numpy y ffmpeg."""
import os, subprocess, tempfile, wave
import numpy as np

SR = 44100
DUR = 110.0
OUT = os.path.dirname(os.path.abspath(__file__))
rng = np.random.default_rng(7)
N = int(SR * DUR)
T = np.arange(N) / SR

def midi(n): return 440.0 * 2 ** ((n - 69) / 12)

def lowpass(x, fc):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    X *= 1 / np.sqrt(1 + (f / fc) ** 4); return np.fft.irfft(X, len(x))

def bandpass(x, lo, hi):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    X *= np.exp(-((np.log2(np.maximum(f, 1)) - np.log2(np.sqrt(lo * hi))) / (np.log2(hi / lo) / 2)) ** 2)
    return np.fft.irfft(X, len(x))

def env_fade(x, a=6, b=8):
    e = np.ones(len(x)); ia, ib = int(a * SR), int(b * SR)
    e[:ia] = np.linspace(0, 1, ia) ** 2; e[-ib:] = np.linspace(1, 0, ib) ** 2; return x * e

def drone(freqs, amp=1.0, lfo=0.05, bright=600):
    out = np.zeros(N)
    for i, f in enumerate(freqs):
        for det in (-0.6, 0.0, 0.7):
            ph = rng.uniform(0, 2 * np.pi)
            saw = 2 * ((T * (f + det) + ph / (2 * np.pi)) % 1) - 1
            out += saw * (0.6 + 0.4 * np.sin(2 * np.pi * lfo * (i + 1) * T + ph))
    return lowpass(out, bright) * amp / len(freqs)

def place(buf, sig, t, gain=1.0):
    i = int(t * SR); j = min(len(buf), i + len(sig))
    if i < len(buf): buf[i:j] += sig[: j - i] * gain

def bell(f, dur=3.5, partials=((1, 1), (2.76, 0.45), (5.4, 0.25), (8.9, 0.1))):
    t = np.arange(int(dur * SR)) / SR; s = np.zeros(len(t))
    for r, a in partials: s += a * np.sin(2 * np.pi * f * r * t) * np.exp(-t * (1.8 + r * 0.9))
    s[: 40] *= np.linspace(0, 1, 40); return s

def boom(dur=2.5, f0=70):
    t = np.arange(int(dur * SR)) / SR
    s = np.sin(2 * np.pi * (f0 * t - 18 * t ** 2)) * np.exp(-t * 2.2)
    s += 0.3 * lowpass(rng.standard_normal(len(t)), 300) * np.exp(-t * 6); return s

def riser(dur=4.0):
    t = np.arange(int(dur * SR)) / SR; n = rng.standard_normal(len(t))
    s = np.zeros(len(t)); seg = int(0.25 * SR)
    for k in range(0, len(t), seg):  # barrido de ruido que sube
        fc = 300 + 5000 * (k / len(t)) ** 2
        s[k:k + seg] = lowpass(n[k:k + seg], fc)
    return s * (t / dur) ** 2.5

def thump(f=50, dur=0.35):
    t = np.arange(int(dur * SR)) / SR
    return np.sin(2 * np.pi * f * t * (1 - 0.3 * t)) * np.exp(-t * 14)

def tick():
    t = np.arange(int(0.03 * SR)) / SR
    return np.sin(2 * np.pi * 2400 * t) * np.exp(-t * 300) + 0.3 * rng.standard_normal(len(t)) * np.exp(-t * 500)

def bowed(f, dur, vib=5.0):
    t = np.arange(int(dur * SR)) / SR
    ph = 2 * np.pi * np.cumsum(f * (1 + 0.004 * np.sin(2 * np.pi * vib * t))) / SR
    s = np.sin(ph) + 0.35 * np.sin(2 * ph) + 0.15 * np.sin(3 * ph)
    a = np.minimum(1, t / (dur * 0.4)) * np.minimum(1, (dur - t) / (dur * 0.4)); return s * a

def to_stereo(m, width_ms=11):
    d = int(width_ms / 1000 * SR)
    l = m; r = np.concatenate([np.zeros(d), m[:-d]]); return np.stack([l, r], 1)

def write_mp3(name, x):
    x = x / (np.abs(x).max() + 1e-9) * 0.9
    tmp = tempfile.mkdtemp()
    raw = os.path.join(tmp, "raw.wav"); ir = os.path.join(tmp, "ir.wav")
    with wave.open(raw, "w") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype(np.int16).tobytes())
    t = np.arange(int(2.8 * SR)) / SR  # respuesta de sala: ruido que decae
    irs = np.stack([rng.standard_normal(len(t)), rng.standard_normal(len(t))], 1) * np.exp(-t * 2.4)[:, None]
    irs[0] = 0; irs = lowpass(irs[:, 0], 5000)[:, None] * [1, 0.97]
    irs /= np.abs(irs).max()
    with wave.open(ir, "w") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((irs * 32767 * 0.5).astype(np.int16).tobytes())
    out = os.path.join(OUT, name)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-i", ir, "-filter_complex",
                    "[0][1]afir=dry=8:wet=4[r];[r]loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", str(SR),
                    "-c:a", "libmp3lame", "-b:a", "192k", out], check=True)
    print("ok", out)

# ---------------- 02: cajita de música (La menor) ----------------
def pista_cajita():
    m = drone([midi(33), midi(40), midi(45)], 0.5, 0.03, 400)
    motivo = [81, 84, 76, None, 83, 81, 80, 76, None, 77, 76, 72, 71, None, None, None]
    beat = 60 / 66
    t = 4.0; k = 0; mb = np.zeros(N)
    while t < DUR - 6:
        n = motivo[k % len(motivo)]
        if n is not None:
            var = 12 if (k // len(motivo)) % 3 == 2 and n < 80 else 0  # cambia de octava en algunas vueltas
            place(mb, bell(midi(n + var)), t, 0.35 if t < 40 else 0.45)
        k += 1; t += beat
    tension = np.zeros(N)  # cuerda disonante (Si bemol contra La) desde el segundo 45
    for s0 in (45, 70, 92):
        place(tension, bowed(midi(58), 14) + 0.8 * bowed(midi(57), 14, 4.3), s0, 0.18)
    hits = np.zeros(N)
    for s0 in (24, 48, 72, 96):
        place(hits, riser(3.5), s0 - 3.5, 0.12); place(hits, boom(), s0, 0.9)
    return env_fade(m + mb + tension + hits)

# ---------------- 03: pulso (latidos + reloj) ----------------
def pista_pulso():
    m = drone([midi(38), midi(39)], 0.55, 0.04, 300)  # Re y Mi bemol: choque grave
    lat = np.zeros(N); t = 2.0
    while t < DUR - 4:
        bpm = 58 + 26 * (t / DUR) ** 1.5
        place(lat, thump(52), t, 0.9); place(lat, thump(46), t + 0.22, 0.6); t += 60 / bpm
    tk = np.zeros(N); t = 0.5
    while t < DUR - 4:
        place(tk, tick(), t, 0.08 if int(t * 2) % 2 == 0 else 0.05); t += 0.5
    alto = np.zeros(N)
    for s0 in (30, 60, 85):
        place(alto, bowed(midi(76), 12, 6) + bowed(midi(77), 12, 5.2), s0, 0.12)
    hits = np.zeros(N)
    for s0 in (28, 58, 83, 104):
        place(hits, riser(5), s0 - 5, 0.15); place(hits, boom(2.8, 60), s0, 1.0)
    return env_fade(m + lat * 0.8 + tk + alto + hits)

# ---------------- 04: viento y campana lejana ----------------
def pista_viento():
    n = rng.standard_normal(N)
    w = bandpass(n, 250, 1400) * (0.55 + 0.45 * np.sin(2 * np.pi * 0.07 * T) * np.sin(2 * np.pi * 0.031 * T + 1))
    m = drone([midi(33), midi(36)], 0.4, 0.02, 250)  # La y Do graves
    met = np.zeros(N)
    for s0, f in ((8, 311.1), (26, 329.6), (47, 311.1), (66, 293.7), (88, 311.1)):
        place(met, bowed(f, 10, 3.0) + 0.7 * bowed(f * 1.06, 10, 2.4), s0, 0.12)
    camp = np.zeros(N)
    for s0 in np.arange(5, DUR - 8, 11.5):
        place(camp, bell(110, 6.0, ((1, 1), (2.0, 0.5), (2.92, 0.35), (4.1, 0.2))), s0, 0.5)
    hits = np.zeros(N)
    for s0 in (36, 72, 100):
        place(hits, boom(3.0, 55), s0, 0.7)
    return env_fade(w * 0.35 + m + met + camp + hits)

if __name__ == "__main__":
    for nombre, f in (("terror-02-cajita.mp3", pista_cajita), ("terror-03-pulso.mp3", pista_pulso),
                      ("terror-04-viento.mp3", pista_viento)):
        write_mp3(nombre, to_stereo(f()))
