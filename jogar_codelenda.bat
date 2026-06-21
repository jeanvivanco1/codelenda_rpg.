@echo off
title CodeLenda RPG - Inicializador
cls

:: ==================================================
:: CONFIGURAÇÃO DA CHAVE DA API
:: Substitua 'SUA_CHAVE_AQUI' pela sua chave real da Anthropic
:: ==================================================
set ANTHROPIC_API_KEY=SUA_CHAVE_AQUI

echo ==================================================
echo        INICIALIZANDO CODELENDA RPG...
echo ==================================================
echo.

:: Verifica se o Python está instalado
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERRO] Python nao encontrado! Por favor, instale o Python 3.
    pause
    exit
)

:: Executa o jogo
python main.py

echo.
echo ==================================================
echo        JOGO FINALIZADO. ATE A PROXIMA!
echo ==================================================
pause
