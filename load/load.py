import os
import matplotlib.pyplot as plt
import seaborn as sns

def load_data(df, path="output.csv"):
    df.to_csv(path, index=False)
    print(f"Datos cargados en {path}")

def save_graphs(df):
    # Crear directorio graphs si no existe
    os.makedirs("graphs", exist_ok=True)

    # Gráfico 1: relación entre total_bill y tip
    plt.figure()
    sns.scatterplot(x="total_bill", y="tip", data=df)
    plt.title("Relación entre Total y Propina")
    plt.savefig("graphs/scatter_total_tip.png")
    plt.close()

    # Gráfico 2: boxplot de propinas por día
    plt.figure()
    sns.boxplot(x="day", y="tip", data=df)
    plt.title("Distribución de propinas por día")
    plt.savefig("graphs/boxplot_tips_day.png")
    plt.close()

    print("Gráficos guardados en carpeta 'graphs/'")

'''
Este módulo se encarga de la carga de datos y generación de gráficos (la L de ETL).

load_data(df): 
- Guarda el DataFrame transformado en un archivo CSV (output.csv) en la raíz del proyecto.
- Es la “carga” de los datos a un destino.

save_graphs(df):
- Crea un directorio graphs/ si no existe.
- Genera dos gráficos:
    - Scatterplot: relación entre total_bill y tip.
    - Boxplot: distribución de propinas por día.
- Los guarda como imágenes .png en la carpeta graphs/
'''