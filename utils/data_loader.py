
import streamlit as st
import pandas as pd




@st.cache_data
def load_data_loto():
    df = pd.read_csv('data/loto_full.csv')
    return df

# @st.cache_data
# def load_data_euromillions():
#     df = pd.read_csv('data/euromillions_full.csv')
#     return df



if __name__ == '__main__':
    df_loto = load_data_loto()
    print(df_loto.shape)