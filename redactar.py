import os
import glob
from google import genai

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
os.makedirs("borradores", exist_ok=True)
os.makedirs("content", exist_ok=True)

# Solo lee las notas que subas a la carpeta 'borradores'
archivos = glob.glob("borradores/**/*.md", recursive=True)

for ruta in archivos:
    nombre_archivo = os.path.basename(ruta)
    ruta_salida = os.path.join("content", nombre_archivo)

    # Si el artículo ya está publicado en 'content/', no lo repite
    if os.path.exists(ruta_salida):
        continue

    with open(ruta, "r", encoding="utf-8") as f:
        notas = f.read()

    if not notas.strip():
        continue

    titulo_limpio = nombre_archivo.replace(".md", "").replace("-", " ")

    prompt = f"""
    Actúa como un redactor SEO experto. Transforma estas notas de Obsidian en un artículo completo, bien estructurado y listo para publicar en mi web.

    NOTAS ORIGINALES:
    {notas}

    INSTRUCCIONES:
    - Escribe en español de España, con tono claro, cercano y riguroso.
    - Empieza OBLIGATORIAMENTE con este encabezado YAML exacto para Quartz (sin bloques de código ```yaml alrededor):
---
title: "{titulo_limpio}"
description: "Escribe aquí una meta descripción atractiva de máximo 150 caracteres"
---
    - Responde directamente al tema principal en los dos primeros párrafos.
    - Estructura el texto con subtítulos H2 y H3 claros, listas y párrafos cortos.
    - Desarrolla y amplía mis apuntes con explicaciones útiles, sin inventar datos falsos ni meter relleno.
    """

    respuesta = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
    )

    # Limpia posibles marcas de bloque markdown si Gemini las añade al principio
    texto_final = respuesta.text.strip()
    if texto_final.startswith("```markdown"):
        texto_final = texto_final[11:]
    if texto_final.startswith("```"):
        texto_final = texto_final[3:]
    if texto_final.endswith("```"):
        texto_final = texto_final[:-3]

    with open(ruta_salida, "w", encoding="utf-8") as f:
        f.write(texto_final.strip() + "\n")

    print(f"Publicado en Quartz: {ruta_salida}")
