import os
import time
import glob
from google import genai
from google.genai import types

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

INSTRUCCIONES = """
Eres el editor de mi jardín digital. Transforma la nota en bruto en Markdown limpio listo para publicar.
Devuelve SOLO el código Markdown sin saludos.
Incluye siempre este bloque YAML al principio:
---
title: [Título claro]
date: [Fecha actual YYYY-MM-DD]
status: semilla
tags: [máximo 4 etiquetas en minúsculas]
---
Divide en subtítulos (##) y sugiere enlaces internos [[nombre-nota]] solo si son clave.
"""

os.makedirs("notas", exist_ok=True)
archivos = glob.glob("borradores/*.md") + glob.glob("borradores/*.txt")

for ruta in archivos:
    with open(ruta, "r", encoding="utf-8") as f:
        contenido = f.read()

    respuesta = client.models.generate_content(
        model="gemini-helium",
        contents=contenido,
        config=types.GenerateContentConfig(
            system_instruction=INSTRUCCIONES,
            temperature=0.2,
        ),
    )

    nombre_archivo = os.path.splitext(os.path.basename(ruta))[0] + ".md"
    with open(f"notas/{nombre_archivo}", "w", encoding="utf-8") as f:
        f.write(respuesta.text)

    os.remove(ruta)
    time.sleep(7)
