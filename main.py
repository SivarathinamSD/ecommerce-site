from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home_page():
    return render_template('index.html', item_name= [{'id' :1, 'name':'Mobile', 'barcode':'21256473','price':50000},
                                                     {'id' :2, 'name':'Table', 'barcode':'21258997','price':70000},
                                                     {'id' :3, 'name':'Earphone', 'barcode':'21245421','price':2500}])

@app.route("/menu")
def menu():
    return "<h1> Vikram </h1>"

if __name__ == "__main__":
    app.run(debug = True)