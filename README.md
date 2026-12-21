# FDJ

Application multipage Streamlit pour visualiser les tirages FDJ. La page
d'accueil affiche actuellement un graphique et l'historique du Loto.

## Architecture

```text
FDJ/
├── app.py                         # Page d'accueil et tableau de bord
├── pages/
│   ├── 1_Loto.py                  # Page Loto (contenu à développer)
│   └── 2_Euromillions.py          # Page EuroMillions (contenu à développer)
├── utils/
│   ├── __init__.py
│   ├── constants.py               # Chemins et constantes partagés
│   └── ui.py                      # Bannière et sidebar communes
├── calculations/
│   └── update_data.py             # Téléchargement et mise à jour des données
├── data/
│   └── loto_full.csv              # Historique des tirages du Loto
├── .streamlit/
│   ├── config.toml                # Configuration du thème Streamlit
│   └── assets/
│       └── style.css              # Styles de l'interface
├── assets/
│   └── logo.png                   # Logo affiché dans la bannière
├── notebooks/
│   └── nb.ipynb                   # Notebook d'exploration
├── .gitignore
├── requirements.txt
└── README.md
```

### Organisation des pages

Streamlit utilise `app.py` comme page d'accueil et les scripts de `pages/` comme
pages supplémentaires. Chaque page appelle `render_shared_layout()` depuis
`utils/ui.py` pour afficher la bannière et la sidebar communes. La bannière
utilise un thème bleu clair pour le Loto et bleu marine pour l'EuroMillions. Le
contenu spécifique à une page vient ensuite dans son propre fichier.

Les éléments réutilisables de l'interface vont dans `utils/ui.py`. Les chemins
partagés sont définis dans `utils/constants.py`, et les traitements de données
peuvent être regroupés dans `calculations/`.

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

La page d'accueil charge les données du Loto avec Pandas et met la lecture en
cache avec `st.cache_data`. Le script `calculations/update_data.py` contient la
logique de téléchargement et de mise à jour de l'historique.
