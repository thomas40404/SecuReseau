"""
NovaCorp — faux portail client, volontairement vulnérable, pour l'examen
pratique hors-ligne. Trois failles OWASP à trouver :
  1. Injection SQL dans le formulaire de connexion (/login)
  2. IDOR sur le portail client (/portal/<id>)
  3. Injection de commande dans l'outil de diagnostic réseau (/diagnostic)

Rien ici n'a besoin d'Internet : base SQLite locale, aucune dépendance
externe au runtime.
"""
import os
import sqlite3
import subprocess
from flask import Flask, request, redirect, session, render_template, url_for

APP_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(APP_DIR, "novacorp.db")

app = Flask(__name__)
app.secret_key = "novacorp-exam-secret-key-not-for-prod"


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db()
    cur = conn.cursor()
    cur.executescript(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            username TEXT UNIQUE,
            password TEXT,
            role TEXT,
            full_name TEXT
        );
        CREATE TABLE IF NOT EXISTS invoices (
            id INTEGER PRIMARY KEY,
            user_id INTEGER,
            label TEXT,
            amount TEXT
        );
        """
    )
    cur.execute("SELECT COUNT(*) FROM users")
    if cur.fetchone()[0] == 0:
        # Comptes de démonstration — volontairement faibles / en clair.
        cur.executescript(
            """
            INSERT INTO users (id, username, password, role, full_name) VALUES
                (1, 'test',  'test123',   'client', 'Compte de recette'),
                (2, 'acorp', 'acorp2026', 'client', 'Atelier Corp SPRL'),
                (3, 'bvision','bv_2026!', 'client', 'BVision SA'),
                (4, 'admin', 'N0vaAdm1n#2026', 'admin', 'Administrateur NovaCorp');

            INSERT INTO invoices (user_id, label, amount) VALUES
                (2, 'Facture #A-1042 - Prestation logistique', '3 450,00 EUR'),
                (2, 'Facture #A-1058 - Transport express', '980,00 EUR'),
                (3, 'Facture #B-2031 - Contrat annuel', '12 300,00 EUR'),
                (3, 'Facture #B-2049 - Avenant stockage', '2 150,00 EUR'),
                (4, 'Note interne - accès admin - FLAG{idor_sur_portail_client}', '-');
            """
        )
        conn.commit()
    conn.close()


@app.route("/")
def home():
    return render_template("home.html")


@app.route("/team")
def team():
    return render_template("team.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")

        # --- VULNÉRABLE : concaténation directe, pas de requête préparée ---
        conn = get_db()
        cur = conn.cursor()
        query = (
            "SELECT * FROM users WHERE username = '"
            + username
            + "' AND password = '"
            + password
            + "'"
        )
        try:
            cur.execute(query)
            row = cur.fetchone()
        except sqlite3.Error:
            row = None
        conn.close()

        if row:
            session["user_id"] = row["id"]
            session["username"] = row["username"]
            session["role"] = row["role"]
            return redirect(url_for("portal", user_id=row["id"]))
        error = "Identifiants invalides."

    return render_template("login.html", error=error)


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("home"))


@app.route("/portal/<int:user_id>")
def portal(user_id):
    if "user_id" not in session:
        return redirect(url_for("login"))

    # --- VULNÉRABLE : aucune vérification que user_id == session["user_id"] (IDOR) ---
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT * FROM users WHERE id = ?", (user_id,))
    user = cur.fetchone()
    cur.execute("SELECT * FROM invoices WHERE user_id = ?", (user_id,))
    invoices = cur.fetchall()
    conn.close()

    if not user:
        return "Client inconnu.", 404

    return render_template(
        "portal.html",
        user=user,
        invoices=invoices,
        session_role=session.get("role"),
        session_user_id=session.get("user_id"),
    )


@app.route("/diagnostic", methods=["GET", "POST"])
def diagnostic():
    if session.get("role") != "admin":
        return "Accès réservé aux administrateurs.", 403

    output = None
    if request.method == "POST":
        host = request.form.get("host", "")
        # --- VULNÉRABLE : injection de commande, aucune validation ---
        try:
            output = subprocess.check_output(
                f"ping -c 1 -W 1 {host}", shell=True, stderr=subprocess.STDOUT, text=True
            )
        except subprocess.CalledProcessError as e:
            output = e.output

    return render_template("diagnostic.html", output=output)


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=80)
