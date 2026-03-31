# macronsay

Vous n’avez jamais rêvé de lire des discours d’Emmanuel Macron en boucle avant de vous endormir ?  
Moi si.

C’est pour cette raison que je vous présente **macronsay** :  
le premier générateur de discours d’Emmanuel Macron, plus ou moins performant.


---

## Installation

Clonez le dépôt :

```bash
git clone https://github.com/user42-debug/macronsay.git
cd macronsay
```

Installez le projet :

```bash
pip install -e .
```

## Utilisation

```bash
macronsay "La france" --max-words 100
```

Options :
- ``text``: Le texte de départ (obligatoire)
- ``--max-words``: Le nombre maximum de mots générés (par défaut 50)


## Attention

Ce projet est un générateur de texte entièrement automatique basé sur des modèles statistiques (n-grammes).

Les discours produits sont générés par algorithme et peuvent ne correspondre à aucune réalité factuelle, position réelle, ou déclaration authentique d’une personne ou d’une organisation.

Toute ressemblance avec des propos réels, existants ou ayant existé, serait **purement fortuite et involontaire**.
