# FDJ

Application multipage Streamlit pour visualiser les tirages FDJ. La page Loto
présente l'historique et les fréquences des numéros. Les pages EuroMillions,
EuroDreams, Keno et Crescendo utilisent actuellement des données fictives de
démonstration.

## Architecture

```text
FDJ/
├── .streamlit/
│   ├── config.toml                # Configuration du thème Streamlit
│   └── assets/
│       ├── style.css              # Styles de l'interface
│       └── logo.png               # Logo intégré à la bannière
├── calculations/
│   └── update_data.py             # Téléchargement et mise à jour des données
├── data/
│   └── loto_full.csv              # Historique des tirages du Loto
├── notebooks/
│   └── nb.ipynb                   # Notebook d'exploration
├── pages/
│   ├── 1_Loto.py                  # Historique et fréquences du Loto
│   ├── 2_Euromillions.py          # EuroMillions avec données fictives
│   ├── 3_Eurodreams.py            # EuroDreams avec données fictives
│   ├── 4_Keno.py                  # Keno avec données fictives
│   └── 5_Crescendo.py             # Crescendo avec données fictives
├── utils/
│   ├── __init__.py
│   ├── constants.py               # Chemins et constantes partagés
│   ├── data_loader.py             # Chargement des données
│   └── ui.py                      # Bannière et sidebar communes
├── .gitignore
├── app.py                         # Point d'entrée et navigation Streamlit
├── README.md
└── requirements.txt
```

## Pages et interface

`app.py` déclare les pages avec `st.navigation` et lance la page sélectionnée.
Chaque script de `pages/` appelle `render_shared_layout()` dans `utils/ui.py`,
qui affiche la sidebar et la bannière commune. La sidebar contient un slider
pour choisir le nombre de tirages à afficher.

La bannière adapte sa couleur au jeu : bleu clair pour le Loto, bleu marine
pour EuroMillions, violet pour EuroDreams, pourpre pour Keno et orange pour
Crescendo. Ces variantes sont définies dans `.streamlit/assets/style.css`.
Le logo `.streamlit/assets/logo.png` est intégré au HTML de la bannière.

La page Loto affiche les fréquences des numéros principaux (1 à 49), la
fréquence du numéro chance `B1` et l'historique des tirages sélectionnés. Les
pages EuroMillions, EuroDreams, Keno et Crescendo contiennent pour l'instant
10 tirages fictifs chacune, à remplacer par les données réelles.

## Installation et lancement

Depuis la racine du projet, dans PowerShell :

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
streamlit run app.py
```

L'application s'attend à trouver l'historique du Loto dans
`data/loto_full.csv`.

## Données

`utils/data_loader.py` charge le CSV du Loto et met sa lecture en cache avec
`st.cache_data`. Le script `calculations/update_data.py` contient la logique de
téléchargement et de mise à jour de l'historique.
