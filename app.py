from flask import Flask, render_template, request
from datetime import datetime, timedelta

app = Flask(__name__)

def calcular_monto_y_minutos(hora_entrada, hora_salida):
    hoy = datetime.today().date()
    entrada_dt = datetime.strptime(f"{hoy} {hora_entrada}", "%Y-%m-%d %H:%M")
    salida_dt = datetime.strptime(f"{hoy} {hora_salida}", "%Y-%m-%d %H:%M")

    if salida_dt < entrada_dt:
        salida_dt += timedelta(days=1)

    minutos = int((salida_dt - entrada_dt).total_seconds() // 60)
    monto = 500 if minutos <= 15 else 500 + (minutos - 15) * 24
    return minutos, round(monto / 10) * 10

@app.route("/", methods=["GET", "POST"])
def index():
    minutos = monto = None
    if request.method == "POST":
        entrada = request.form["entrada"]
        salida = request.form["salida"]
        minutos, monto = calcular_monto_y_minutos(entrada, salida)
    return render_template("index.html", minutos=minutos, monto=monto)

if __name__ == "__main__":
    app.run(debug=True)