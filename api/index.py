from flask import Flask, request, Response
import requests
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# Asegúrate de que estas sean las URLs reales de tus servicios desplegados
SERVICES = {
    "LMNT": "https://deploy-lmnt-final.vercel.app/api/tts",
    "GPT": "https://deploy-gpt-nyyfocatw-dobleeofisiallgmailcoms-projects.vercel.app/gpt-tts",
    "Microsoft": "https://edge-tts-api.vercel.app/api/tts"
}

@app.route("/api/proxy", methods=["POST"])
def proxy():
    data = request.json
    text, voice, provider = data.get("text"), data.get("voice"), data.get("provider")
    
    target_url = SERVICES.get(provider)
    if not target_url: return "Proveedor no soportado", 400
        
    try:
        # Petición al servicio real
        params = {"text": text, "voice": voice}
        response = requests.get(target_url, params=params, timeout=60)
        return Response(response.content, status=response.status_code, mimetype="audio/mpeg")
    except Exception as e:
        return str(e), 500

if __name__ == "__main__": app.run()
