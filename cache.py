"""Cache des classements de produits par catégorie."""
import json
import os

import redis

import base

# La connexion à notre base Redis. decode_responses=True : Redis répond avec du texte.
r = redis.Redis.from_url(os.getenv("REDIS_URL", "redis://127.0.0.1:6379"), decode_responses=True)

DUREE = 60   # durée de vie d'une copie, en secondes


# Exercice 2 : ranger une liste de produits dans Redis, et la relire
def garder_copie(cle, produits):
    r.set(cle, json.dumps(produits, ensure_ascii=False), ex=DUREE)


def lire_copie(cle):
    texte = r.get(cle)
    return None if texte is None else json.loads(texte)


# Exercice 3 : chercher dans Redis d'abord, dans la base ensuite
def lire_avec_redis(categorie):
    cle = "produits:" + categorie
    produits = lire_copie(cle)
    if produits is not None:
        return produits, "redis"
    produits = base.lire_produits(categorie)
    garder_copie(cle, produits)
    return produits, "base"


# Exercice 5 : supprimer les copies quand un prix change
def supprimer_copies(categorie):
    r.delete("produits:toutes", "produits:" + categorie)
