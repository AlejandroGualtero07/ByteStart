#!/bin/bash
echo "Activando entorno virtual..."
source venv/bin/activate

echo "Instalando dependencias..."
pip install -r requirements.txt

echo "Iniciando servidor Flask..."
python app.py