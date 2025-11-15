from flask import Flask, render_template, request
import pandas as pd

app = Flask(__name__)

# ====================================
# 1. Dataset simple del recomendador
# ====================================
data = {
    "usuario": ["Luis", "Luis", "Ana", "Ana", "Carla"],
    "producto": ["Laptop", "Mouse", "Laptop", "Audífonos", "Mouse"]
}

df = pd.DataFrame(data)
df["usuario"] = df["usuario"].str.lower()   # estandarizar


# ====================================
# 2. Función recomendadora
# ====================================
def recomendar(usuario):
    productos_usuario = df[df["usuario"] == usuario]["producto"].unique()
    otros = df[df["usuario"] != usuario]

    recomendados = otros[~otros["producto"].isin(productos_usuario)]["producto"].unique()

    if len(recomendados) == 0:
        return ["No hay recomendaciones disponibles."]
    
    return recomendados


# ====================================
# 3. Rutas Flask
# ====================================
@app.route("/", methods=["GET", "POST"])
def index():

    usuarios = df["usuario"].unique()
    recomendaciones = []
    usuario_actual = None

    if request.method == "POST":
        usuario_actual = request.form.get("usuario", "").strip().lower()
        recomendaciones = recomendar(usuario_actual)

    return render_template(
        "index.html", 
        usuarios=usuarios, 
        recomendaciones=recomendaciones, 
        usuario_actual=usuario_actual
    )


# ====================================
# 4. Ejecutar servidor Flask
# ====================================
if __name__ == "__main__":
    app.run(debug=True)
