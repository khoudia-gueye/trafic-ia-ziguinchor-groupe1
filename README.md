# 🚦 Trafic Ziguinchor IA — Gestion Intelligente du Trafic Routier

**Université Assane Seck de Ziguinchor (UASZ)** — Département Informatique  
**Formation** : Licence 3 Ingénierie Informatique (Semestre 6 — 2025-2026)  
**Module** : *Innovations Technologiques en Intelligence Artificielle*  
**Enseignant** : Dr. Ousseynou Mbaye  
**Groupe 1** : Mame Khoudia Gueye, Baye Samba Ndiaye, Fatma Dioum, Ousmane Kane, Bassirou Yate   
**Dépôt GitHub** : https://github.com/khoudia-gueye/trafic-ia-ziguinchor-groupe1

---

## 🎯 Objectif du projet

Concevoir un **prototype d'innovation technologique simple, utile et explicable** pour anticiper et mieux gérer la circulation routière à **Ziguinchor** :

- **Prédire le niveau de trafic** (*Fluide*, *Dense*, *Embouteillé*) sur **6 grands axes / quartiers de Ziguinchor** (*Escale, Boucotte, Kandé, Néma, Lyndiane, Santhiaba*).
- **Visualiser l'état du trafic sur une carte interactive** et explorer les statistiques (heures de pointe, pluie, travaux, état des routes).
- **Permettre les signalements citoyens** (accidents, embouteillages, routes dégradées, travaux, inondations).
- **Fournir des alertes décisionnelles à la Mairie** pour prioriser les interventions.

---

## 🧠 Méthodologie Machine Learning (Classification)

Conformément à l'approche du module (*modèle simple, bien compris et évalué*), nous avons formulé le problème comme une **tâche de classification supervisée en 3 classes** (`Fluide`, `Dense`, `Embouteillé`) :

- **Jeu de données** : `dataset_trafic.csv` — **1 500 observations** réalistes simulées.
- **Variables explicatives** : `axe`, `heure` (0h–23h), `jour`, `meteo` (*Soleil / Pluie*), `etat_route` (*Bon / Moyen / Dégradé*), `travaux` (*Oui / Non*).
- **Protocole d'évaluation** : découpage stratifié **80 % entraînement** (1 200 lignes) / **20 % test** (300 lignes), encodage `OneHotEncoder` intégré dans un `Pipeline` scikit-learn, et **validation croisée à 5 plis**.

| Modèle comparé | Validation croisée (5 plis) | Décision |
| :--- | :---: | :--- |
| **Arbre de décision** (`max_depth=6`) | **83,9 %** | 🏆 **Modèle retenu** (`83,0 %` sur le jeu de test) |
| **Forêt aléatoire** (`n_estimators=200`) | 75,2 % | Modèle comparé |

---

## 📁 Structure du dépôt

```text
trafic-ziguinchor-ia/
├── app_trafic.py                          # Application web Streamlit (5 pages)
├── LANCER_APPLICATION.bat                 # Lanceur Windows en 1 clic
├── creer_dataset_trafic.py                # Génération du dataset simulé (1 500 lignes)
├── dataset_trafic.csv                     # Données du trafic à Ziguinchor
├── axes_coordonnees.csv                   # Coordonnées GPS des 6 axes
├── modele_trafic.py                       # Entraînement, comparaison et évaluation ML
├── modele_trafic.joblib                   # Modèle Arbre de décision sauvegardé
├── Presentation_Trafic_Ziguinchor_IA.pptx # Support de présentation (10 slides)
├── .streamlit/config.toml                 # Configuration du thème visuel
├── requirements.txt                       # Dépendances Python
└── README.md                              # Documentation du projet
```

---

## 🚀 Installation et lancement

### 1. Installer les dépendances
```bash
pip install -r requirements.txt
```

### 2. Lancer l'application Streamlit
- **Méthode rapide (Windows)** : double-cliquez sur `LANCER_APPLICATION.bat`
- **Ou en ligne de commande** :
```bash
python -m streamlit run app_trafic.py
```

### 3. (Optionnel) Régénérer les données et ré-entraîner le modèle
```bash
python creer_dataset_trafic.py
python modele_trafic.py
```

---

## ⚖️ Limites et IA responsable

- **Données simulées** : le dataset est simulé à des fins de prototypage pédagogique ; une collecte terrain (Mairie, Police, transporteurs) est nécessaire avant un déploiement officiel.
- **Vie privée** : les signalements citoyens sont **100 % anonymes** (aucune donnée personnelle ni suivi GPS individuel).
- **Explicabilité** : le choix d'un *Arbre de décision* garantit des prédictions transparentes et faciles à interpréter.
