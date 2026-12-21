
import os
import requests
import datetime
import numpy as np
import pandas as pd
from pathlib import Path
from zipfile import ZipFile

from utils.constants import DATA_DIR, LST_GAMES

now = datetime.datetime.now()

print(f"{now.year} {now.month:02d} {now.day:02d}")


OLD_LOTO_COLUMNS = [
    'annee_numero_de_tirage', 
    'date_de_tirage', 
    'boule_1', 
    'boule_2', 
    'boule_3', 
    'boule_4', 
    'boule_5', 
    'numero_chance',
]

COLUMNS_N = [f'N{i}' for i in range(1, 6)]
COLUMNS_B = ['B1']
COLUMNS = ['numero_de_tirage', 'date'] + COLUMNS_N + COLUMNS_B

filename = "latest"


def convert_numero_tirage(n:int) -> int:
    if n < 10000:  return 2020000 + n
    if n < 100000: return 2000000 + n
    s = str(n)
    return int(s[:4] + s[-3:])

def rename_columns(df):
    dic_rename = {df.columns[0] : 'numero_de_tirage', df.columns[1] : 'date', 'numero_chance' : 'B1'}
    old_column_N, old_column_B = df.columns[2][:-1], df.columns[7][:-1]
    dic_rename.update({f'{old_column_N}{i}' : f'N{i}' for i in range(1, 6)})
    dic_rename.update({f'{old_column_B}{i}' : f'B{i}' for i in range(1, 3)})
    df = df.rename(columns=dic_rename)
    return df

def sort_numbers(df, COLUMNS_N, COLUMNS_B = None):
    df[COLUMNS_N] = pd.DataFrame(np.sort(df[COLUMNS_N], axis=1), columns=COLUMNS_N)
    if COLUMNS_B:
        df[COLUMNS_B] = pd.DataFrame(np.sort(df[COLUMNS_B], axis=1), columns=COLUMNS_B)


def download_file(game:str):
    '''
        download latest file from FDJ website
    '''

    DICT_GAMES_REFERENCES = {
        "Loto" : "1a2b3c4d-9876-4562-b3fc-2c963f66afp6",
        "EuroDreams" : "1a2b3c4d-9876-4562-b3fc-2c963f66afa5",
        "EuroMillions" : "1a2b3c4d-9876-4562-b3fc-2c963f66afe6",
        "Keno" : "1a2b3c4d-9876-4562-b3fc-2c963f66bft6",
        "Crescendo" : "1a2b3c4d-9876-4562-b3fc-2c963f66afa7",
    }

    FDJ_ARCHIVES_URL_BASE = "https://www.sto.api.fdj.fr/anonymous/service-draw-info/v3/documentations/"

    file_path:Path = DATA_DIR / filename
    csv_file_path:Path = file_path.with_suffix('.csv')
    zip_file_path:Path = file_path.with_suffix('.zip')
    
    try:
        url:str = FDJ_ARCHIVES_URL_BASE + DICT_GAMES_REFERENCES[game]
        # Download the latest zip file in FDJ archives

        response = requests.get(url, timeout=60)
        response.raise_for_status()

        # Write downloaded content into zip file
        zip_file_path.write_bytes(response.content)

        if zip_file_path.is_file():
            with ZipFile(str(zip_file_path), 'r') as zObject:
                assert len(zObject.namelist()) == 1
                cur_filename = zObject.namelist()[0]
                
                # Extract ZIP file
                zObject.extract(cur_filename, path=DATA_DIR)
                print("Extracted file:", cur_filename)
                zObject.close()
                if csv_file_path.is_file():
                    os.remove(csv_file_path)
                os.rename(DATA_DIR / cur_filename, str(csv_file_path))
                os.remove(zip_file_path)
    
    except requests.exceptions.RequestException as e:
        print(f"Erreur lors du téléchargement : {e}")


def update_csv_with_new_data(game:str):
    '''

    '''
    try:
        file_path:Path = DATA_DIR / filename
        csv_file_path:Path = file_path.with_suffix('.csv')

        # Read CSV file with latests draws
        df_csv_latest = pd.read_csv(csv_file_path, delimiter = ";")[OLD_LOTO_COLUMNS]

        only_last_draw = True
        if only_last_draw:
            # We add only the latest draw
            df_csv_latest = df_csv_latest.head(1)

        # Rename and format columns
        df_csv_latest = rename_columns(df_csv_latest)
        df_csv_latest['date'] = pd.to_datetime(df_csv_latest['date'], format = "%d/%m/%Y").dt.strftime("%Y-%m-%d")
        df_csv_latest['numero_de_tirage'] = df_csv_latest['numero_de_tirage'].apply(convert_numero_tirage)

        # Sort draws in order of numbers
        sort_numbers(df_csv_latest, COLUMNS_N)

        # Read CSV file with all previous draws
        df_csv_full = pd.read_csv('data/loto_full.csv')

        # Concatenate with all previous draws (full history of draws)
        nb = df_csv_full.shape[0]
        df_csv_full = pd.concat([df_csv_full, df_csv_latest[::-1]], ignore_index=True)
        print(f'Nb de lignes ajoutées : {df_csv_full.shape[0] - nb}')

        # Remove all duplicates (normally there is none but in case we update several draws it can have)
        nb = df_csv_full.shape[0]
        # df_csv_full.reset_index(drop=True, inplace=True)
        df_csv_full = df_csv_full.drop_duplicates()
        print(f'Nb de lignes supprimées : {nb - df_csv_full.shape[0]}')

        # Write data in file
        df_csv_full.to_csv("data/loto_full.csv", index=False)

        # Remove file "latest.csv"
        FILE_PATH = DATA_DIR / filename
        os.remove(str(FILE_PATH) + ".csv")

    except:
        print(f"Cannot update CSV for {game} ({now.year} {now.month:02d} {now.day:02d})")





if __name__ == '__main__':

    for game in LST_GAMES:
        print(f'========== {game} ==========')

        download_file(game)

        update_csv_with_new_data(game)

