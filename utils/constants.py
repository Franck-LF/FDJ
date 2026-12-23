
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data/"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
CSS_FILE = BASE_DIR / ".streamlit" / "assets" / "style.css"
LOGO_FILE = BASE_DIR / ".streamlit" / "assets" / "logo.png"

NB_DRAWS_DEFAULT = 100
    
LST_GAMES = [
    "Loto",
    # "EuroDreams",
    # "EuroMillions",
    # "Keno",
    # "Crescendo",
]

# print(DATA_DIR)

