from flask import Flask, render_template, request
from funciones_paises import (
    obtener_datos_paises, buscar_pais, filtrar_por_continente,
    filtrar_por_poblacion, filtrar_por_superficie,
    ordenar_paises, pais_mayor_poblacion,
    pais_menor_poblacion, promedio_poblacion,
    promedio_superficie, cantidad_por_continente
)

app = Flask(__name__)

paises = obtener_datos_paises()

@app.route("/", methods=["GET", "POST"])
def index():
    resultados = paises
    stats = None

    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()
        continente = request.form.get("continente", "")
        min_p = request.form.get("min_p", "")
        max_p = request.form.get("max_p", "")
        min_s = request.form.get("min_s", "")
        max_s = request.form.get("max_s", "")
        orden = request.form.get("orden", "")
        desc = request.form.get("desc", "") == "on"

        if nombre:
            resultados = buscar_pais(resultados, nombre)
        if continente:
            resultados = filtrar_por_continente(resultados, continente)
        if min_p and max_p:
            resultados = filtrar_por_poblacion(resultados, int(min_p), int(max_p))
        if min_s and max_s:
            resultados = filtrar_por_superficie(resultados, float(min_s), float(max_s))
        if orden:
            resultados = ordenar_paises(resultados, orden, desc)

        # Calcular estadísticas si se piden
        if "estadisticas" in request.form:
            stats = {
                "mayor_pob": pais_mayor_poblacion(resultados),
                "menor_pob": pais_menor_poblacion(resultados),
                "prom_pob": round(promedio_poblacion(resultados), 2),
                "prom_sup": round(promedio_superficie(resultados), 2),
                "por_cont": cantidad_por_continente(resultados),
            }

    continentes = sorted({p["continente"] for p in paises if p["continente"]})
    return render_template("index.html", paises=resultados, continentes=continentes, stats=stats)

if __name__ == "__main__":
    app.run(debug=True)
