from flask import Flask

app = Flask(__name__)

@app.route("/")
def saludo_ingles():
    return "Hello World"

@app.route("/espanol/")
@app.route("/espanol/<nombre>")
def saludo_espanol(nombre="Andres"):
    return f"Hola Mundo {nombre}"

@app.route("/frances/<nombre>")
def saludo_frances(nombre="Andres"):
    return f"Bonjour le Monde {nombre}"

@app.route("/aleman/<nombre>")
def saludo_aleman(nombre="Andres"):
    return f"Hallo Welt {nombre}"

@app.route("/italiano/<nombre>")
def saludo_italiano(nombre="Andres"):
    return f"Ciao Mondo {nombre}"

if __name__ == "__main__":
    app.run(debug=True,host='0.0.0.0',port=53)