from core.synthesizer import AudioSynthesizer
from core.tracer import ExecutionTracer
import streamlit as st

st.set_page_config(page_title="Algorythm", page_icon="🎵", layout="wide")

st.title("🎵 Algorythm")
st.caption("Listen to the Heartbeat of Your Code")

# Yan Menü Kontrolleri
st.sidebar.header("🎛️ Ses Kontrol Paneli")
selected_scale = st.sidebar.selectbox(
    "Müzikal Gam / Scale",
    [
        "C Major Pentatonic (Zen)",
        "A Minor Pentatonic (Synthwave)",
        "Blues Mode (Cyberpunk)",
    ],
)
selected_wave = st.sidebar.selectbox(
    "Ses Karakteri (Waveform)",
    ["Sine (Clean)", "Square (8-Bit Retro)", "Sawtooth (Cyberpunk)"],
)

default_code = """def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True

primes = [x for x in range(1, 15) if is_prime(x)]"""

col1, col2 = st.columns([1, 1])

with col1:
  user_code = st.text_area(
      "Python Kodunuzu Yazın:", default_code, height=350
  )
  run_btn = st.button("Sesi Üret ve Dinle 🚀", use_container_width=True)

with col2:
  if run_btn:
    try:
      tracer = ExecutionTracer()
      events = tracer.run(user_code)

      synthesizer = AudioSynthesizer()
      wav_bytes, raw_samples = synthesizer.synthesize(
          events, scale_name=selected_scale, wave_type=selected_wave
      )

      st.success(f"Çalışma Tamamlandı! Toplam Adım: {len(events)}")
      st.audio(wav_bytes, format="audio/wav")

      # Metrik Göstergeleri
      calls = sum(1 for e in events if e["type"] == "call")
      lines = sum(1 for e in events if e["type"] == "line")

      m1, m2 = st.columns(2)
      m1.metric("Fonksiyon Çağrısı", calls)
      m2.metric("Çalıştırılan Satır", lines)

      # Ses Dalgası Görselleştirici (Waveform)
      st.markdown("### 📊 Ses Dalgası (Waveform Visualizer)")
      downsampled = raw_samples[:: max(1, len(raw_samples) // 300)]
      st.line_chart(downsampled)

    except Exception as e:
      st.error(f"Kod çalıştırılırken hata oluştu: {e}")