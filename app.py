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

@app.route("/adult-kb")
def adult_kb():
    return render_template("adult_kb.html")

@app.route("/adult-calibrations")
def adult_calibrations():
    return render_template("adult_calibrations.html")

@app.route("/adult-updates")
def adult_updates():
    return render_template("adult_updates.html")

@app.route("/adult-urgent-guidance")
def adult_urgent_guidance():
    return render_template("adult_urgent_guidance.html")

@app.route("/adult-qa-contact")
def adult_qa_contact():
    return render_template("adult_qa_contact.html")


@app.route("/child-safety-kb")
def child_safety_kb():
    return render_template("child_safety_kb.html")

@app.route("/child-safety-calibrations")
def child_safety_calibrations():
    return render_template("child_safety_calibrations.html")

@app.route("/child-safety-updates")
def child_safety_updates():
    return render_template("child_safety_updates.html")

@app.route("/child-safety-urgent-guidance")
def child_safety_urgent_guidance():
    return render_template("child_safety_urgent_guidance.html")

@app.route("/child-safety-qa-contact")
def child_safety_qa_contact():
    return render_template("child_safety_qa_contact.html")


@app.route("/circumvention-kb")
def circumvention_kb():
    return render_template("circumvention_kb.html")

@app.route("/circumvention-calibrations")
def circumvention_calibrations():
    return render_template("circumvention_calibrations.html")

@app.route("/circumvention-updates")
def circumvention_updates():
    return render_template("circumvention_updates.html")

@app.route("/circumvention-urgent-guidance")
def circumvention_urgent_guidance():
    return render_template("circumvention_urgent_guidance.html")

@app.route("/circumvention-qa-contact")
def circumvention_qa_contact():
    return render_template("circumvention_qa_contact.html")


@app.route("/content-misinformation-kb")
def content_misinformation_kb():
    return render_template("content_misinformation_kb.html")

@app.route("/content-misinformation-calibrations")
def content_misinformation_calibrations():
    return render_template("content_misinformation_calibrations.html")

@app.route("/content-misinformation-updates")
def content_misinformation_updates():
    return render_template("content_misinformation_updates.html")

@app.route("/content-misinformation-urgent-guidance")
def content_misinformation_urgent_guidance():
    return render_template("content_misinformation_urgent_guidance.html")

@app.route("/content-misinformation-qa-contact")
def content_misinformation_qa_contact():
    return render_template("content_misinformation_qa_contact.html")


@app.route("/general-misinformation-kb")
def general_misinformation_kb():
    return render_template("general_misinformation_kb.html")

@app.route("/general-misinformation-calibrations")
def general_misinformation_calibrations():
    return render_template("general_misinformation_calibrations.html")

@app.route("/general-misinformation-updates")
def general_misinformation_updates():
    return render_template("general_misinformation_updates.html")

@app.route("/general-misinformation-urgent-guidance")
def general_misinformation_urgent_guidance():
    return render_template("general_misinformation_urgent_guidance.html")

@app.route("/general-misinformation-qa-contact")
def general_misinformation_qa_contact():
    return render_template("general_misinformation_qa_contact.html")


@app.route("/graphic-violence-kb")
def graphic_violence_kb():
    return render_template("graphic_violence_kb.html")

@app.route("/graphic-violence-calibrations")
def graphic_violence_calibrations():
    return render_template("graphic_violence_calibrations.html")

@app.route("/graphic-violence-updates")
def graphic_violence_updates():
    return render_template("graphic_violence_updates.html")

@app.route("/graphic-violence-urgent-guidance")
def graphic_violence_urgent_guidance():
    return render_template("graphic_violence_urgent_guidance.html")

@app.route("/graphic-violence-qa-contact")
def graphic_violence_qa_contact():
    return render_template("graphic_violence_qa_contact.html")


@app.route("/harassment-kb")
def harassment_kb():
    return render_template("harassment_kb.html")

@app.route("/harassment-calibrations")
def harassment_calibrations():
    return render_template("harassment_calibrations.html")

@app.route("/harassment-updates")
def harassment_updates():
    return render_template("harassment_updates.html")

@app.route("/harassment-urgent-guidance")
def harassment_urgent_guidance():
    return render_template("harassment_urgent_guidance.html")

@app.route("/harassment-qa-contact")
def harassment_qa_contact():
    return render_template("harassment_qa_contact.html")


@app.route("/harmful-dangerous-acts-kb")
def harmful_dangerous_acts_kb():
    return render_template("harmful_dangerous_acts_kb.html")

@app.route("/harmful-dangerous-calibrations")
def harmful_dangerous_calibrations():
    return render_template("harmful_dangerous_calibrations.html")

@app.route("/harmful-dangerous-updates")
def harmful_dangerous_updates():
    return render_template("harmful_dangerous_updates.html")

@app.route("/harmful-dangerous-acts-urgent-guidance")
def harmful_dangerous_acts_urgent_guidance():
    return render_template("harmful_dangerous_acts_urgent_guidance.html")

@app.route("/harmful-dangerous-acts-qa-contact")
def harmful_dangerous_acts_qa_contact():
    return render_template("harmful_dangerous_acts_qa_contact.html")


@app.route("/hate-speech-kb")
def hate_speech_kb():
    return render_template("hate_speech_kb.html")

@app.route("/hate-speech-calibrations")
def hate_speech_calibrations():
    return render_template("hate_speech_calibrations.html")

@app.route("/hate-speech-updates")
def hate_speech_updates():
    return render_template("hate_speech_updates.html")

@app.route("/hate-speech-urgent-guidance")
def hate_speech_urgent_guidance():
    return render_template("hate_speech_urgent_guidance.html")

@app.route("/hate-speech-qa-contact")
def hate_speech_qa_contact():
    return render_template("hate_speech_qa_contact.html")


@app.route("/spam-kb")
def spam_kb():
    return render_template("spam_kb.html")

@app.route("/spam-calibrations")
def spam_calibrations():
    return render_template("spam_calibrations.html")

@app.route("/spam-updates")
def spam_updates():
    return render_template("spam_updates.html")

@app.route("/spam-urgent-guidance")
def spam_urgent_guidance():
    return render_template("spam_urgent_guidance.html")

@app.route("/spam-qa-contact")
def spam_qa_contact():
    return render_template("spam_qa_contact.html")

if __name__ == "__main__":
    app.run(debug=True)