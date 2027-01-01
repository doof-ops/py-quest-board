from flask import Flask, render_template

# instantiate a flask app
app = Flask(__name__)

# define home route for browser output
@app.route("/") # http://localhost:5000
def index():
    return render_template("base.html")

# run the app
if __name__ == "__main__":
    app.run(debug=True)