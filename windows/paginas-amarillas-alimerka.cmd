@echo off
rem Lanzador Windows para paginas amarillas alimerka (delega en el .ps1 de esta carpeta)
setlocal
powershell -ExecutionPolicy Bypass -File "%~dp0paginas-amarillas-alimerka.ps1" %*
exit /b %ERRORLEVEL%
