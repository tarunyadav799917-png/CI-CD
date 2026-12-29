from flask import Flask

app    =    Flask(__name__)


@app.route("/")
def home():
    return "Hello, Flask app chal raha hai!"


@app.route("/about")
def about():
    return "Ye mera pehla Flask app hai."


if __name__ == "__main__":
    app.run()
