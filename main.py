from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from bigquery_client import (
    client,
    get_todos,
    get_resumen,
    por_departamento,
    top_ciudades,
    filtrar
)

app = FastAPI(
    title="SafeRoad Analytics API",
    description="API conectada a BigQuery para análisis de siniestralidad vial",
    version="1.0"
)


# ======================================
# CORS
# ======================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


# ======================================
# ESTADO API
# ======================================

@app.get("/")
def root():

    return {

        "estado":"activo",

        "proyecto":client.project,

        "mensaje":"SafeRoad Analytics funcionando"

    }


# ======================================
# TODOS LOS REGISTROS
# ======================================

@app.get("/sectores")
def sectores():

    return get_todos()


# ======================================
# KPIs
# ======================================

@app.get("/resumen")
def resumen():

    return get_resumen()


# ======================================
# GRÁFICO:
# Fallecidos por departamento
# ======================================

@app.get("/departamentos")
def departamentos():

    return por_departamento()


# ======================================
# GRÁFICO:
# Top ciudades
# ======================================

@app.get("/top-ciudades")
def ciudades():

    return top_ciudades()


# ======================================
# FILTROS
# ======================================

@app.get("/filtrar")
def filtro(

    departamento:str="",
    municipio:str="",
    muertes:int=0

):

    return filtrar(

        departamento,
        municipio,
        muertes

    )