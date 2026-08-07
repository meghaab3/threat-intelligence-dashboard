from flask import Flask, render_template, Response,request,redirect,session
import sqlite3
import csv
import io

app = Flask(__name__)
app.secret_key = "megha_super_secret_key"
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        if request.form["password"] == "cyber123":

            session["logged_in"] = True

            return redirect("/")

    return render_template("login.html")


@app.route("/")
def home():
    if not session.get("logged_in"):
        return redirect("/login")
    connection = sqlite3.connect("database/attacks.db")
    cursor = connection.cursor()

    # Total attacks
    cursor.execute("SELECT COUNT(*) FROM attacks")
    total_attacks = cursor.fetchone()[0]
    if total_attacks < 5:
       threat_level = "🟢 Low"

    elif total_attacks < 15:
       threat_level = "🟡 Medium"

    else:
       threat_level = "🔴 High"
    # Most common username
    cursor.execute("""
    SELECT username, COUNT(*)
    FROM attacks
    GROUP BY username
    ORDER BY COUNT(*) DESC
    LIMIT 1
    """)
    top_username = cursor.fetchone()

    # Most common password
    cursor.execute("""
    SELECT password, COUNT(*)
    FROM attacks
    GROUP BY password
    ORDER BY COUNT(*) DESC
    LIMIT 1
    """)
    top_password = cursor.fetchone()
    # Top IP
    cursor.execute("""
    SELECT ip_address, COUNT(*)
    FROM attacks
    GROUP BY ip_address
    ORDER BY COUNT(*) DESC
    LIMIT 1
    """)
    top_ip = cursor.fetchone()

    # Latest attacks
    cursor.execute("""
    SELECT timestamp, ip_address, username, password
    FROM attacks
    ORDER BY id DESC
    LIMIT 5
    """)
    latest_attacks = cursor.fetchall()

    connection.close()
    return render_template(
    "index.html",
    total_attacks=total_attacks,
    top_ip=top_ip[0],
    attack_count=top_ip[1],
    top_username=top_username[0],
    top_password=top_password[0],
    threat_level=threat_level,
    latest_attacks=latest_attacks,
    chart_total=total_attacks,
    chart_top=top_ip[1],
)
@app.route("/download")

def download_csv():

    connection = sqlite3.connect("database/attacks.db")
    cursor = connection.cursor()

    cursor.execute("""
    SELECT timestamp, ip_address, username, password
    FROM attacks
    ORDER BY id DESC
    """)

    attacks = cursor.fetchall()

    connection.close()

    output = io.StringIO()

    writer = csv.writer(output)

    writer.writerow([
        "Timestamp",
        "IP Address",
        "Username",
        "Password"
    ])

    writer.writerows(attacks)

    return Response(
        output.getvalue(),
        mimetype="text/csv",
        headers={
            "Content-Disposition":
            "attachment; filename=attack_logs.csv"
        }
    )
@app.route("/logout")
def logout():

    session.clear()

    return redirect("/login")


if __name__ == "__main__":
    app.run(debug=True)
