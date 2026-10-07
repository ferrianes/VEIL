import math
import struct
import random
import wave
import os

SAMPLE_RATE = 22050

def write_wav(filename, samples):
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    with wave.open(filename, "w") as w:
        w.setnchannels(1)
        w.setsampwidth(2) # 16-bit PCM
        w.setframerate(SAMPLE_RATE)
        raw = bytearray()
        for s in samples:
            # Clamp to [-1.0, 1.0]
            s = max(-1.0, min(1.0, s))
            val = int(s * 32767.0)
            raw.extend(struct.pack("<h", val))
        w.writeframes(raw)

def gen_sfx():
    # 1. Jump: rising frequency sweep
    n = int(SAMPLE_RATE * 0.18)
    samples = []
    for i in range(n):
        t = i / SAMPLE_RATE
        env = (1.0 - i / n) ** 0.5
        freq = 180.0 + 420.0 * (i / n) ** 1.5
        s = math.sin(2 * math.pi * freq * t) * env * 0.7
        # Slight square grit
        s += (1.0 if s > 0 else -1.0) * 0.15 * env
        samples.append(s)
    write_wav("/home/ferrianes/Code/VEIL/assets/audio/sfx_jump.wav", samples)

    # 2. Land: short low thud
    n = int(SAMPLE_RATE * 0.12)
    samples = []
    for i in range(n):
        t = i / SAMPLE_RATE
        env = (1.0 - i / n) ** 2.0
        freq = max(40.0, 140.0 - 500.0 * (i / n))
        noise = (random.random() * 2 - 1) * 0.3
        s = (math.sin(2 * math.pi * freq * t) + noise) * env * 0.7
        samples.append(s)
    write_wav("/home/ferrianes/Code/VEIL/assets/audio/sfx_land.wav", samples)

    # 3. Attack: sharp sword swoosh / whoosh
    n = int(SAMPLE_RATE * 0.16)
    samples = []
    for i in range(n):
        t = i / SAMPLE_RATE
        env = math.sin(math.pi * (i / n))
        freq = 600.0 - 400.0 * (i / n)
        noise = (random.random() * 2 - 1) * 0.6
        s = (math.sin(2 * math.pi * freq * t) * 0.4 + noise * 0.6) * env * 0.75
        samples.append(s)
    write_wav("/home/ferrianes/Code/VEIL/assets/audio/sfx_attack.wav", samples)

    # 4. Enemy Hit: crisp impact crack
    n = int(SAMPLE_RATE * 0.14)
    samples = []
    for i in range(n):
        t = i / SAMPLE_RATE
        env = (1.0 - i / n) ** 3.0
        freq = 380.0 - 200.0 * (i / n)
        noise = (random.random() * 2 - 1) * 0.7
        s = (math.sin(2 * math.pi * freq * t) * 0.5 + noise * 0.5) * env * 0.85
        samples.append(s)
    write_wav("/home/ferrianes/Code/VEIL/assets/audio/sfx_hit.wav", samples)

    # 5. Enemy Death: energetic dissolving burst
    n = int(SAMPLE_RATE * 0.28)
    samples = []
    for i in range(n):
        t = i / SAMPLE_RATE
        env = (1.0 - i / n) ** 1.8
        freq = 450.0 + 300.0 * math.sin(40.0 * t) - 250.0 * (i / n)
        noise = (random.random() * 2 - 1) * 0.4
        s = (math.sin(2 * math.pi * freq * t) * 0.6 + noise) * env * 0.8
        samples.append(s)
    write_wav("/home/ferrianes/Code/VEIL/assets/audio/sfx_kill.wav", samples)

    # 6. Dimension Switch (Veil): Deep resonant astral chord surge
    n = int(SAMPLE_RATE * 0.35)
    samples = []
    for i in range(n):
        t = i / SAMPLE_RATE
        env = math.sin(math.pi * (i / n) ** 0.7)
        f1 = 220.0 + 110.0 * (i / n)
        f2 = 440.0 * 1.5
        f3 = 880.0 * 1.2
        s = (math.sin(2 * math.pi * f1 * t) * 0.5 +
             math.sin(2 * math.pi * f2 * t) * 0.3 +
             math.sin(2 * math.pi * f3 * t) * 0.2) * env * 0.8
        samples.append(s)
    write_wav("/home/ferrianes/Code/VEIL/assets/audio/sfx_switch_veil.wav", samples)

    # 7. Dimension Switch (Real): Bright resonant chiming chord
    n = int(SAMPLE_RATE * 0.32)
    samples = []
    for i in range(n):
        t = i / SAMPLE_RATE
        env = (1.0 - i / n) ** 1.2
        f1 = 523.25 # C5
        f2 = 659.25 # E5
        f3 = 783.99 # G5
        s = (math.sin(2 * math.pi * f1 * t) * 0.4 +
             math.sin(2 * math.pi * f2 * t) * 0.3 +
             math.sin(2 * math.pi * f3 * t) * 0.3) * env * 0.8
        samples.append(s)
    write_wav("/home/ferrianes/Code/VEIL/assets/audio/sfx_switch_real.wav", samples)

    # 8. Checkpoint: harmonious 2-tone chime
    n = int(SAMPLE_RATE * 0.45)
    samples = []
    for i in range(n):
        t = i / SAMPLE_RATE
        env = (1.0 - i / n) ** 1.5
        f = 587.33 if i < n / 2 else 880.0 # D5 to A5
        s = (math.sin(2 * math.pi * f * t) * 0.7 + math.sin(4 * math.pi * f * t) * 0.3) * env * 0.75
        samples.append(s)
    write_wav("/home/ferrianes/Code/VEIL/assets/audio/sfx_checkpoint.wav", samples)

    # 9. Damage / Hurt: punchy low groan / crunch
    n = int(SAMPLE_RATE * 0.22)
    samples = []
    for i in range(n):
        t = i / SAMPLE_RATE
        env = (1.0 - i / n) ** 2.0
        freq = 150.0 - 80.0 * (i / n)
        noise = (random.random() * 2 - 1) * 0.5
        s = (math.sin(2 * math.pi * freq * t) * 0.6 + noise * 0.4) * env * 0.9
        samples.append(s)
    write_wav("/home/ferrianes/Code/VEIL/assets/audio/sfx_damage.wav", samples)

    # 10. Boss Warn: ominous rising siren chord
    n = int(SAMPLE_RATE * 0.6)
    samples = []
    for i in range(n):
        t = i / SAMPLE_RATE
        env = math.sin(math.pi * (i / n))
        f = 160.0 + 80.0 * math.sin(10.0 * t)
        s = (math.sin(2 * math.pi * f * t) * 0.6 + math.sin(2 * math.pi * (f * 1.414) * t) * 0.4) * env * 0.85
        samples.append(s)
    write_wav("/home/ferrianes/Code/VEIL/assets/audio/sfx_boss_warn.wav", samples)

    # 11. Boss Slam: heavy explosion / impact
    n = int(SAMPLE_RATE * 0.5)
    samples = []
    for i in range(n):
        t = i / SAMPLE_RATE
        env = (1.0 - i / n) ** 2.5
        freq = max(30.0, 110.0 - 180.0 * (i / n))
        noise = (random.random() * 2 - 1) * 0.8
        s = (math.sin(2 * math.pi * freq * t) * 0.4 + noise * 0.6) * env * 0.95
        samples.append(s)
    write_wav("/home/ferrianes/Code/VEIL/assets/audio/sfx_boss_slam.wav", samples)

    # 12. UI Click
    n = int(SAMPLE_RATE * 0.06)
    samples = []
    for i in range(n):
        t = i / SAMPLE_RATE
        env = (1.0 - i / n) ** 3.0
        s = math.sin(2 * math.pi * 900.0 * t) * env * 0.5
        samples.append(s)
    write_wav("/home/ferrianes/Code/VEIL/assets/audio/sfx_click.wav", samples)

