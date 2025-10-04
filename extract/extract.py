import seaborn as sns

def extract_data():
    return sns.load_dataset("tips")

'''
Este módulo se encarga de la extracción de datos (la E de ETL).

Usa el dataset tips de Seaborn, que contiene información de cuentas de un restaurante (total de la factura, propina, día, hora, sexo del cliente, etc.).

La función extract_data() devuelve un DataFrame de pandas con toda la información.
'''