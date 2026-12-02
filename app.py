#added
#added
from flask import Flask, render_template, jsonify

app = Flask(__name__)

news = [
    {
        "title": "తెలంగాణలో కొత్త అభివృద్ధి కార్యక్రమాలు",
        "category": "Telangana",
        "language": "Telugu",
        "description": "రాష్ట్రంలో పలు అభివృద్ధి కార్యక్రమాలు ప్రారంభమయ్యాయి."
    },
    {
        "title": "India announces new technology initiatives",
        "category": "National",
        "language": "English",
        "description": "New technology initiatives are announced across India."
    },
    {
        "title": "హైదరాబాద్‌లో తాజా స్థానిక వార్తలు",
        "category": "Hyderabad",
        "language": "Telugu",
        "description": "హైదరాబాద్ నగరంలో తాజా స్థానిక పరిణామాలు."
    },
    {
        "title": "Latest technology and startup updates",
        "category": "Technology",
        "language": "English",
        "description": "The latest developments in technology and startups."
    }
]

@app.route("/")
def home():
    return render_template("index.html", news=news)

@app.route("/health")
def health():
    return jsonify({"status": "healthy"}), 200

@app.route("/api/news")
def get_news():
    return jsonify(news)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
