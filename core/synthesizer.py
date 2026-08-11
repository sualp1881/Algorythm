import io
import math
import struct
import wave


class AudioSynthesizer:

  SCALES = {
      "C Major Pentatonic (Zen)": [
          261.63,
          293.66,
          329.63,
          392.00,
          440.00,
          523.25,
          587.33,
          659.25,
      ],
      "A Minor Pentatonic (Synthwave)": [
          220.00,
          261.63,
          293.66,
          329.63,
          392.00,
          440.00,
          523.25,
          587.33,
      ],
      "Blues Mode (Cyberpunk)": [
          220.00,
          261.63,
          293.66,
          311.13,
          329.63,
          392.00,
          440.00,
      ],
  }

  def __init__(self, sample_rate=44100):
    self.sample_rate = sample_rate

  def _generate_wave(self, wave_type: str, freq: float, t: float) -> float:
    angle = 2 * math.pi * freq * t
    if wave_type == "Square (8-Bit Retro)":
      return 1.0 if math.sin(angle) >= 0 else -1.0
    elif wave_type == "Sawtooth (Cyberpunk)":
      return 2.0 * (t * freq - math.floor(0.5 + t * freq))
    else:  # Sine (Clean)
      return math.sin(angle)

  def synthesize(
      self,
      events: list,
      scale_name="C Major Pentatonic (Zen)",
      wave_type="Sine (Clean)",
  ):
    scale = self.SCALES.get(scale_name, self.SCALES["C Major Pentatonic (Zen)"])
    audio_samples = []

    for ev in events:
      ev_type = ev["type"]
      line = ev["line"]
      depth = ev["depth"]

      scale_idx = (line + depth) % len(scale)
      freq = scale[scale_idx]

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
        raw_val = self._generate_wave(wave_type, freq, t)
        sample = raw_val * decay
        audio_samples.append(int(sample * 32767 * 0.3))

    buffer = io.BytesIO()
    with wave.open(buffer, "wb") as wav_file:
      wav_file.setnchannels(1)
      wav_file.setsampwidth(2)
      wav_file.setframerate(self.sample_rate)

      frames = bytearray()
      for s in audio_samples:
        frames.extend(struct.pack("<h", s))
      wav_file.writeframes(frames)

    buffer.seek(0)
    return buffer.getvalue(), audio_samples