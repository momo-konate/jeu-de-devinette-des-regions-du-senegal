# Jeu des régions du Sénégal

Retrouvez les 14 régions du Sénégal. Chaque bonne réponse s’affiche sur la carte.

## Prérequis

- Python 3 avec Tkinter (nécessaire à `turtle`)
- pandas

```bash
pip install pandas
```

## Lancer le jeu

```bash
python main.py
```

## Comment jouer

1. Tapez le nom d’une région dans la boîte de dialogue.
2. Si la réponse est correcte, le nom apparaît sur la carte.
3. Tapez `Exit` (ou cliquez sur Annuler) pour quitter. Les régions non trouvées sont enregistrées dans `regions_a_apprendre.csv`.

## Fichiers

| Fichier | Rôle |
|---|---|
| `main.py` | Code du jeu |
| `regions_senegal.csv` | Noms et positions des régions (`region,x,y`) |
| `carte_senegal.gif` | Carte de fond (630 × 470) |

 