def gen_music():
    # Helper for synth note
    def synth_note(freq, duration, wave_type="sine", amp=0.2):
        n = int(SAMPLE_RATE * duration)
        out = []
        for i in range(n):
            t = i / SAMPLE_RATE
            # Attack-Decay envelope
            att = min(1.0, t / 0.03)
            dec = max(0.0, (duration - t) / duration)
            env = att * (dec ** 1.2)
            if wave_type == "sine":
                s = math.sin(2 * math.pi * freq * t)
            elif wave_type == "warm":
                s = math.sin(2 * math.pi * freq * t) * 0.6 + math.sin(4 * math.pi * freq * t) * 0.3 + math.sin(6 * math.pi * freq * t) * 0.1
            elif wave_type == "pad":
                # Detuned chorus
                s = math.sin(2 * math.pi * freq * t) * 0.5 + math.sin(2 * math.pi * (freq * 1.005) * t) * 0.25 + math.sin(2 * math.pi * (freq * 0.995) * t) * 0.25
            elif wave_type == "bass":
                s = math.sin(2 * math.pi * freq * t) * 0.8 + ((1.0 if math.sin(2 * math.pi * freq * t) > 0 else -1.0) * 0.2)
            out.append(s * env * amp)
        return out

    # 1. Real World Exploration Theme (Peaceful, ancient, 8-bar loop, 120 BPM, 8 seconds)
    # Chord progression: Am -> F -> C -> G
    notes_map = {
        "A2": 110.0, "C3": 130.81, "E3": 164.81, "F2": 87.31, "G2": 98.0,
        "A3": 220.0, "C4": 261.63, "D4": 293.66, "E4": 329.63, "G4": 392.0, "A4": 440.0, "B4": 493.88, "C5": 523.25
    }
    
    total_len = int(SAMPLE_RATE * 8.0) # 8 seconds loop
    real_track = [0.0] * total_len

    # Bassline & Arpeggio pattern
    pattern = [
        # Bar 1 & 2: Am (A2 + A3-C4-E4-A4 arpeggio)
        (0.0, "A2", "bass", 1.8, 0.25),
        (0.0, "A3", "warm", 0.25, 0.15), (0.25, "C4", "warm", 0.25, 0.15), (0.5, "E4", "warm", 0.25, 0.15), (0.75, "A4", "warm", 0.25, 0.18),
        (1.0, "E4", "warm", 0.25, 0.15), (1.25, "C4", "warm", 0.25, 0.15), (1.5, "B4", "warm", 0.45, 0.18),
        # Bar 3 & 4: F (F2 + F3-A3-C4-F4)
        (2.0, "F2", "bass", 1.8, 0.25),
        (2.0, "A3", "warm", 0.25, 0.15), (2.25, "C4", "warm", 0.25, 0.15), (2.5, "F4", "warm", 0.25, 0.18), (2.75, "A4", "warm", 0.25, 0.18),
        (3.0, "C4", "warm", 0.25, 0.15), (3.25, "A3", "warm", 0.25, 0.15), (3.5, "G4", "warm", 0.45, 0.18),
        # Bar 5 & 6: C (C3 + C4-E4-G4-C5)
        (4.0, "C3", "bass", 1.8, 0.25),
        (4.0, "C4", "warm", 0.25, 0.15), (4.25, "E4", "warm", 0.25, 0.15), (4.5, "G4", "warm", 0.25, 0.18), (4.75, "C5", "warm", 0.25, 0.18),
        (5.0, "G4", "warm", 0.25, 0.15), (5.25, "E4", "warm", 0.25, 0.15), (5.5, "D4", "warm", 0.45, 0.18),
        # Bar 7 & 8: G (G2 + G3-B3-D4-G4)
        (6.0, "G2", "bass", 1.8, 0.25),
        (6.0, "D4", "warm", 0.25, 0.15), (6.25, "G4", "warm", 0.25, 0.18), (6.5, "B4", "warm", 0.25, 0.18), (6.75, "D4", "warm", 0.25, 0.15),
        (7.0, "E4", "warm", 0.25, 0.18), (7.25, "C4", "warm", 0.25, 0.15), (7.5, "A3", "warm", 0.45, 0.18),
    ]

    for start_t, note_k, w_type, dur, amp in pattern:
        freq = notes_map.get(note_k, 220.0)
        s_arr = synth_note(freq, dur, w_type, amp)
        st_idx = int(start_t * SAMPLE_RATE)
        for idx, s_val in enumerate(s_arr):
            pos = st_idx + idx
            if pos < total_len:
                real_track[pos] += s_val

    write_wav("/home/ferrianes/Code/VEIL/assets/audio/bgm_real.wav", real_track)

    # 2. Veil World Theme (Dark, ambient astral pad, ethereal, 8s loop)
    # Progression: Dm -> Bb -> Gm -> A
    v_notes = {
        "D2": 73.42, "F2": 87.31, "G2": 98.0, "A2": 110.0, "Bb2": 116.54,
        "D3": 146.83, "F3": 174.61, "A3": 220.0, "Bb3": 233.08, "C#4": 277.18, "D4": 293.66, "F4": 349.23, "A4": 440.0
    }
    veil_track = [0.0] * total_len
    v_pattern = [
        # Dm pad
        (0.0, "D2", "pad", 2.0, 0.3), (0.0, "F3", "pad", 2.0, 0.15), (0.0, "A3", "pad", 2.0, 0.15),
        (0.5, "D4", "warm", 0.4, 0.12), (1.2, "F4", "warm", 0.5, 0.14),
        # Bb pad
        (2.0, "Bb2", "pad", 2.0, 0.3), (2.0, "D3", "pad", 2.0, 0.15), (2.0, "F3", "pad", 2.0, 0.15),
        (2.5, "Bb3", "warm", 0.4, 0.12), (3.2, "D4", "warm", 0.5, 0.14),
        # Gm pad
        (4.0, "G2", "pad", 2.0, 0.3), (4.0, "Bb3", "pad", 2.0, 0.15), (4.0, "D4", "pad", 2.0, 0.15),
        (4.5, "G4", "warm", 0.4, 0.12), (5.2, "F4", "warm", 0.5, 0.14),
        # A pad / tension
        (6.0, "A2", "pad", 2.0, 0.3), (6.0, "C#4", "pad", 2.0, 0.15), (6.0, "E3", "pad", 2.0, 0.15),
        (6.5, "A4", "warm", 0.4, 0.14), (7.2, "C#4", "warm", 0.5, 0.15),
    ]
    for start_t, note_k, w_type, dur, amp in v_pattern:
        freq = v_notes.get(note_k, notes_map.get(note_k, 220.0))
        s_arr = synth_note(freq, dur, w_type, amp)
        st_idx = int(start_t * SAMPLE_RATE)
        for idx, s_val in enumerate(s_arr):
            pos = st_idx + idx
            if pos < total_len:
                veil_track[pos] += s_val

    write_wav("/home/ferrianes/Code/VEIL/assets/audio/bgm_veil.wav", veil_track)

    # 3. Boss Theme (Driving, 140 BPM, 6.85s loop, intense bassline + dramatic chords)
    boss_len = int(SAMPLE_RATE * 6.85)
    boss_track = [0.0] * boss_len
    # Fast 16th note bassline
    bass_notes = ["E2", "E2", "G2", "E2", "A2", "G2", "E2", "D2"] * 4
    step_time = 6.85 / 32.0
    for idx, b_note in enumerate(bass_notes):
        st = idx * step_time
        freq = {"E2": 82.41, "G2": 98.0, "A2": 110.0, "D2": 73.42}[b_note]
        s_arr = synth_note(freq, step_time * 0.85, "bass", 0.28)
        st_idx = int(st * SAMPLE_RATE)
        for i_s, val in enumerate(s_arr):
            p = st_idx + i_s
            if p < boss_len:
                boss_track[p] += val

    # Dramatic stab chords
    stabs = [
        (0.0, 164.81), (1.71, 196.0), (3.42, 220.0), (5.14, 146.83)
    ]
    for st, f_base in stabs:
        for mult in [1.0, 1.2, 1.5]:
            s_arr = synth_note(f_base * mult, 0.8, "pad", 0.2)
            st_idx = int(st * SAMPLE_RATE)
            for i_s, val in enumerate(s_arr):
                p = st_idx + i_s
                if p < boss_len:
                    boss_track[p] += val

    write_wav("/home/ferrianes/Code/VEIL/assets/audio/bgm_boss.wav", boss_track)

    # 4. Title Theme: Mystical ambient intro (8s loop)
    title_track = [0.0] * total_len
    t_pattern = [
        (0.0, "A2", "pad", 3.8, 0.25), (0.0, "E3", "pad", 3.8, 0.15), (0.0, "C4", "pad", 3.8, 0.15),
        (0.8, "A4", "warm", 0.6, 0.15), (1.8, "E4", "warm", 0.6, 0.15), (2.8, "C5", "warm", 0.8, 0.15),
        (4.0, "F2", "pad", 3.8, 0.25), (4.0, "C3", "pad", 3.8, 0.15), (4.0, "A3", "pad", 3.8, 0.15),
        (4.8, "F4", "warm", 0.6, 0.15), (5.8, "C4", "warm", 0.6, 0.15), (6.8, "G4", "warm", 0.8, 0.15),
    ]
    for start_t, note_k, w_type, dur, amp in t_pattern:
        freq = notes_map.get(note_k, 220.0)
        s_arr = synth_note(freq, dur, w_type, amp)
        st_idx = int(start_t * SAMPLE_RATE)
        for idx, s_val in enumerate(s_arr):
            pos = st_idx + idx
            if pos < total_len:
                title_track[pos] += s_val

    write_wav("/home/ferrianes/Code/VEIL/assets/audio/bgm_title.wav", title_track)
    print("Generated all SFX and looping BGM tracks successfully!")

if __name__ == "__main__":
    gen_sfx()
    gen_music()
