# 1. Usamos una imagen base oficial que ya tiene Python
FROM python:3.10-slim

# 2. Copiamos el archivo fuente Python (conversor.py) dentro del contenedor
COPY conversor.py .
COPY constantes.py .

# 3. Indicamos qué comando ejecutar al iniciar el contenedor
CMD ["python3", "conversor.py"]
