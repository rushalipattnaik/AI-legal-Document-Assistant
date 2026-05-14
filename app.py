from flask import Flask, render_template, request
import os
from utils.extractor import extract_text
from utils.clause_splitter import split_into_clauses
from utils.classifier import classify_clause
from utils.summarizer import summarize_clause
from utils.rag_engine import retrieve_reference

app = Flask(__name__)
os.makedirs("uploads", exist_ok=True)

@app.route("/", methods=["GET", "POST"])
def index():
    results = []
    if request.method == "POST":
        file = request.files["document"]
        if file:
            path = os.path.join("uploads", file.filename)
            file.save(path)
            text = extract_text(path)
            clauses = split_into_clauses(text)[:10] 
            for c in clauses:
                results.append({
                    "clause": c,
                    "classification": classify_clause(c),
                    "summary": summarize_clause(c),
                    "references": retrieve_reference(c)
                })
    return render_template("index.html", results=results)

if __name__ == "__main__":
    app.run(debug=True)