import requests

# --- CARGA DE DATOS DESDE LA API ---
def obtener_datos_paises():
    url = "https://restcountries.com/v3.1/all?fields=name,population,area,region"
    try:
        response = requests.get(url, headers={"User-Agent": "python-requests/2.31.0"}, timeout=10)
        response.raise_for_status()
        datos = response.json()

        paises = []
        for p in datos:
            nombre = p.get("name", {}).get("common", "Desconocido")
            poblacion = p.get("population", 0)
            superficie = p.get("area", 0)
            continente = p.get("region", "Desconocido")
            paises.append({
                "nombre": nombre,
                "poblacion": poblacion,
                "superficie": superficie,
                "continente": continente
            })
        return paises

    except requests.RequestException as e:
        print(f"Error al obtener datos: {e}")
        return []

# --- FUNCIONES DE FILTRADO Y BÚSQUEDA ---
def buscar_pais(paises, nombre):
    return [p for p in paises if nombre.lower() in p["nombre"].lower()]

def filtrar_por_continente(paises, continente):
    mapa = {
        "américa": "Americas",
        "américa del norte": "Americas",
        "américa del sur": "Americas",
        "norteamérica": "Americas",
        "sudamérica": "Americas",
        "europa": "Europe",
        "áfrica": "Africa",
        "africa": "Africa",
        "asia": "Asia",
        "oceania": "Oceania",
        "antártida": "Antarctic",
        "antartida": "Antarctic"
    }
    cont_api = mapa.get(continente.lower(), continente)
    return [p for p in paises if p["continente"].lower() == cont_api.lower()]

def filtrar_por_poblacion(paises, min_pob, max_pob):
    return [p for p in paises if min_pob <= p["poblacion"] <= max_pob]

def filtrar_por_superficie(paises, min_sup, max_sup):
    return [p for p in paises if min_sup <= p["superficie"] <= max_sup]

# --- ORDENAMIENTOS ---
def ordenar_paises(paises, clave, descendente=False):
    return sorted(paises, key=lambda x: x[clave], reverse=descendente)

# --- ESTADÍSTICAS ---
def pais_mayor_poblacion(paises):
    return max(paises, key=lambda x: x["poblacion"])

def pais_menor_poblacion(paises):
    return min(paises, key=lambda x: x["poblacion"])

def promedio_poblacion(paises):
    return sum(p["poblacion"] for p in paises) / len(paises)

def promedio_superficie(paises):
    return sum(p["superficie"] for p in paises) / len(paises)

def cantidad_por_continente(paises):
    conteo = {}
    for p in paises:
        cont = p["continente"]
        conteo[cont] = conteo.get(cont, 0) + 1
    return conteo
