import json
import sounddevice as sd
import numpy as np
from vosk import Model, KaldiRecognizer
from gtts import gTTS
import os
import streamlit as st
from google import genai

# === API KEY ===
GEMINI_API_KEY = "AIzaSyAmR8QMcmAG8MQ8BKRgIVB5N9QMCe1eOO4"
client = genai.Client(api_key=GEMINI_API_KEY)

# === 1. Speech-to-Text (STT) ===
def speech_to_text(duration=7):
    model = Model(r"C:\Users\Chandan Chutia\Downloads\vosk\vosk-model-small-en-in-0.4\vosk-model-small-en-in-0.4")
    samplerate = 16000
    rec = KaldiRecognizer(model, samplerate)

    st.info("🎙️ Please speak your symptoms now...")
    recording = sd.rec(int(duration * samplerate), samplerate=samplerate, channels=1, dtype='int16')
    sd.wait()

    rec.AcceptWaveform(recording.tobytes())
    result = rec.Result()
    text = json.loads(result)['text']
    return text

# === 2. Gemini AI Analysis ===
def analyze_symptoms_with_gemini(symptoms_text):
    prompt = f"""
    You are a medical assistant AI. Based on the following symptoms, predict the most likely disease
    and suggest some safe precautions or remedies.

    Symptoms: {symptoms_text}

    Format your response as:
    Disease: <predicted disease>
    Suggestion: <advice>
    """

    response = client.models.generate_content(
        model="gemini-1.5-flash",
        contents=prompt
    )

    return response.text.strip()

# === 3. Text-to-Speech (TTS) ===
def text_to_speech(suggestion_text):
    tts = gTTS(text=suggestion_text, lang='en')
    tts.save("suggestion.mp3")
    return "suggestion.mp3"

# === Streamlit UI ===
def main():
    st.title("🩺 Voice/Text Symptom Analyzer")
    st.markdown("You can either **speak** your symptoms or **type** them below.")

    col1, col2 = st.columns(2)

    # 🎙️ Voice Input
    with col1:
        if st.button("🎙️ Record Voice"):
            with st.spinner("Recording... please speak"):
                symptoms_text = speech_to_text(duration=7)

            if not symptoms_text.strip():
                st.error("No speech recognized. Please try again.")
                return

            st.success(f"📝 Recognized Symptoms: {symptoms_text}")

            ai_response = analyze_symptoms_with_gemini(symptoms_text)
            st.warning(f"🤒 Gemini's Analysis:\n\n{ai_response}")

            # Speak suggestion
            mp3_file = text_to_speech(ai_response)
            audio_file = open(mp3_file, "rb")
            st.audio(audio_file.read(), format="audio/mp3")

    # ⌨️ Written Input
    with col2:
        written_symptoms = st.text_area("✍️ Or type your symptoms here:")
        if st.button("📤 Analyze Written Symptoms"):
            if not written_symptoms.strip():
                st.error("Please enter symptoms to analyze.")
                return

            st.success(f"📝 Entered Symptoms: {written_symptoms}")

            ai_response = analyze_symptoms_with_gemini(written_symptoms)
            st.warning(f"🤒 Gemini's Analysis:\n\n{ai_response}")

            # Speak suggestion
            mp3_file = text_to_speech(ai_response)
            audio_file = open(mp3_file, "rb")
            st.audio(audio_file.read(), format="audio/mp3")

if __name__ == "__main__":
    main()
