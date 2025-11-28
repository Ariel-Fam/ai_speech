import os
import tempfile
from langchain_community.llms import Ollama
import pygame as pg
from gtts import gTTS
import streamlit as st 
from PIL import Image
import time
import pyttsx3
import speech_recognition as sr
import playsound


class AiSpeech:

    responses = {}

    def __init__(self, language="en"):

        self.language = language
        self.llm_object = Ollama(model="llama3.1")




    def prompt_ai(self, prompt):

        with st.spinner("Storing prompt in the responses dictionary >>>>{}...."):
            time.sleep(4)

            self.llm_object = Ollama(model="llama3.1")
            self.llm_chat = self.llm_object.invoke(prompt)
            self.responses["response"] = [self.llm_chat]
            print("Response Successfully Stored")

    def read_response(self):
        with st.spinner("Generating text and Audio, text will appear first, audio requires additional processing"):
            time.sleep(10)
            img = Image.open("images/Space Pointer Logo.png")
            st.image(image=img)

            self.response = self.responses["response"][0]
            self.title = st.title("Ai Response")
            st.write(self.response)



    def hear_response(self):


        # Create Temporay File

        with st.spinner("Loading Audio Response"):

            time.sleep(4)

            with tempfile.NamedTemporaryFile(delete="false", suffix=".mp3") as fp:
                file_path_name = fp.name

            # Create text speeach
            text = self.responses["response"][0]

            tts = gTTS(text=text, lang=self.language, slow=False)
            tts.save(file_path_name)

             # Init Mixer

            pg.mixer.init()


            #Play audio

            pg.mixer.music.load(file_path_name)
            pg.mixer.music.play()

            # Wait for audio to play
            while pg.mixer.music.get_busy():
                pg.time.Clock().tick(4)

             # Close mixer and Delet Tempfile

            pg.mixer.quit()
            os.unlink(file_path_name)



    def speak_to_ai(self):

        speech_engine = sr.Recognizer()

        while True:
            try:

                with sr.Microphone() as mic:

                    # Listen to audio from mic:
                    speech_engine.adjust_for_ambient_noise(source=mic, duration=0.3)
                    audio = speech_engine.listen(mic)
                    print("Transcribing Audio")

                    # Extract Text:
                    text = speech_engine.recognize_google(audio, language="en")
                    text.lower()

                    # Pass Text to LLM:
                    print("Generating Ai Response")
                    llm_text = self.llm_object.invoke(text)
                    print("Transferring Ai Response to vocal engine....")
                    time.sleep(4)
                    print(llm_text)


                    # Generate Audio:
                    print("Generating Ai Vocal Response....")
                    self.tts = gTTS(text=llm_text, lang="en")
                    mp3_file = "temp_audio.mp3"
                    self.tts.save(mp3_file)
                    playsound.playsound(mp3_file)
                    time.sleep(4)
                    os.unlink(mp3_file)

            except sr.UnknownValueError:
                speech_engine = sr.Recognizer()
                continue


if __name__ == "__main__":

    ai_chat = AiSpeech()
    prompt = ai_chat.prompt_ai("What is a Nebula ?")
    read = ai_chat.read_response()







    


