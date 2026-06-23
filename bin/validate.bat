@echo off
REM Super-Human Validation Pipeline — Windows launcher
REM Usage: validate.bat [--fix] [--strict]

python "%~dp0validate.py" %*
