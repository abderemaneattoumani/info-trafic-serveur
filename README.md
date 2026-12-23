# Info trafic du serveur

[Ouvrir le site](https://abderemaneattoumani.github.io/info-trafic-serveur/)

Une IA lit le journal d'un serveur, explique la panne avec des mots simples et propose une solution.

## L'idée en une phrase

Le serveur est une ligne de métro : l'IA dit quelle station est fermée, pourquoi, et comment rouvrir.

## Comment c'est fait

1. `outils/exemples.py` contient des messages types de 12 familles. `outils/entrainer.py` y ajoute de vrais journaux publics et entraîne une régression logistique : chaque mot vote.
2. `js/analyse.js` refait ces calculs dans le navigateur, puis relie les incidents par des règles : un disque plein avant une base arrêtée, c'est la cause.
3. `js/savoir.js` contient les explications et les commandes, écrites à la main.

## Résultat

71 % de bonnes réponses sur des types de messages cachés pendant l'apprentissage, 52 sur 53 sur des messages courants écrits à part. Le journal ne quitte jamais l'appareil.

Vrais journaux : [LogHub](https://github.com/logpai/loghub).

## Sécurité

Aucune dépendance dans la page, aucun code externe, politique de sécurité (CSP) stricte avec Trusted Types. Rien n'est envoyé. Fonctionne hors ligne.

## Tests

```
node tests/page.test.mjs <chemin de playwright-core> [axe.min.js]
```
