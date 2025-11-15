import json
import os
from dotenv import load_dotenv
from pathlib import Path
from openai import OpenAI

# ============================================
# Cargar API Key
# ============================================
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise SystemExit("ERROR: No se encontró OPENAI_API_KEY en .env")

client = OpenAI(api_key=api_key)

# ============================================
# Cargar productos
# ============================================
BASE_DIR = Path(__file__).parent
PRODUCTS_PATH = BASE_DIR.parent / "productos.json"

try:
    with open(PRODUCTS_PATH, "r", encoding="utf-8") as f:
        productos = json.load(f)
except Exception as e:
    raise SystemExit(f"Error al cargar productos.json: {e}")


# ============================================
# Devolver listado completo
# ============================================
def obtener_todos_los_productos():
    detalles = []
    for p in productos:
        detalles.append(
            f"• {p['nombre']} — S/ {p['precio']} (Stock: {p['stock']})"
        )
    return "\n".join(detalles)


# ============================================
# Buscar productos por texto
# ============================================
def buscar_producto_en_texto(texto):
    texto = texto.lower()
    resultados = []

    for p in productos:
        nombre = p["nombre"].lower()
        categoria = p["categoria"].lower()
        tokens = nombre.split()

        if (
            nombre in texto
            or categoria in texto
            or any(t in texto for t in tokens)
        ):
            resultados.append(p)

    return resultados


# ============================================
# Construcción del contexto
# ============================================
def construir_contexto(productos):
    if not productos:
        return "No se encontró producto relacionado."

    detalles = []
    for p in productos:
        detalles.append(
            f"• {p['nombre']} — Precio S/ {p['precio']} — Stock: {p['stock']}\nDescripción: {p['descripcion']}"
        )
    return "\n".join(detalles)


# ============================================
# Memoria del chat
# ============================================
conversation_history = []


# ============================================
# Lógica principal del modelo
# ============================================
def preguntar_a_modelo(pregunta, contexto):

    pregunta_lower = pregunta.lower()

    # INTENCIÓN: mostrar catálogo completo
    if any(frase in pregunta_lower for frase in [
        "que productos tienes", "qué productos tienes",
        "que vendes", "qué vendes",
        "catalogo", "catálogo",
        "muestrame todo", "mostrar productos",
        "lista de productos", "ver productos"
    ]):
        lista = obtener_todos_los_productos()
        return f"📦 Aquí tienes todos los productos disponibles:\n\n{lista}"

    # Historial
    conversation_history.append({"role": "user", "content": pregunta})

    system_prompt = """
Eres un asistente de ventas experto. Ayudas al cliente a encontrar el mejor producto.
"""

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "assistant", "content": f"Catálogo detectado:\n{contexto}"},
    ] + conversation_history

    try:
        respuesta = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=messages
        )
        bot_reply = respuesta.choices[0].message.content
        conversation_history.append({"role": "assistant", "content": bot_reply})
        return bot_reply

    except Exception as e:
        return f"Error al consultar la API: {e}"
