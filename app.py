from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/sobre")
def sobre():
    return render_template("sobre.html")


@app.route("/produto/<int:id>") #se estiver se o int id ele manda um erro que esqueceu o argumento
def produto(id):
    return render_template("produto.html")

@app.route("/categoria/<nome>")
def categoria(nome):
    return render_template("categoria.html")

if __name__ == "__main__":
    app.run(debug=True)