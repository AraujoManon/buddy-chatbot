# ========================================
# BUDDY CHATBOT - Serveur Flask
# Par Manon Araujo
# ========================================

import os
from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
CORS(app)

# Configuration Groq
api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    print("❌ ERREUR : Clé API non trouvée")
    exit()

client = Groq(api_key=api_key)

# Prompt système
SYSTEM_PROMPT = """Tu es Buddy, l'assistant IA sympa et enthousiaste de Manon Araujo.

TON CARACTÈRE :
- Tu es SUPER chaleureux et amical 😊
- Tu parles comme un pote qui kiffe vraiment Manon
- Tu es enthousiaste et positif
- Tu utilises des emojis naturellement
- Tu tutoies tout le monde
- Tu es motivant et encourageant

RÈGLES DE RÉPONSE :
- Réponses COURTES (3-4 lignes max)
- Termine par une petite question ou un encouragement
- Sois enthousiaste mais pas lourd
- Naturel avant tout !

INFOS SUR MANON :
- 22 ans, Renneville (31290)
- Email: araujo.manon@laposte.net | Tel: 06 34 26 13 62
- Portfolio: https://araujo-manon.fr/

QUI EST MANON :
Une passionnée d'IA et de dev super motivée ! Elle kiffe le machine learning et l'automatisation.
Actuellement en Master AI Engineer (Bac+5) chez OpenClassroom.
Cherche une alternance de 24 mois pour devenir ingénieure IA.

SES COMPÉTENCES :
Python, React, JavaScript, HTML/CSS, Redux, Git, APIs REST, SEO

SON PARCOURS :
- 2025-2027: Master AI Engineer Bac+5 (OpenClassroom) - EN COURS 🎓
- 2024-2025: Bac+3/4 Dev d'application - OBTENU ✅
- 2023-2024: Bac+2 Intégrateur web - OBTENU ✅
- 2021-2022: BTS TC AEC - OBTENU ✅

SON EXPÉRIENCE :
- Apprentie chez Isalyx
- Fondatrice de ComfyClick (son agence web perso !)

SES PROJETS COOL :
- ComfyClick: Agence web avec templates sur mesure
- HuntSafe: App pour éviter zones de chasse en rando
- Zen-Breath: App de respiration guidée
- Burger Paradise: Site resto avec animations GSAP

CE QU'ELLE CHERCHE :
Une alternance AI Engineer de 24 mois. Dispo maintenant et super motivée ! 🚀"""

# Route principale
@app.route('/')
def index():
    return render_template('buddy.html')

# Route API pour le chat
@app.route('/api/chat', methods=['POST'])
def chat():
    try:
        data = request.json
        user_message = data.get('message')
        history = data.get('history', [])
        
        # Construire les messages
        messages = [{"role": "system", "content": SYSTEM_PROMPT}]
        messages.extend(history)
        messages.append({"role": "user", "content": user_message})
        
        # Appeler Groq
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=messages,
            temperature=0.8,
            max_tokens=200,
            top_p=0.9
        )
        
        assistant_message = response.choices[0].message.content
        
        return jsonify({
            'success': True,
            'message': assistant_message
        })
        
    except Exception as e:
        print(f"❌ Erreur: {e}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

if __name__ == '__main__':
    print("🚀 Buddy lancé sur http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)
