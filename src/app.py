import pickle
import numpy as np
import json
import os

# CARGAR EL MODELO =====
with open("models/modelo_final.pkl", "rb") as archivo:
    modelo = pickle.load(archivo)

print("Modelo cargado.")

columnas = [
    "package_name",	"review"
]


# EJEMPLOS DE ENTRADA LEGIBLE =====
ejemplos = [
    {
        "package_name": "com.instagram.android",
        "review": "The app crashes every time I try to upload a story. Totally unusable."
    },
    {
        "package_name": "com.whatsapp",
        "review": "Works perfectly. Messages are fast and the interface is very clean."
    },
    {
        "package_name": "com.spotify.music",
        "review": "Too many ads lately, and offline mode sometimes doesn't work."
    }
]

# PREDICCIÓN =====
reviews = [e["review"] for e in ejemplos]

predicciones = modelo.predict(reviews)

# MOSTRAR RESULTADOS
for i, pred in enumerate(predicciones):
    estado = "🟢 Positivo" if pred == 1 else "🔴 Negativo" ## Se entiende mejor en el print con colores pero puedes quitarlo

    print(f"App: {ejemplos[i]['package_name']}")
    print(f"Reseña: \"{ejemplos[i]['review']}\"")
    print(f"Sentimiento: {estado}")
    print("-" * 50)