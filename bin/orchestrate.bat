@echo off
REM Super-Human Orchestrator — Windows launcher
REM Usage: orchestrate.bat <goal> [--type code|debug|research|arch]

python "%~dp0orchestrate" %*
