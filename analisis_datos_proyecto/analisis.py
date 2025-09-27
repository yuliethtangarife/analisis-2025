
from preprocess import load_csv, handle_nulls, standardize_text, clean_currency_column, to_numeric, normalize_warehouse
import pandas as pd

def main():
    # Cargar datos
    products = load_csv('data/products.csv')
    shipments = load_csv('data/shipments.csv')

    # Manejar cadenas 'null' y 'NULL' y convertir a NaN
    products = products.replace(r'^\s*(null|NULL|NaN)\s*$', pd.NA, regex=True)
    shipments = shipments.replace(r'^\s*(null|NULL|NaN)\s*$', pd.NA, regex=True)

    # Estandarizar texto (nombres y categorías y status y warehouse)
    products = standardize_text(products, ['name','category'])
    shipments = standardize_text(shipments, ['status','warehouse'])

    # Limpieza específica: precio -> float, stock -> numeric
    products = clean_currency_column(products, 'price')
    products = to_numeric(products, 'stock')

    # Normalizar nombres de bodega
    shipments = normalize_warehouse(shipments, 'warehouse')

    # Convertir units a numeric
    shipments = to_numeric(shipments, 'units')

    # Merge: unir shipments con productos para añadir info de categoria/nombre
    df = shipments.merge(products, how='left', on='product_id', suffixes=('_ship','_prod'))

    print("===== Respuestas del análisis =====\\n")

    # 1. Análisis de frecuencia: producto con más registros (por shipments)
    top_product = df['product_id'].value_counts(dropna=True).idxmax()
    top_count = df['product_id'].value_counts(dropna=True).max()
    top_name = df.loc[df['product_id']==top_product, 'name'].iloc[0] if pd.notna(top_product) else 'N/A'
    print(f"1) Producto con más registros en envíos: {top_product} - {top_name} (cantidad de envíos: {top_count})\\n")

    # 2. Análisis de agregación: total de unidades por bodega (warehouse)
    total_by_warehouse = df.groupby('warehouse')['units'].sum().sort_values(ascending=False)
    print("2) Total de unidades por bodega:")
    print(total_by_warehouse.to_string(), "\\n")

    # 3. Filtrado y conteo: ¿Cuántos envíos están en estado 'Retrasado' ? (considerar variantes)
    retrasado_variants = ['retrasado','retraso','delay','delayed']
    count_retrasados = df[df['status'].str.contains('retras', na=False)].shape[0]
    print(f"3) Cantidad de envíos con estado relacionado a 'Retrasado': {count_retrasados}\\n")

    # Additional useful outputs for the project
    # Productos con stock faltante
    missing_stock = products[products['stock'].isna()][['product_id','name','stock']]
    print("Productos con stock faltante (mostrar hasta 10):")
    if not missing_stock.empty:
        print(missing_stock.to_string(index=False))
    else:
        print("Ninguno\\n")

    # Mostrar algunos problemas detectados en merge (productos sin info)
    missing_product_info = df[df['name'].isna()][['shipment_id','product_id','warehouse','units','status']]
    if not missing_product_info.empty:
        print("\\nEnvíos con product_id sin información en products.csv (muestra hasta 10):")
        print(missing_product_info.to_string(index=False))
    else:
        print("\\nTodos los product_id en shipments tienen información en products.csv.\\n")

if __name__ == '__main__':
    main()
