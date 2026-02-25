import os
import threading
import time
import speech_recognition as sr
from openai import OpenAI
from gtts import gTTS
from playsound import playsound
from dotenv import load_dotenv


load_dotenv()

#client = OpenAI(api_key="YOUR_API_KEY")
client = OpenAI()

# Flag to control listening
listening = True

def listen():
    """Listen for audio with noise filtering optimized for Indian environment"""
    r = sr.Recognizer()
    # Noise filtering for Indian environment
    # Increase energy threshold to filter out ambient noise
    r.energy_threshold = 4000  # Higher threshold for noisy environments
    r.dynamic_energy_threshold = True  # Adapt to ambient noise
    r.phrase_time_limit = 10  # Max 10 seconds per phrase
    
    with sr.Microphone() as source:
        # Adjust for noise
        r.adjust_for_ambient_noise(source, duration=1)
        print("Listening...")
        try:
            audio = r.listen(source, timeout=5, phrase_time_limit=10)
        except sr.RequestError:
            return None
    
    try:
        return r.recognize_google(audio)
    except Exception as e:
        print(f"Could not understand audio: {str(e)}")
        return None

def ask_chatgpt(text):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": text}]
    )
    return response.choices[0].message.content

def speak(text):
    tts = gTTS(text=text, lang="en")
    tts.save("reply.mp3")
    playsound("reply.mp3")
    os.remove("reply.mp3")

def detect_wake_word(text):
    if text and "chitti" in text.lower():
        return True
    return False

def background_listener():
    """Background listening thread"""
    global listening
    print("🎤 Background listener started. Say 'chitti' to activate...")
    
    while listening:
        try:
            user_text = listen()
            if user_text:
                print(f"[Background] Heard: {user_text}")
                if detect_wake_word(user_text):
                    print("🎯 Wake word detected! Listening for command...")
                    speak("I'm listening")
                    command_text = listen()
                    if command_text:
                        print(f"Processing command: {command_text}")
                        reply = ask_chatgpt(command_text)
                        speak(reply)
        except KeyboardInterrupt:
            listening = False
            break
        except Exception as e:
            print(f"Error: {e}")
            time.sleep(1)

# Start background listener thread
listener_thread = threading.Thread(target=background_listener, daemon=True)
listener_thread.start()

# Keep main thread alive
try:
    while listening:
        time.sleep(1)
except KeyboardInterrupt:
    print("\n👋 Shutting down...")
    listening = False
    listener_thread.join(timeout=2)


    # newenv\Scripts\activate
    # python SmartSpeaker\assistant.py