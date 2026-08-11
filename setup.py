import os

# 1. Klasör yapısını oluştur
os.makedirs("core", exist_ok=True)

# 2. Dosya içerikleri
files = {
    "core/tracer.py": """import sys

class ExecutionTracer:
    def __init__(self):
        self.events = []
        self.depth = 0

    def _trace_func(self, frame, event, arg):
        func_name = frame.f_code.co_name
        
        if func_name in ("_trace_func", "<genexpr>"):
            return self._trace_func

        if event == "call":
            self.depth += 1
            self.events.append({
                "type": "call",
                "line": frame.f_lineno,
                "func": func_name,
                "depth": self.depth
            })
        elif event == "line":
            self.events.append({
                "type": "line",
                "line": frame.f_lineno,
                "func": func_name,
                "depth": self.depth
            })
        elif event == "return":
            self.events.append({
                "type": "return",
                "line": frame.f_lineno,
                "func": func_name,
                "depth": self.depth
            })
            self.depth = max(0, self.depth - 1)

        return self._trace_func

    def run(self, code_str: str):
        self.events = []
        self.depth = 0
        compiled_code = compile(code_str, "<user_code>", "exec")
        execution_scope = {}
        
        sys.settrace(self._trace_func)
        try:
            exec(compiled_code, execution_scope)
        finally:
            sys.settrace(None)
            
        return self.events
""",
    "core/synthesizer.py": """import wave
import struct
import math
import io

class AudioSynthesizer:
    def __init__(self, sample_rate=44100):
        self.sample_rate = sample_rate
        # Do Majör Pentatonik Gam (C4, D4, E4, G4, A4, C5, D5, E5)
        self.scale = [261.63, 293.66, 329.63, 392.00, 440.00, 523.25, 587.33, 659.25]

    def synthesize(self, events: list) -> bytes:
        audio_samples = []
        
        for ev in events:
            ev_type = ev["type"]
            line = ev["line"]
            depth = ev["depth"]
            
            scale_idx = (line + depth) % len(self.scale)
            freq = self.scale[scale_idx]
            
            if ev_type == "call":
                duration = 0.16
                freq = freq / 2.0
            elif ev_type == "return":
                duration = 0.14
                freq = freq * 1.5
            else:
                duration = 0.05
                
            num_samples = int(self.sample_rate * duration)
            for i in range(num_samples):
                t = i / self.sample_rate
                decay = math.exp(-8 * (i / num_samples))
                sample = math.sin(2 * math.pi * freq * t) * decay
                audio_samples.append(int(sample * 32767 * 0.4))
                
        buffer = io.BytesIO()
        with wave.open(buffer, 'wb') as wav_file:
            wav_file.setnchannels(1)
            wav_file.setsampwidth(2)
            wav_file.setframerate(self.sample_rate)
            
            frames = bytearray()
            for s in audio_samples:
                frames.extend(struct.pack('<h', s))
            wav_file.writeframes(frames)
            
        buffer.seek(0)
        return buffer.getvalue()
""",
    "main.py": """from core.tracer import ExecutionTracer
from core.synthesizer import AudioSynthesizer

def main():
    sample_code = \"\"\"
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

result = fibonacci(5)
\"\"\"
    print("⚡ Algorythm: Kod izleniyor...")
    tracer = ExecutionTracer()
    events = tracer.run(sample_code)
    
    print(f"🎵 {len(events)} çalışma adımı yakalandı. Ses sentezleniyor...")
    synthesizer = AudioSynthesizer()
    wav_bytes = synthesizer.synthesize(events)
    
    with open("algorythm_output.wav", "wb") as f:
        f.write(wav_bytes)
        
    print("✅ 'algorythm_output.wav' başarıyla oluşturuldu!")

if __name__ == "__main__":
    main()
""",
    "app.py": """import streamlit as st
from core.tracer import ExecutionTracer
from core.synthesizer import AudioSynthesizer

st.set_page_config(page_title="Algorythm", page_icon="🎵", layout="wide")

st.title("🎵 Algorythm")
st.subheader("Listen to the Heartbeat of Your Code")

default_code = \"\"\"def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True

primes = [x for x in range(1, 15) if is_prime(x)]\"\"\"

col1, col2 = st.columns([1, 1])

with col1:
    user_code = st.text_area("Python Kodunuzu Yazın:", default_code, height=300)
    run_btn = st.button("Sesi Üret ve Dinle 🚀", use_container_width=True)

with col2:
    if run_btn:
        try:
            tracer = ExecutionTracer()
            events = tracer.run(user_code)
            
            synthesizer = AudioSynthesizer()
            wav_bytes = synthesizer.synthesize(events)
            
            st.success(f"Çalışma Tamamlandı! Toplam Adım: {len(events)}")
            st.audio(wav_bytes, format="audio/wav")
            
            calls = sum(1 for e in events if e["type"] == "call")
            lines = sum(1 for e in events if e["type"] == "line")
            
            m1, m2 = st.columns(2)
            m1.metric("Fonksiyon Çağrısı", calls)
            m2.metric("Çalıştırılan Satır", lines)
            
        except Exception as e:
            st.error(f"Kod çalıştırılırken hata oluştu: {e}")
""",
    "README.md": """# Algorythm 🎵
> Listen to the Heartbeat of Your Code

An interactive runtime sonification tool that converts Python code execution into real-time harmonic audio.
""",
}

# 3. Dosyaları diske yaz
for filepath, content in files.items():
  with open(filepath, "w", encoding="utf-8") as f:
    f.write(content)

print(
    "🚀 Algorythm projesi başarıyla kuruldu! Tüm klasörler ve dosyalar"
    " oluşturuldu."
)