@echo off
echo ============================================
echo     Iniciando servidor Flask...
echo ============================================

REM Activar entorno virtual si corresponde
REM call venv\Scripts\activate

REM Ejecutar Flask en segundo plano
start /B python app.py

REM Esperar unos segundos para que el servidor arranque (ajusta si es necesario)
timeout /T 3 /NOBREAK >nul

REM Abrir navegador cuando el servidor ya debe estar corriendo
::start "" http://127.0.0.1:5000/

REM Esperar que se cierre el servidor manualmente
pause
