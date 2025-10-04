def transform_data(df):
    # Agregar columna con el total (factura + propina)
    df["total"] = df["total_bill"] + df["tip"]

    # Ejemplo: filtrar solo cenas (Dinner)
    df = df[df["time"] == "Dinner"]
    return df

'''
Este módulo realiza la transformación de los datos (la T de ETL).

Agrega una nueva columna total que es la suma de la factura (total_bill) más la propina (tip).

Filtra el dataset para quedarse solo con las filas correspondientes a la cena (time == "Dinner").

Devuelve un DataFrame transformado, listo para cargar o analizar.
'''
