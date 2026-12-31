from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from datetime import datetime, timezone

app = FastAPI(title="KADER AI", version="1.0.0")

class AnalysisRequest(BaseModel):
    sport: str = "Football"
    competition: str = ""
    match: str
    context: str = ""

PAGE = """<!doctype html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="theme-color" content="#101827"><title>KADER AI — Sports strategist</title>
<style>
:root{color-scheme:dark;font-family:Inter,system-ui,Arial}*{box-sizing:border-box}body{margin:0;background:#0b1220;color:#edf2fa}
header{padding:24px 6%;background:linear-gradient(120deg,#101827,#182b46);border-bottom:1px solid #2b3c54}
h1{margin:0;font-size:30px;letter-spacing:1px}header p{color:#b8c5d8;margin:8px 0 0}
main{max-width:900px;margin:30px auto;padding:0 18px}.panel{background:#131f31;border:1px solid #2b3c54;border-radius:16px;padding:22px;margin-bottom:18px}
label{display:block;margin:14px 0 7px;color:#c8d5e6}input,select,textarea{width:100%;padding:13px;border-radius:10px;border:1px solid #42546c;background:#0d1727;color:white;font:inherit}
textarea{min-height:95px;resize:vertical}button{margin-top:18px;background:#4c8dff;color:white;border:0;border-radius:10px;padding:13px 20px;font-weight:700;font-size:15px}
#result{white-space:pre-wrap;line-height:1.6;color:#dce7f6}.muted{color:#9eafc5;font-size:13px}.status{display:inline-block;border:1px solid #34577d;border-radius:20px;padding:5px 10px;color:#a9d2ff;font-size:12px}
</style></head><body><header><h1>KADER AI</h1><p>Sports strategist · Analyse structurée · Football & EA SPORTS FC</p></header>
<main><section class="panel"><span class="status">SERVICE EN LIGNE</span><h2>Centre d’analyse sportive</h2>
<p class="muted">Saisis une rencontre pour obtenir une grille d’analyse. Les données en direct ne sont pas encore connectées.</p>
<label>Sport</label><select id="sport"><option>Football</option><option>EA SPORTS FC / FIFA</option></select>
<label>Compétition</label><input id="competition" placeholder="Ex. Ligue 1, UEFA Champions League, tournoi FC">
<label>Rencontre</label><input id="match" placeholder="Ex. Équipe A – Équipe B">
<label>Informations disponibles (facultatif)</label><textarea id="context" placeholder="Forme récente, absences confirmées, statistiques, contexte..."></textarea>
<button onclick="analyse()">Lancer l’analyse</button></section>
<section class="panel"><h2>Rapport KADER AI</h2><div id="result">Le rapport apparaîtra ici.</div></section>
<section class="panel"><h3>État des intégrations</h3><p class="muted">Interface et serveur : opérationnels après déploiement. Calendriers, scores en direct, statistiques vérifiées et données e-sport : intégrations à effectuer séparément.</p></section></main>
<script>
async function analyse(){const match=document.getElementById('match').value.trim();if(!match){document.getElementById('result').textContent='Indique une rencontre.';return}
const result=document.getElementById('result');result.textContent='Analyse en cours...';
try{const r=await fetch('/api/analyze',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({sport:document.getElementById('sport').value,competition:document.getElementById('competition').value,match,context:document.getElementById('context').value})});const d=await r.json();result.textContent=d.report||d.detail||'Réponse indisponible.'}catch(e){result.textContent='Le serveur ne répond pas. Réessaie après le déploiement.'}}
</script></body></html>"""

@app.get("/", response_class=HTMLResponse)
def home():
    return PAGE

@app.get("/api/status")
def status():
    return {"app": "KADER AI", "status": "online", "live_data": False, "ai_provider": "not_configured"}

@app.post("/api/analyze")
def analyze(req: AnalysisRequest):
    report = (
        f"RAPPORT KADER AI — {req.sport}\n"
        f"Rencontre : {req.match}\n"
        f"Compétition : {req.competition or 'Non précisée'}\n\n"
        "1. DONNÉES DISPONIBLES\n"
        f"{req.context.strip() or 'Aucune statistique fournie.'}\n\n"
        "2. MÉTHODE\n"
        "Comparer la forme récente, les performances domicile/extérieur, "
        "les absences confirmées, les confrontations pertinentes et les indicateurs tactiques.\n\n"
        "3. CONCLUSION\n"
        "Aucune conclusion sportive fiable ne peut être établie sans données vérifiées. "
        "KADER AI ne fabrique ni statistiques ni certitudes.\n\n"
        "État : modèle d’analyse initial. Les flux de données en direct et le moteur IA ne sont pas encore connectés."
    )
    return {"report": report, "generated_at": datetime.now(timezone.utc).isoformat()}
