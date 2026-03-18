import requests
from flask import render_template, Flask, request
from Scrapper import scrapper

app = Flask(__name__)

@app.route("/", methods = ["GET", "POST"])
def index():
    result  = []
    if request.method == "POST":
        option = request.form.get("option")
        name = request.form.get("name")
        
        scraper = scrapper()
        result = scraper.fetch(option,name)

        if result is None:
            result = []
         
    return render_template("index.html", result = result)

if __name__ == "__main__":
    app.run()    