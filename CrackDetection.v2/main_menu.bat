@echo off 
chcp 65001 
title Crack Detection System - Главное меню 
 
:menu 
cls 
echo =============================================== 
echo    CRACK DETECTION SYSTEM - ГЛАВНОЕ МЕНЮ 
echo =============================================== 
echo. 
echo 1. 🚀 Проверка системы и GPU 
echo 2. 🧠 Обучение модели 
echo 3. 🔍 Детекция трещин 
echo 4. 🔧 Исправить пути данных 
echo 5. 📁 Создать тестовую структуру 
echo 6. 📊 Просмотр результатов 
echo 7. 📁 Открыть папку проекта 
echo 8. ❌ Выход 
echo. 
set /p choice="Выберите действие [1-8]: " 
 
if "%choice%"=="1" start check_gpu.bat 
if "%choice%"=="2" start train_model.bat 
if "%choice%"=="3" start detect_cracks.bat 
if "%choice%"=="4" start fix_paths.bat 
if "%choice%"=="5" start create_sample_data.bat 
if "%choice%"=="6" explorer detection_results 
if "%choice%"=="7" explorer . 
if "%choice%"=="8" exit 
goto menu 
