@echo off
REM Super-Human Agent Harness — Windows launcher
REM Usage: harness.bat plan <goal> [--type code|debug|research|arch]

python "%~dp0harness" %*
