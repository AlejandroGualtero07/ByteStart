@echo off
echo Activando entorno virtual...
venv\Scripts\activate

echo Instalando dependencias...
pip install -r requirements.txt

echo Iniciando servidor Flask...
python app.py

pause