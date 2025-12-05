# Dockerfile completo ubicado en /backEnd/

FROM python:3.11-slim

ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1

# Directorio de trabajo: /app (dentro del contenedor)
WORKDIR /app

# Instalar dependencias del sistema para mysqlclient
RUN apt-get update && apt-get install -y pkg-config default-libmysqlclient-dev gcc && rm -rf /var/lib/apt/lists/*

# Copiar dependencias y forzar instalación para cacheo
COPY requirements.txt /app/
RUN pip install --no-cache-dir -r requirements.txt

# Copiar el resto del código (incluyendo manage.py, main_app, etc.)
COPY . /app/

EXPOSE 8100

# El comando de inicio apunta a la configuración WSGI de tu proyecto.
CMD ["gunicorn", "--bind", "0.0.0.0:8100", "main_app.wsgi"]