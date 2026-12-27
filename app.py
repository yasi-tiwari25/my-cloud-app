from flask import Flask, request, render_template_string
import os

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    greeting = ""

    if request.method == "POST":
        name = request.form["name"]
        greeting = "Hello, " + name + "!"

    return render_template_string("""
        <html>
        <head>
            <title>My Cloud App</title>
        </head>
        <body>
            <h1>Welcome to My Cloud App</h1>

            <form method="POST">
                <label>Enter your name:</label>
                <input type="text" name="name" required>
                <button type="submit">Submit</button>
            </form>

            <h2>{{ greeting }}</h2>
        </body>
        </html>
    """, greeting=greeting)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))