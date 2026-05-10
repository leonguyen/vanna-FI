from flask import Flask, request, jsonify
import os

app = Flask(__name__)

@app.route("/")
def health():
    return {"status": "ok"}

@app.route("/ask", methods=["POST"])
def ask():
    data = request.json or {}
    question = data.get("question", "")

    # Placeholder response
    sql = f"SELECT * FROM table WHERE question='{question}'"

    return jsonify({
        "question": question,
        "generated_sql": sql
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", 8080)))
