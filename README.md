# Análisis de comentarios de la PlayStore con Naive Bayes

This boilerplate is designed to kickstart data science projects by providing a basic setup for database connections, data processing, and machine learning model development. It includes a structured folder organization for your datasets and a set of pre-defined Python packages necessary for most data science tasks.

## 📘 Descripción

Este proyecto consiste en un sistema de análisis de sentimiento aplicado a reseñas de aplicaciones móviles, pensado para simular el trabajo de un revisor de reseñas como los que se utilizan en plataformas tipo Google Play o App Store.

El sistema recibe únicamente el texto de la reseña, analiza su contenido y determina si el sentimiento expresado es positivo o negativo, omitiendo cualquier información adicional como el nombre de la aplicación a la hora de predecir, pero manteniéndola para mostrar resultados comprensibles al usuario.


## 🎯 Objetivos

* Analizar reseñas de aplicaciones escritas en lenguaje natural

* Clasificar el sentimiento como positivo o negativo

* Utilizar modelos adecuados para procesamiento de texto

* Implementar un flujo claro: datos → modelo → predicción → visualización

* Mantener el sistema fácilmente reutilizable (modelo serializado)


## 🧪 Metodología

1. Preparación de datos

    * Uso de un dataset con reseñas de aplicaciones

        * Columna principal: `review`

        * Variable objetivo: `polarity`

2. Separación del dataset

    * 80% entrenamiento

    * 20% test

3. Vectorización del texto

    * Conversión del texto a valores numéricos mediante técnicas de frecuencia

4. Entrenamiento del modelo

    * Uso de un clasificador probabilístico adecuado para texto

5. Evaluación y guardado

    * El modelo final se guarda en un archivo `.pkl`

6. Predicción sobre nuevas reseñas

    * El sistema recibe texto nuevo y devuelve el sentimiento

## 📚 Explicación teórica

### ¿Por qué análisis de sentimiento?

El lenguaje natural contiene señales claras de emociones como satisfacción, enfado o frustración. Detectarlas automáticamente permite convertir texto subjetivo en información cuantificable.

### ¿Por qué Multinomial Naive Bayes?

* Funciona especialmente bien con datos de texto

* Está diseñado para trabajar con frecuencias de palabras

* Es eficiente y rápido incluso con grandes volúmenes de datos

* Es un estándar clásico en clasificación de texto

El modelo no entiende palabras como humanos, sino patrones estadísticos en la aparición de términos.

## 🧠 Tecnologías Utilizadas

* Python 🐍

* NumPy

* Scikit-learn

* Pickle (serialización del modelo)

* Jupyter Notebook (exploración y pruebas)


👤 Autor Bryan Jumbo Torres 📍 Mallorca, España 💻 Proyecto académico / profesional de Machine Learning