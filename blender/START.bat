@echo off
title Klerk render kit
cd /d "%~dp0"
if not exist "files\render.py" (
  echo.
  echo   Unzip the whole folder first: right-click the zip, choose "Extract All", then double-click START in the new folder.
  goto end
)
set "V=blender-5.3.1-windows-x64"
set "SUM=7545c1e6e505297e8ba63d2cd6939daeba6c90c91946a8f6b7ef741e334b8005"
if exist "blender\%V%\ok.txt" goto render
echo.
echo   First time only: fetching Blender, the free 3D program, from blender.org (about 400 MB). It stays inside this folder.
echo.
if not exist blender mkdir blender
if exist "blender\b.zip" certutil -hashfile "blender\b.zip" SHA256 | findstr /i "%SUM%" >nul && goto unpack
curl.exe -L --fail --retry 5 -C - -o "blender\b.zip" "https://download.blender.org/release/Blender5.3/%V%.zip"
if errorlevel 1 ( echo   The download failed. Check the internet and start again. & set "BAD=1" & goto end )
certutil -hashfile "blender\b.zip" SHA256 | findstr /i "%SUM%" >nul
if errorlevel 1 ( echo   The download is damaged. Start again. & del "blender\b.zip" & set "BAD=1" & goto end )
:unpack
echo   Unpacking...
tar.exe -xf "blender\b.zip" -C blender
if errorlevel 1 ( echo   Could not unpack. Is the disk full? It needs about 3 GB. & set "BAD=1" & goto end )
del "blender\b.zip"
echo ok> "blender\%V%\ok.txt"
:render
echo.
echo   Drawing. You can close this window whenever you want and start again later: finished pictures are kept.
"blender\%V%\blender.exe" -b --factory-startup --python-exit-code 1 -P "files\render.py" -- %*
if errorlevel 1 ( set "BAD=1" & echo. & echo   Something went wrong. Take a picture of this window and send it to Claude. & goto end )
if not defined KIT_NOPAUSE explorer .
:end
if not defined KIT_NOPAUSE pause
if defined BAD exit /b 1
