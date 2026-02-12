from flask import Flask, render_template, request
import storage

app = Flask(__name__)

@app.route("/")
def index():
    query = request.args.get("q", "")
    results = []
    suggestions = []
    
    if query:
        results = storage.search(query)
        if not results:
            suggestions = storage.get_suggestions(query)
            
    return render_template("index.html", query=query, results=results, suggestions=suggestions)

if __name__ == "__main__":
    app.run(debug=True, port=5000, host='0.0.0.0')
