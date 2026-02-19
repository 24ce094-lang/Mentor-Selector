@echo off
REM ============================================================
REM MentorPath Scraper - Windows Batch Script
REM ============================================================
REM
REM This script provides easy commands to run the scraper on Windows
REM
REM Usage:
REM   run.bat                    - Run all scrapers
REM   run.bat mentors            - Run mentors scraper only
REM   run.bat list               - List available scrapers
REM   run.bat help               - Show this help

setlocal enabledelayedexpansion

REM Color codes
set "GREEN=[92m"
set "YELLOW=[93m"
set "RED=[91m"
set "RESET=[0m"

if "%1"=="" (
    echo.
    echo %GREEN%=== MentorPath Scraper - Run All Scrapers ===%RESET%
    echo.
    python run_all_scrapers.py
    goto end
)

if "%1"=="mentors" (
    echo.
    echo %GREEN%=== MentorPath Scraper - Mentors Only ===%RESET%
    echo.
    python run_all_scrapers.py --scraper mentors
    goto end
)

if "%1"=="list" (
    echo.
    echo %GREEN%=== Available Scrapers ===%RESET%
    echo.
    python run_all_scrapers.py --list
    goto end
)

if "%1"=="help" (
    echo.
    echo %GREEN%MentorPath Scraper - Quick Start%RESET%
    echo.
    echo Usage:
    echo   run.bat                    Run all scrapers
    echo   run.bat mentors            Run mentors scraper only
    echo   run.bat list               List available scrapers
    echo   run.bat no-pipeline        Run without data pipeline
    echo   run.bat help               Show this help
    echo.
    echo Full documentation: SCRAPER_WORKFLOW.md
    echo.
    goto end
)

if "%1"=="no-pipeline" (
    echo.
    echo %GREEN%=== MentorPath Scraper - Collection Only ===%RESET%
    echo.
    python run_all_scrapers.py --no-pipeline
    goto end
)

REM Unknown command
echo %RED%Unknown command: %1%RESET%
echo Run 'run.bat help' for usage information.
exit /b 1

:end
