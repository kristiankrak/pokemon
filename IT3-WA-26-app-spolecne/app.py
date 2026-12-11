from flask import Flask, render_template , session, redirect , url_for, abort
from auth import auth_bp
from data_uzivatele import uzivatele
app = Flask(__name__)
from db.db import init_db, close_db

#Registrace Blue Prints
app.register_blueprint(auth_bp)

app.secret_key = "pokemon-tajny-klic-2026"
@app.route("/")
def index():
    return render_template("index.html")
@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/admin")
def admin():
    if session.get("uzivatel.id") is None:
        return redirect(url_for("auth.login"))

    if session.get("uzivatel.role") != "admin":
        abort(403)
    return render_template("admin.html",uzivatele=uzivatele)

@app.cli.command('initdb')
def initdb():
    init_db()
    print("Databaze pokeapp")



if __name__ == "__main__":
    app.run(debug=True)