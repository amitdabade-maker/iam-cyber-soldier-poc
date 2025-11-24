from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route("/")
def index():
    # You can keep index as a simple landing page or redirect
    return render_template("index.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/courses")
def courses():
    return render_template("courses.html")

@app.route("/webinar", methods=["GET", "POST"])
def webinar():
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        phone = request.form.get("phone")
        city = request.form.get("city")
        interest = request.form.get("interest")

        # POC: print to console
        print("New registration:", name, email, phone, city, interest)

        return redirect(url_for("thank_you"))

    return render_template("webinar.html")

@app.route("/thank-you")
def thank_you():
    return render_template("thank_you.html")

if __name__ == "__main__":
    app.run(debug=True)
