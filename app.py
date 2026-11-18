from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/policies")
def policies():
    return render_template("policies.html")

@app.route("/knowledge-base")
def knowledge_base():
    return render_template("knowledge_base.html")

@app.route("/alerts")
def alerts():
    return render_template("alerts.html")

@app.route("/qa-contacts")
def qa_contacts():
    return render_template("qa_contacts.html")

if __name__ == "__main__":
    app.run(debug=True)