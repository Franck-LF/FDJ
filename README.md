# FDJ

## Architecture du projet


```bach
FDJ/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── .streamlit/
│   ├── config.toml
│   └── assets/
│       └── style.css
│
├── config/
│   ├── __init__.py
│   ├── settings.py
│   ├── constants.py
│   └── paths.py
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── exports/
│
├── pages/
│   ├── 1_Accueil.py
│   ├── 2_Analyse.py
│   ├── 3_Statistiques.py
│   └── 4_Parametres.py
│
├── calculations/
│   ├── __init__.py
│   ├── calcul_indicateurs.py
│   ├── calcul_statistiques.py
│   └── calcul_performances.py
│
├── utils/
│   ├── __init__.py
│   ├── data_loader.py
│   ├── data_cleaning.py
│   ├── helpers.py
│   └── formatters.py
│
└── assets/
    ├── logo.png
    └── images/
```