from fastapi import FastAPI

app = FastAPI()

# Endpoint principal
@app.get("/")
def read_root():
    return {"message": "Hola mundo desde FastAPI!"}

# Endpoint adicional
@app.get("/saludo")
def saludo():
    return {"mensaje": "Este es un endpoint adicional!"}