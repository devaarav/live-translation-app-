import speech_recognition as sr
import pyttsx3
from googletrans import Translator

def speak(text,language='en'):
    engine = pyttsx3.init()
    engine.setProperty('rate',150)
    voices = engine.getProperty('voices')

    if language == 'en':
        engine.setProperty('voice',voices[0].id)
    else:
      engine.setProperty('voice',voices[1].id)

    engine.say(text)
    engine.runAndWait()

def recognize_speech():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening(please say in english)...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)
    try:
        print("Recognizing...")
        text = recognizer.recognize_google(audio)
        print(f"You said: {text}")
        return text
    except sr.UnknownValueError:
        print("Sorry, I couldn't understand what you said.")
        return ""
    except sr.RequestError as e:
        print(f"Error with the speech recognition service: {e}")
        return ""

def translate_text(text,target_language):
    translator = Translator()
    translation = translator.translate(text,dest=target_language)
    print(f"TranslationText: {translation.text}")
    return translation.text

def display_language_options():
  print("Available Languages:")
  print("1.English")
  print("2.Spanish")
  print("3.French")
  print("4.German")
  print("5.Italian")
  print("6.Japanese")
  print("7.Chinese")
  print("8.Korean")
  print("9.Russian")
  print("10.Arabic")
  print("11.Portuguese")
  print("12.Dutch")
  print("13.Swedish")
  print("14.Norwegian")
  print("15.Finnish")
  print("16.Danish")
  print("17.Turkish")
  print("18.Greek")
  print("19.Hebrew")
  print("20.Hindi")
  print("21.Indonesian")
  print("22.Malayalam")
  print("23.Tamil")
  print("24.Telugu")
  print("25.Urdu")
  print("26.Thai")
  print("27.Vietnamese")
  print("28.Ukrainian")
  print("29.Czech")
  print("30.Hungarian")
  print("31.Romanian")
  print("32.Slovenian")
  print("33.Slovakian")
  print("34.Serbian")
  print("35.Croatian")

display_language_options()
choice = input("Choose a language (enter the corresponding number): ")
language_dict = {
    '1':'en',
    '2':'es',
    '3':'fr',
    '4':'de',
    '5':'it',
    '6':'ja',
    '7':'zh-cn',
    '8':'ko',
    '9':'ru',
    '10':'ar',
    '11':'pt',
    '12':'nl',
    '13':'sv',
    '14':'no',
    '15':'fi',
    '16':'da',
    '17':'tk',
    '18':'el',
    '19':'he',
    '20':'hi',
    '21':'id',
    '22':'ml',
    '23':'ta',
    '24':'te',
    '25':'ur',
    '26':'th',
    '27':'vi',
    '28':'uk',
    '29':'cs',
    '30':'hu',
    '31':'ro',
    '32':'sl',
    '33':'sk',
    '34':'sr',
    '35':'hr',
}

def main():
   target_language = language_dict.get(choice)
   if target_language:
       original_text = recognize_speech()
       if original_text:
           translated_text = translate_text(original_text,target_language)
           speak(translated_text,target_language)
           print("Translation Complete!")
       else:
           print("No speech recognized.")
   else:
       print("Invalid language choice.")

if __name__ == "__main__":
    main()