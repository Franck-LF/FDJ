
import os
import datetime
import numpy as np
import pandas as pd

from pathlib import Path
from zipfile import ZipFile

now = datetime.datetime.now()
print(f"{now.year} {now.month:02d} {now.day:02d}")




# -----------------------------------------------------------------------------
#
#   Download latest files
#
# -----------------------------------------------------------------------------



archives_url_base = "https://www.sto.api.fdj.fr/anonymous/service-draw-info/v3/documentations/"
path = os.getcwd().replace('\\', '/') + '/'
filename = "latest"

print(archives_url_base, '\n', path, '\n')

lst_games = [
    "Loto",
    # "EuroDreams",
    # "EuroMillions",
    # "Keno",
    # "Crescendo",
]

lst_game_references = [
    "1a2b3c4d-9876-4562-b3fc-2c963f66afp6", # Loto
    # "1a2b3c4d-9876-4562-b3fc-2c963f66afa5", # EuroDreams
    # "1a2b3c4d-9876-4562-b3fc-2c963f66afe6", # EuroMillions
    # "1a2b3c4d-9876-4562-b3fc-2c963f66bft6", # Keno
    # "1a2b3c4d-9876-4562-b3fc-2c963f66afa7", # Crescendo
]

for game, game_ref in zip(lst_games, lst_game_references):
    archives_path = path + "/data/"
    os.system(f'curl.exe --output "{archives_path + filename}.zip" --url {archives_url_base + game_ref}')
    if Path(archives_path + filename + ".zip").is_file():
        with ZipFile(archives_path + filename + ".zip", 'r') as zObject:
            assert len(zObject.namelist()) == 1
            cur_filename = zObject.namelist()[0]
            zObject.extract(cur_filename, path=archives_path)
            print("Extracted file:", cur_filename)
            zObject.close()
            if Path(archives_path + filename + ".csv").is_file():
                os.remove(archives_path + filename + ".csv")
            os.rename(archives_path + cur_filename, archives_path + filename + ".csv")
            os.remove(archives_path + filename + ".zip")

            



# -----------------------------------------------------------------------------
#
#   Update CSV
#
# -----------------------------------------------------------------------------

columns_N = [f'N{i}' for i in range(1, 6)]
columns_B = ['B1']
columns = ['numero_de_tirage', 'date'] + columns_N + columns_B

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

def sort_numbers(df, columns_N, columns_B = None):
    df[columns_N] = pd.DataFrame(np.sort(df[columns_N], axis=1), columns=columns_N)
    if columns_B:
        df[columns_B] = pd.DataFrame(np.sort(df[columns_B], axis=1), columns=columns_B)


for game in lst_games:
    # Load CSV
    df_csv_full = pd.read_csv('data/loto_full.csv')
    df_csv_latest = pd.read_csv('data/latest.csv', delimiter = ";")
    print(df_csv_full.shape)
    print(df_csv_latest.shape)

    print(df_csv_latest.sample(10))

    only_last_draw = True
    if only_last_draw:
        df_csv_latest['annee_numero_de_tirage'] = df_csv_latest['annee_numero_de_tirage'][:1]

    df_csv_latest['annee_numero_de_tirage'] = df_csv_latest['annee_numero_de_tirage'].apply(convert_numero_tirage)

    df = pd.concat([df_csv_latest, df_csv_full], ignore_index=True)
    df = df[::-1]
    cols = [df_csv_full.columns.to_list()[0]] + [df_csv_full.columns.to_list()[2]] + df_csv_full.columns.to_list()[4:10]
    df = df[cols]

    df = rename_columns(df)

    df['date'] = pd.to_datetime(df['date'], format = "%d/%m/%Y")
    df.reset_index(drop=True, inplace=True)

    sort_numbers(df, columns_N)

    df.to_csv("data/loto_full.csv", index=False)


