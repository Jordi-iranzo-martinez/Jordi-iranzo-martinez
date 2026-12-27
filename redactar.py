import os
import glob
import time
from google import genai

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

archivos = glob.glob("content/Notes/**/*.md", recursive=True)

procesados = 0
LIMITE_POR_EJECUCION = 12  # Procesa 12 notas por tanda para no superar el límite gratuito

for ruta in archivos:
    if procesados >= LIMITE_POR_EJECUCION:
        break

    with open(ruta, "r", encoding="utf-8") as f:
        contenido = f.read()

    # Si ya fue redactado por Gemini antes, lo salta
    if "optimizado: true" in contenido:
        continue

    nombre_archivo = os.path.basename(ruta)
    titulo_limpio = nombre_archivo.replace(".md", "").replace("-", " ")
    ruta_normalizada = ruta.replace("\\", "/")

    # Detectar idioma según la carpeta del proyecto
    if "/Just One " in ruta_normalizada:
        idioma_instruccion = "Write in clear, natural, encyclopedic English (UK/International standard)."
        nota_base = f"Encyclopedic article about: {titulo_limpio}"
    elif "/Consulta Natura/" in ruta_normalizada or "/Memorias Hispanas/" in ruta_normalizada:
        idioma_instruccion = "Escribe en español de España, con un estilo claro, divulgativo y riguroso."
        nota_base = f"Artículo enciclopédico sobre: {titulo_limpio}"
    else:
        idioma_instruccion = "Detect the language of the title and original notes (English or Spanish) and write the ENTIRE article in that exact same language (Spanish from Spain if Spanish)."
        nota_base = f"Encyclopedic entry / Ficha enciclopédica: {titulo_limpio}"

    notas_entrada = contenido.strip() if contenido.strip() else nota_base

    prompt = f"""
    Act as an expert writer and researcher. 
    Take these Obsidian notes and develop the topic as thoroughly and extensively as you possibly can, writing a rich, complete, and well-structured article with all relevant information, context, and details.

    TITLE: {titulo_limpio}
    NOTES:
    {notas_entrada}

    RULES:
    - {idioma_instruccion}
    - Start OBLIGATORILY with this exact YAML header for Quartz (without ```yaml code blocks):
---
title: "{titulo_limpio}"
description: "Short meta description (max 150 characters) in the article's language"
optimizado: true
---
    - Use ONLY `####` for all section headings throughout the text (do not use `#`, `##`, or `###`).
    - Develop every idea in depth with clear paragraphs and helpful lists, without adding empty filler.
    """

    try:
        respuesta = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
        )

        texto_final = respuesta.text.strip()
        if texto_final.startswith("```markdown"):
            texto_final = texto_final[11:]
        if texto_final.startswith("```"):
            texto_final = texto_final[3:]
        if texto_final.endswith("```"):
            texto_final = texto_final[:-3]

        with open(ruta, "w", encoding="utf-8") as f:
            f.write(texto_final.strip() + "\n")

        print(f"[{procesados + 1}/{LIMITE_POR_EJECUCION}] Redactado: {ruta}")
        procesados += 1
        time.sleep(6)

    except Exception as e:
        print(f"Error en {ruta}: {e}")
        time.sleep(15)
