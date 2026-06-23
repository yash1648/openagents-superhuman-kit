@echo off
REM Super-Human Workflow Composer — Windows launcher
REM Usage: composer.bat <plan-file> [--dry-run]

python "%~dp0composer.py" %*
