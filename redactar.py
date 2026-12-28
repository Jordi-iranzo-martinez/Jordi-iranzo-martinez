import os
import re
import glob
import time
import subprocess
from google import genai

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

archivos = glob.glob("content/Notes/**/*.md", recursive=True)

procesados = 0
LIMITE_POR_EJECUCION = 65  # Tope máximo gratuito (65/hora)

def guardar_progreso_git(contador):
    try:
        subprocess.run(["git", "config", "--local", "user.email", "action@github.com"], check=True)
        subprocess.run(["git", "config", "--local", "user.name", "GitHub Action"], check=True)
        subprocess.run(["git", "add", "content/Notes/"], check=True)
        subprocess.run(["git", "commit", "-m", f"Auto-guardado lote ({contador} notas redactadas) [skip ci]"], check=False)
        subprocess.run(["git", "push"], check=False)
    except Exception as e:
        print(f"Aviso al guardar progreso: {e}")

def extraer_videos(texto):
    patrones = [
        r'<iframe.*?</iframe>',
        r'<video.*?</video>',
        r'!\[\[.*?\.(?:mp4|webm|mov|mkv)\]\]',
        r'!\[.*?\]\(https?://(?:www\.)?(?:youtube\.com|youtu\.be|vimeo\.com)[^\)]+\)',
        r'https?://(?:www\.)?(?:youtube\.com/watch\?v=|youtu\.be/|vimeo\.com/)[^\s\)]+'
    ]
    encontrados = []
    texto_sin_videos = texto
    for p in patrones:
        coincidencias = re.findall(p, texto_sin_videos, flags=re.IGNORECASE | re.DOTALL)
        encontrados.extend(coincidencias)
        texto_sin_videos = re.sub(p, '', texto_sin_videos, flags=re.IGNORECASE | re.DOTALL)
    return encontrados, texto_sin_videos

for ruta in archivos:
    if procesados >= LIMITE_POR_EJECUCION:
        break

    with open(ruta, "r", encoding="utf-8") as f:
        contenido = f.read()

    # Si ya fue redactado por Gemini antes, lo salta
    if "optimizado: true" in contenido:
        continue

    videos, texto_limpio = extraer_videos(contenido)
    
    # Quita el bloque YAML inicial (si existe) para analizar solo el cuerpo del texto
    texto_sin_yaml = re.sub(r'^---.*?---', '', texto_limpio, flags=re.DOTALL).strip()

    esta_vacio = len(texto_sin_yaml) < 60
    tiene_solo_videos = len(videos) > 0 and len(texto_sin_yaml) < 250
    no_tiene_titulos = not bool(re.search(r'^\s*#{1,6}\s+', texto_sin_yaml, flags=re.MULTILINE))

    # PROTECCIÓN: Solo actúa si está vacío, tiene solo vídeos o NO tiene ningún título (#)
    if not (esta_vacio or tiene_solo_videos or no_tiene_titulos):
        continue

    nombre_archivo = os.path.basename(ruta)
    titulo_limpio = nombre_archivo.replace(".md", "").replace("-", " ").replace('"', "'")
    ruta_normalizada = ruta.replace("\\", "/")

    if "/Just One " in ruta_normalizada:
        idioma_instruccion = "Write in clear, natural, encyclopedic English (UK/International standard)."
        nota_base = f"Encyclopedic article about: {titulo_limpio}"
    elif "/Consulta Natura/" in ruta_normalizada or "/Memorias Hispanas/" in ruta_normalizada:
        idioma_instruccion = "Escribe en español de España, con un estilo claro, divulgativo y riguroso."
        nota_base = f"Artículo enciclopédico sobre: {titulo_limpio}"
    else:
        idioma_instruccion = "Detect the language of the title and original notes (English or Spanish) and write the ENTIRE article in that exact same language (Spanish from Spain if Spanish)."
        nota_base = f"Encyclopedic entry / Ficha enciclopédica: {titulo_limpio}"

    notas_entrada = texto_sin_yaml if texto_sin_yaml else nota_base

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
    - Do NOT use double quotes (") inside the title or description values in the YAML header (use single quotes ' if needed).
    - Use ONLY `####` for all section headings throughout the text (do not use `#`, `##`, or `###`).
    - Write strictly in PLAIN TEXT paragraphs: do NOT use bold (**), italics (* or _), bullet points, numbered lists, blockquotes (>), tables, or any other Markdown formatting.
    - Develop every idea in depth with clear, flowing paragraphs, without adding empty filler.
    """

    for intento in range(3):
        try:
            respuesta = client.models.generate_content(
                model="gemini-4-hydrogen",
                contents=prompt,
            )

            texto_final = respuesta.text.strip()
            if texto_final.startswith("```markdown"):
                texto_final = texto_final[11:]
            if texto_final.startswith("```"):
                texto_final = texto_final[3:]
            if texto_final.endswith("```"):
                texto_final = texto_final[:-3]

            # Limpieza extra por si se escapa algún asterisco de negrita/cursiva
            texto_final = texto_final.replace("**", "").strip()

            # Si había vídeos en el archivo original, los vuelve a colocar arriba intactos
            if videos:
                bloque_videos = "\n\n" + "\n\n".join(videos) + "\n\n"
                if texto_final.startswith("---"):
                    partes = texto_final.split("---", 2)
                    if len(partes) == 3:
                        texto_final = f"---{partes[1]}---{bloque_videos}{partes[2].lstrip()}"
                    else:
                        texto_final = bloque_videos + texto_final
                else:
                    texto_final = bloque_videos + texto_final

            with open(ruta, "w", encoding="utf-8") as f:
                f.write(texto_final + "\n")

            procesados += 1
            print(f"[{procesados}/{LIMITE_POR_EJECUCION}] Redactado (vídeos conservados: {len(videos)}): {ruta}")

            if procesados % 15 == 0:
                guardar_progreso_git(procesados)

            time.sleep(4.2)
            break

        except Exception as e:
            print(f"Límite o error en {ruta} (intento {intento + 1}/3): {e}")
            time.sleep(30)

# Guarda las notas restantes al terminar si no fueron múltiplo de 15
if procesados > 0 and procesados % 15 != 0:
    guardar_progreso_git(procesados)
