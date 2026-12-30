# Classement de produits avec FastAPI et Redis

Le site affiche les 20 produits les mieux notés parmi 2 000 produits et 200 000 avis. SQLite calcule le classement et Redis conserve une copie JSON par catégorie pendant 60 secondes.

## Lancement local

Avec Redis disponible sur le port 6379, lancer depuis la racine du dépôt

```sh
python -m pip install -r requirements.txt
python -m uvicorn main:app
```

Ouvrir <http://127.0.0.1:8000>. La documentation interactive se trouve sur <http://127.0.0.1:8000/docs>. Pour utiliser un autre port Redis, définir la variable d’environnement `REDIS_URL`.

## Reproduire les mesures

1. Cliquer sur **Vider le cache**. Ouvrir `redis-cli MONITOR` dans un terminal connecté au Redis du TP.
2. Cliquer deux fois sur **Lire avec Redis** pour la même catégorie. Observer le GET, le SET avec expiration, puis le deuxième GET.
3. Arrêter MONITOR avec Ctrl+C. Cliquer sur **Lancer la mesure** pour comparer 30 lectures côté serveur.
4. Lancer `python mesure.py --requetes 200 --clients 10` pour mesurer le temps de réponse HTTP et le débit.

`python verifier.py` vérifie les exercices 1 à 5 et vide la base 15 du serveur Redis **local** de test. Pour un port de test différent, définir `TP_REDIS_TEST_PORT`.

## Déploiement Vercel

Le projet utilise le preset FastAPI et l’entrée `main.py`. Configurer une connexion Redis dédiée dans `REDIS_URL` (URL TCP avec TLS pour une base hébergée). Le build génère le catalogue SQLite en lecture seule. Sur Vercel, les prix modifiés sont partagés entre instances dans le hash Redis `boutique:prix`, sans expiration. La lecture SQL applique ces prix avant de renvoyer le classement. Les mesures du rapport utilisent la version locale, où les prix sont stockés dans SQLite.
