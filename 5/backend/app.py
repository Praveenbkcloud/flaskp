from flask import Flask, request, render_template

app = Flask(__name__)


@app.route("/")
def index():
    return (
        "<h1>Flask Backend (Assignment 5)</h1>"
        "<p>This server handles form submissions at <code>/submit</code>.</p>"
        "<p>Open the student form at "
        "<a href='http://localhost:3000'>http://localhost:3000</a>.</p>"
    )


@app.route("/health")
def health():
    return {"status": "ok"}


@app.route("/submit", methods=["POST"])
def submit():
    try:
        name = request.form["name"]
        email = request.form["email"]

        return render_template("success.html", name=name, email=email)

    except Exception as e:
        return render_template("error.html", error=str(e)), 400


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
