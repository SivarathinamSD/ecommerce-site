from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home_page():
    return render_template('index.html')

@app.route("/menu")
def menu():
    return "<h1> Vikram </h1>"

if __name__ == "__main__":
    app.run(debug = True)