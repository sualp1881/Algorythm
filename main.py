from core.tracer import ExecutionTracer
from core.synthesizer import AudioSynthesizer

def main():
    sample_code = """
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

result = fibonacci(5)
"""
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
