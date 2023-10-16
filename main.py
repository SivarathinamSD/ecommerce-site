from flask import Flask, render_template

app = Flask(__name__)
@app.route("/")
def base():
    return render_template("index.html")

@app.route("/home")
def home_page():
    return render_template('home.html')

@app.route("/market")
def market():
    return render_template('market.html', item_name= [{'id' :1, 'name':'Mobile', 'barcode':'21256473','price':50000},
                                                     {'id' :2, 'name':'Table', 'barcode':'21258997','price':70000},
                                                     {'id' :3, 'name':'Earphone', 'barcode':'21245421','price':2500}])
@app.route("/login")
def login():
    return render_template("login.html")

if __name__ == "__main__":
    app.run(debug = True)