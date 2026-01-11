from flask import Flask, render_template, request, jsonify
import requests

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/analyser', methods=['POST'])
def analyser():
    data = request.json
    sympts = data.get('symptomes')
    api_key = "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"
    url = "https://api.groq.com/openai/v1/chat/completions"
    
    payload = {
        "model": "llama-3.3-70b-versatile",
        "messages": [
            {"role": "system", "content": "Tu es TUMBAMedIA. Analyse les symptomes et donne des conseils clairs."},
            {"role": "user", "content": sympts}
        ]
    }
    
    try:
        r = requests.post(url, json=payload, headers={"Authorization": f"Bearer {api_key}"})
        resultat = r.json()['choices'][0]['message']['content']
        return jsonify({"resultat": resultat})
    except Exception as e:
        return jsonify({"resultat": f"Erreur: {str(e)}"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
