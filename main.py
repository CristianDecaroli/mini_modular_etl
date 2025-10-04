from extract.extract import extract_data
from transform.transform import transform_data
from load.load import load_data, save_graphs

def main():
    data = extract_data()
    transformed = transform_data(data)
    load_data(transformed)
    save_graphs(transformed)

if __name__ == "__main__":
    main()

'''
Este modulo es el orquestador del flujo ETL:

Extrae los datos usando extract_data().

Transforma los datos usando transform_data().

Carga los datos en un CSV con load_data().

Genera gráficos con save_graphs().

Todo está modularizado: cada archivo tiene una responsabilidad clara.
'''