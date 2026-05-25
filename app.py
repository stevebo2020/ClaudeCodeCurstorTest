from flask import Flask, render_template, request

app = Flask(__name__)

# In-memory counter (resets when you restart the server)
click_count = 0


@app.route("/", methods=["GET", "POST"])
def home():
    global click_count

    name = ""
    if request.method == "POST":
        action = request.form.get("action")
        if action == "greet":
            name = request.form.get("name", "").strip()
        elif action == "count":
            click_count += 1

    return render_template(
        "index.html",
        name=name,
        click_count=click_count,
    )


if __name__ == "__main__":
    app.run(debug=True, port=5000)
