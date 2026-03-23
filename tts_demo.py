from gtts import gTTS
import pygame
import tempfile
import os

def texto_a_voz(texto, idioma='es'):
    # 1. SÍNTESIS: Convertir texto a audio con gTTS
    tts = gTTS(text=texto, lang=idioma, slow=False)

    # 2. GUARDAR en archivo temporal
    with tempfile.NamedTemporaryFile(delete=False, suffix='.mp3') as tmp:
        tts.save(tmp.name)
        ruta_audio = tmp.name

    # 3. REPRODUCIR con pygame
    pygame.mixer.init()
    pygame.mixer.music.load(ruta_audio)
    pygame.mixer.music.play()

    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)

    pygame.mixer.music.unload()
    pygame.mixer.quit()
    os.remove(ruta_audio)


# --Demo 
ejemplos = [
    ("Hola, esto es una demostración de Text to Speech.", "es"),
    ("Hello, this is a Text to Speech demonstration.",    "en"),
    ("Bonjour, ceci est une démonstration.",              "fr"),
]

for texto, idioma in ejemplos:
    print(f"[{idioma}] {texto}")
    texto_a_voz(texto, idioma)

print("\nDemo terminado.")
#python tts_demo.py
