# Imagen de python
FROM python:latest

# Directorio de trabajo
WORKDIR /app

# Copia el código al contenedor
COPY servidor.py /app/

# Puerto a exponer
EXPOSE 8000

# Ejecutar el servidor automáticamente
CMD ["python", "servidor.py"]