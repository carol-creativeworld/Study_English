import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
from googletrans import Translator
duration = 5
sample_rate = 44100
# níveis com 10 palavras cada
words_by_level = {
    "fácil": {"gato": "cat", "cachorro": "dog", "maçã": "apple", "leite": "milk", "sol": "sun", "três": "three", "menino": "boy", "você": "you", "bom": "good", "carro": "car"},
    "médio": {"casa": "house", "escola": "school", "amigo": "friend", "janela": "window", "amarelo": "yellow", "açúcar": "sugar", "computador": "computer", "telefone": "phone", "livro": "book", "carro": "car"},
    "difícil": {"tecnologia": "technology", "universidade": "university", "informação": "information", "pronúncia": "pronunciation", "imaginação": "imagination", "responsabilidade": "responsibility", "cem": "hundred","borboleta": "butterfly", "esquilo": "squirrel", "lobisomem": "werewolf"}
}
#pontos, erros e limite de erro
score = 0

errors = 0

max_errors = 3

recognizer = sr.Recognizer()

#começo do jogo
print("-*" * 40)

print("👋BEM-VINDO AO JOGO STUDY ENGLISH!  ")

print("-*" * 40)

print(f"Você pode errar apenas {max_errors} vezes. Boa sorte! E nã se esqueça: o erro nos deixa mais próximos do acerto!\n")
#loop
for level, words in words_by_level.items():
    if errors >= max_errors:
        break

    print(f"\n--- Iniciando Nível: {level.upper()} ---")

    for pt_word, en_expected in words.items():
        if errors >= max_errors:
            print("\nVocê atingiu o limite de erros☹️. O jogo acabou.")
            break

        print(f"\n🤔como se diz '{pt_word}' em inglês?")
        print("Prepare-se para falar...")
        print("💬fale!")
        recording = sd.rec(
            int(duration * sample_rate),
            samplerate=sample_rate,
            channels=1,
            dtype="int16",
        )
        sd.wait()
        wav.write("output.wav", sample_rate, recording)
        print("Analisando resposta...🕑")

        try:
            with sr.AudioFile("output.wav") as source:
                audio = recognizer.record(source)
#reconhecendo ingles
            spoken_text = (
                recognizer.recognize_google(audio, language="en-US")
                .strip()
                .lower()
            )
            print(f"Você disse: '{spoken_text}'")
#avaliação
            if spoken_text == en_expected.lower():
                score += 10
                print(f"🤩correto! +10 pontos. Agora você tem {score} pontos.")
            else:
                errors += 1
                print(
                    f"😓incorreto. A resposta certa é '{en_expected}'."
                )
                print(f"Erros: {errors}/{max_errors}")

        except sr.UnknownValueError:
            errors += 1
            print("🤨não foi possível entender o que você disse.")
            print(f"Erros: {errors}/{max_errors}")
        except sr.RequestError as e:
            print(f"Erro na conexão : {e}")
# the end
print("\n" + "=" * 40)
print("FIM DE JOGO! 🏁")
print(f"Pontuação final: {score} pontos")
print(f"Total de erros: {errors}")
print("=" * 40)