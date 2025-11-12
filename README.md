# 💬 Buddy - Chatbot IA pour Manon Araujo

Assistant IA personnel avec un design moderne et épuré. Interface HTML/CSS/JS avec backend Flask.

## 🎨 Caractéristiques

- ✨ Design moderne avec gradient violet/rose
- 💬 Interface de chat fluide et responsive
- 🎯 Boutons d'exemples de questions
- ⚡ Réponses rapides via Groq API (Llama 3.3 70B)
- 🔒 Clé API sécurisée côté serveur

## 📁 Structure du projet

```
buddy-chatbot/
├── buddy_flask.py          # Serveur Flask (backend)
├── templates/
│   └── buddy.html          # Interface utilisateur (frontend)
├── .env                    # Clé API Groq (à créer)
├── requirements.txt        # Dépendances Python
└── README.md              # Ce fichier
```

## 🚀 Installation

### 1. Cloner ou télécharger les fichiers

Assure-toi d'avoir tous les fichiers dans le même dossier.

### 2. Créer un environnement virtuel (recommandé)

```bash
python -m venv venv

# Activer l'environnement
# Sur Windows:
venv\Scripts\activate
# Sur Mac/Linux:
source venv/bin/activate
```

### 3. Installer les dépendances

```bash
pip install -r requirements.txt
```

### 4. Configurer la clé API Groq

Crée un fichier `.env` dans le dossier principal et ajoute ta clé API Groq :

```env
GROQ_API_KEY=ta_clé_api_ici
```

**Pour obtenir une clé API Groq :**
1. Va sur https://console.groq.com
2. Inscris-toi ou connecte-toi
3. Va dans la section "API Keys"
4. Crée une nouvelle clé et copie-la dans le fichier `.env`

## ▶️ Lancement

```bash
python buddy_flask.py
```

Le serveur démarre sur `http://localhost:5000`

Ouvre ton navigateur et va sur : **http://localhost:5000**

## 🎯 Utilisation

1. Clique sur un des boutons d'exemples OU tape ta question directement
2. Appuie sur Entrée ou clique sur le bouton →
3. Buddy répond instantanément !

### Exemples de questions :

- "Qui est Manon ?"
- "Quelle formation suit-elle ?"
- "Parle-moi de ses projets"
- "Comment la contacter ?"

## 🛠️ Personnalisation

### Modifier les exemples de questions

Édite `templates/buddy.html` ligne ~50 :

```html
<button class="example-btn" onclick="sendExample('Ta question')">Ta question</button>
```

### Modifier le prompt système

Édite `buddy_flask.py` à la variable `SYSTEM_PROMPT` pour changer la personnalité et les infos de Buddy.

### Modifier les couleurs

Édite `templates/buddy.html` dans la section `<style>` :

```css
/* Gradient du header */
background: linear-gradient(135deg, #7c3aed 0%, #ec4899 100%);

/* Couleur des messages utilisateur */
background: linear-gradient(135deg, #7c3aed 0%, #a855f7 100%);
```

## 🐛 Dépannage

### Erreur "Clé API non trouvée"
- Vérifie que le fichier `.env` existe et contient `GROQ_API_KEY=...`
- Assure-toi que le fichier `.env` est dans le même dossier que `buddy_flask.py`

### Erreur "Module flask not found"
- Installe les dépendances : `pip install -r requirements.txt`

### Le serveur ne démarre pas
- Vérifie que le port 5000 n'est pas déjà utilisé
- Essaie de changer le port dans `buddy_flask.py` : `app.run(port=5001)`

### Les réponses sont lentes
- C'est normal avec l'API Groq gratuite
- Passe à un plan payant pour plus de rapidité

## 📱 Déploiement

Pour mettre en production (Heroku, Railway, etc.) :

1. Ajoute un fichier `Procfile` :
```
web: python buddy_flask.py
```

2. Configure les variables d'environnement sur ta plateforme :
```
GROQ_API_KEY=ta_clé_api
```

## 📝 Notes

- **Gratuit** : Utilise Groq API (gratuit jusqu'à un certain quota)
- **Rapide** : Réponses en ~1-2 secondes
- **Moderne** : Design épuré et professionnel
- **Responsive** : Fonctionne sur mobile et desktop

## 👩‍💻 Auteur

**Manon Araujo**
- Portfolio : https://araujo-manon.fr/
- Email : araujo.manon@laposte.net

---

*Fait avec ❤️ et beaucoup de café ☕*
