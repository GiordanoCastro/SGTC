import pandas as pd

def normalize_rut(value):
    if pd.isna(value):
        return ''
    return str(value).replace('.', '').replace('-', '').strip()


def read_excel(path):
    return pd.read_excel(path)


def read_csv(path):
    return pd.read_csv(path, sep=None, engine='python')


def preview_columns(path):
    if path.endswith('.csv'):
        df = read_csv(path)
    else:
        df = read_excel(path)
    return list(df.columns)
