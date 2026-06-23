@echo off
REM Super-Human Agent Generator — Windows launcher
REM Usage: agent-gen.bat <name> <category> [--force]

python "%~dp0agent_gen.py" %*
