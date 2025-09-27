
import pandas as pd
import numpy as np
import re

def load_csv(path, **kwargs):
    """Carga un CSV como DataFrame de pandas. Devuelve DataFrame."""
    return pd.read_csv(path, dtype=str, **kwargs)

def handle_nulls(df, strategy='drop', fill_value=None, subset=None):
    """
    Manejo básico de valores nulos.
    - strategy: 'drop', 'fill' o 'custom'
    - fill_value: valor para fillna (si strategy=='fill')
    - subset: columnas para considerar en dropna
    """
    df = df.copy()
    if strategy == 'drop':
        return df.dropna(subset=subset)
    elif strategy == 'fill':
        return df.fillna(fill_value)
    elif strategy == 'custom':
        # ejemplo: reemplazar 'null' o 'NULL' string por np.nan y luego fillna con fill_value
        df = df.replace(r'^\s*(null|NULL|NaN)\s*$', np.nan, regex=True)
        return df.fillna(fill_value)
    else:
        raise ValueError("strategy debe ser 'drop', 'fill' o 'custom'")

def standardize_text(df, cols):
    """
    Estandariza columnas de texto: strip, lower, collapse spaces.
    cols: lista de columnas o str
    """
    df = df.copy()
    if isinstance(cols, str):
        cols = [cols]
    for c in cols:
        if c in df.columns:
            df[c] = df[c].astype(str).fillna('')
            # quitar espacios al inicio/fin y colapsar espacios múltiples
            df[c] = df[c].str.strip().replace(r'\s+', ' ', regex=True)
            # pasar a minúsculas
            df[c] = df[c].str.lower()
    return df

def clean_currency_column(df, col):
    """
    Limpia símbolos de moneda en columna y convierte a float.
    Ejemplo: '$25.00' -> 25.0, '25' -> 25.0, 'NULL'/'null' -> np.nan
    """
    df = df.copy()
    if col not in df.columns:
        return df
    # reemplazar strings nulos por NaN
    df[col] = df[col].replace(r'^\s*(null|NULL|NaN)\s*$', np.nan, regex=True)
    # eliminar cualquier caracter que no sea dígito o punto o signo menos
    df[col] = df[col].astype(str).str.replace(r'[^0-9\.-]', '', regex=True)
    df[col] = df[col].replace('', np.nan)
    df[col] = df[col].astype(float)
    return df

def to_numeric(df, col, errors='coerce'):
    df = df.copy()
    df[col] = pd.to_numeric(df[col], errors=errors)
    return df

def normalize_warehouse(df, col):
    """
    Ejemplo de limpieza específica: estandarizar nombres de bodega
    """
    df = df.copy()
    if col not in df.columns:
        return df
    df[col] = df[col].astype(str).str.strip().str.lower().replace({
        'bodega centro':'centro',
        'bodega norte':'norte',
        'bodega sur':'sur',
        'bodega centro':'centro',
        'bodega norte':'norte',
        'bodega sur':'sur',
        'bodega norte':'norte'
    })
    return df
