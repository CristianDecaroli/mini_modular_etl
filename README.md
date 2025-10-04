# ETL Modularizado
Este proyecto implementa un proceso ETL (Extract, Transform, Load) modularizado utilizando Python. El objetivo es extraer datos de una fuente, más precisamente desde seaborn, que ofrece un dataset llamado "tips", transformarlos según ciertas reglas y luego cargarlos en un destino final, todo ello de manera estructurada y organizada.

## Estructura del Proyecto
La estructura del proyecto está organizada en varios módulos para facilitar el mantenimiento y la escalabilidad:

```plain
etl_modularizado/
│
├── extract/
│ └── extract.py
│
├── transform/
│ └── transform.py
│
├── load/
│ └── load.py
│
├── main.py
│
├── graphs/
│
├── output.csv
│
└── requirements.txt
```

- `extract/`: Contiene el módulo de extracción de datos.
- `transform/`: Contiene el módulo de transformación de datos.
- `load/`: Contiene el módulo de carga de datos.
- `main.py`: Script principal que orquesta el proceso ETL.
- `graphs/`: Carpeta donde se guardan los gráficos generados (se crea automáticamente al ejecutar `main.py`).
- `output.csv`: Archivo donde se guardan los datos transformados (se crea automáticamente al ejecutar `main.py`).
- `requirements.txt`: Archivo que lista las dependencias del proyecto.

## Requisitos
- Python 3.x
- Bibliotecas listadas en `requirements.txt`

## Instalación
1. Descarga o clona el repositorio.
2. Navega al directorio del proyecto /etl_modularizado.
3. Instala las dependencias utilizando pip:

```
pip install -r requirements.txt
```
   
## Uso
Para ejecutar el proceso ETL, simplemente corre el script `main.py`:

```
python main.py
```

Esto ejecutará las funciones de extracción, transformación y carga en secuencia.