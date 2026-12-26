# Smart Maritime Navigation
Projet de recherche opérationnelle (ESSAI, 2026/2027) : Ela Dhaouadi, encadrante Ines Abdeljaoued-Tej.

**Toutes les données sont fictives et illustratives.**

## Lancer en local
    pip install -r requirements.txt
    streamlit run app.py

## Météo
Houle maximale prévue par [Open-Meteo](https://open-meteo.com/) le long de chaque variante (jour du départ du tronçon).
La bascule « Prévisions en temps réel » permet de revenir aux valeurs fictives, utile pour une démonstration stable.

## Modèle
Variable binaire x(t,o) : option o (variante, vitesse) choisie sur le tronçon t.
- Une seule option par tronçon.
- Contraintes dures : houle, vitesse, fenêtre horaire, tirant d’eau, plafond CO₂.
- Objectif : min Σ x(t,o) Σk wk · critère_k(t,o) / référence_k
- Carburant (t) = durée × (6 (v/22)³ (1 + 0,04 h²) + 1,5), h = houle en m.

Limite : le CO₂ est proportionnel au carburant, leurs deux poids mesurent donc la même chose.
Les variantes de route sont prédéfinies (pas de routage météo libre).

## Publier
1. Créer un dépôt vide `smart-maritime` sur github.com.
2. Dans ce dossier : `git remote add origin https://github.com/VOTRE_NOM/smart-maritime.git`
   puis `git push -u origin main`.
3. Sur share.streamlit.io : Create app, choisir le dépôt, branche `main`, fichier `app.py`, Deploy.

## Neo4j (facultatif)
Créer une base gratuite Neo4j Aura, puis dans Streamlit (Settings > Secrets) :

    [neo4j]
    uri = "neo4j+s://xxxx.databases.neo4j.io"
    user = "neo4j"
    password = "..."

Utiliser les identifiants fournis par Aura. Le graphe est créé automatiquement. Sans secrets, l’application utilise NetworkX.
