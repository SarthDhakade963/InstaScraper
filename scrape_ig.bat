@echo off
REM ================================
REM Instagram Metadata Scraper
REM Change ONLY the TARGET variable
REM ================================

SET LOGIN_USER=iaintknowbody
SET TARGET=trendingtravel

echo.
echo 🚀 Scraping public account: %TARGET%
echo 🔐 Using login: %LOGIN_USER%
echo.

python -m instaloader %TARGET% ^
  --login %LOGIN_USER% ^
  --no-pictures ^
  --no-videos ^
  --no-video-thumbnails ^
  --no-profile-pic ^
  --no-compress-json

echo.
echo ✅ Finished scraping %TARGET%
pause
