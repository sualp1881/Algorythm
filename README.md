# 🎵 Algorythm
> **Listen to the Heartbeat of Your Code**

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/streamlit-1.25+-FF4B4B.svg)](https://streamlit.io/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

**Algorythm** is a runtime code sonification tool that dynamically translates Python code execution into real-time harmonic audio and interactive waveform visualizations.

---

## ⚡ How It Works

Unlike static AST analyzers, **Algorythm** inspects execution at runtime using Python's native `sys.settrace` framework. Every line execution, function call, and return event generates exact frequency waveforms.

```mermaid
graph LR
    A[Python Code Input] --> B[sys.settrace Runtime Tracer]
    B --> C[Execution Events Stream]
    C --> D[Audio Synthesizer Engine]
    D --> E[Harmonic WAV Buffer]
    D --> F[Waveform Visualizer]