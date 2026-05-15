import os
from google.cloud import bigquery

os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "credenciales.json"

client = bigquery.Client()

PROJECT = client.project
DATASET = "SINIESTRALIDAD_VIAL"
TABLE = "SECTORES_CRITICOS"

TABLA = f"`{PROJECT}.{DATASET}.{TABLE}`"


# =============================
# TODOS LOS REGISTROS
# =============================

def get_todos():

    query=f"""
    SELECT *
    FROM {TABLA}
    """

    rows=client.query(query)

    return [dict(r) for r in rows]


# =============================
# KPIs
# =============================

def get_resumen():

    query=f"""

    SELECT

    COUNT(*) total_sectores,

    SUM(Fallecidos) total_fallecidos,

    COUNT(DISTINCT Municipio) municipios,

    COUNT(DISTINCT ENTIDAD) entidades

    FROM {TABLA}

    """

    rows=list(client.query(query))

    return dict(rows[0])


# =============================
# FALLECIDOS POR DEPARTAMENTO
# =============================

def por_departamento():

    query=f"""

    SELECT

    Departamento,

    SUM(Fallecidos) total

    FROM {TABLA}

    GROUP BY Departamento

    ORDER BY total DESC

    """

    rows=client.query(query)

    return [dict(r) for r in rows]


# =============================
# TOP CIUDADES
# =============================

def top_ciudades():

    query=f"""

    SELECT

    Municipio ciudad,

    COUNT(*) total

    FROM {TABLA}

    GROUP BY ciudad

    ORDER BY total DESC

    LIMIT 10

    """

    rows=client.query(query)

    return [dict(r) for r in rows]


# =============================
# FILTROS
# =============================

def filtrar(departamento="",municipio="",muertes=""):

    condiciones=[]

    if departamento:

        condiciones.append(
        f"LOWER(Departamento)=LOWER('{departamento}')"
        )


    if municipio:

        condiciones.append(
        f"LOWER(Municipio) LIKE LOWER('%{municipio}%')"
        )


    if muertes:

        condiciones.append(
        f"Fallecidos>={muertes}"
        )


    where=""

    if condiciones:

        where="WHERE "+" AND ".join(condiciones)


    query=f"""

    SELECT *

    FROM {TABLA}

    {where}

    """

    rows=client.query(query)

    return [dict(r) for r in rows]