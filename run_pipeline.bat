@echo off
chcp 65001 > nul
echo ============================================================
echo PIPELINE DE ENRIQUECIMENTO DE JOGOS
echo ============================================================
echo.

REM Verifica se Python está instalado
python --version > nul 2>&1
if %errorlevel% neq 0 (
    echo [ERRO] Python não encontrado!
    echo Por favor, instale Python 3.7 ou superior.
    echo Download: https://www.python.org/downloads/
    pause
    exit /b 1
)

echo [OK] Python encontrado
echo.

REM Verifica se as dependências estão instaladas
python -c "import requests" > nul 2>&1
if %errorlevel% neq 0 (
    echo Instalando dependências...
    pip install -r requirements.txt
    echo.
)

REM Menu
:menu
echo ============================================================
echo MENU PRINCIPAL
echo ============================================================
echo.
echo 1. Configurar pipeline (primeira vez)
echo 2. Testar com 5 jogos
echo 3. Executar pipeline completo
echo 4. Sair
echo.
set /p choice="Escolha uma opção (1-4): "

if "%choice%"=="1" goto config
if "%choice%"=="2" goto test
if "%choice%"=="3" goto run
if "%choice%"=="4" goto end
echo.
echo Opção inválida!
echo.
goto menu

:config
echo.
echo Executando configuração...
echo.
python setup_pipeline.py
echo.
pause
goto menu

:test
echo.
echo Executando teste com 5 jogos...
echo.
python test_pipeline.py
echo.
pause
goto menu

:run
echo.
echo Executando pipeline completo...
echo.
python game_enrichment_pipeline.py
echo.
pause
goto menu

:end
echo.
echo Até logo!
exit /b 0
