@echo off
REM ============================================================
REM  PUBLISH TO GITHUB - Mrsingh1012
REM  Double-click this file OR run from Command Prompt
REM ============================================================

echo.
echo ============================================================
echo   90-Day Agentic AI Roadmap - GitHub Publisher
echo   For: github.com/Mrsingh1012
echo ============================================================
echo.
echo STEP 1: Get your GitHub Personal Access Token
echo.
echo   1. Browser will open now...
echo   2. Login with your GitHub account (Mrsingh1012)
echo   3. Token settings:
echo      - Note: Agentic AI Roadmap
echo      - Expiration: 30 days
echo      - Scopes: tick the TOP checkbox "repo"
echo   4. Click "Generate token" (green button at bottom)
echo   5. COPY the token (ghp_xxxx...)
echo.

start https://github.com/settings/tokens/new?description=Agentic-AI-Roadmap^&scopes=repo

echo.
set /p TOKEN=Paste your token here and press ENTER: 

if "%TOKEN%"=="" (
    echo ERROR: No token provided!
    pause
    exit /b 1
)

echo.
echo [1/4] Creating GitHub repository...
curl -s -X POST ^
  -H "Authorization: token %TOKEN%" ^
  -H "Content-Type: application/json" ^
  https://api.github.com/user/repos ^
  -d "{\"name\":\"agentic-ai-roadmap-2026\",\"description\":\"90-Day Agentic AI Fresher Job Roadmap 2026 | Hindi+English | LangChain LangGraph RAG MCP Python | Free 80+ Page PDF\",\"private\":false,\"auto_init\":false}"

echo.
echo [2/4] Setting up git...
git config user.name "Mrsingh1012"
git config user.email "anandsingh8496@gmail.com"
git remote remove origin 2>nul
git remote add origin https://Mrsingh1012:%TOKEN%@github.com/Mrsingh1012/agentic-ai-roadmap-2026.git

echo.
echo [3/4] Pushing PDF and all files to GitHub...
git push -u origin main --force

if %ERRORLEVEL% NEQ 0 (
    echo.
    echo ERROR: Push failed. Please check your token has "repo" scope.
    pause
    exit /b 1
)

echo.
echo [4/4] Adding repository topics...
curl -s -X PUT ^
  -H "Authorization: token %TOKEN%" ^
  -H "Accept: application/vnd.github.mercy-preview+json" ^
  -H "Content-Type: application/json" ^
  https://api.github.com/repos/Mrsingh1012/agentic-ai-roadmap-2026/topics ^
  -d "{\"names\":[\"agentic-ai\",\"langchain\",\"langgraph\",\"python\",\"rag\",\"llm\",\"freshers\",\"india\",\"ai-engineer\",\"roadmap\",\"mcp\",\"openai\",\"interview-questions\",\"generative-ai\"]}"

echo.
echo ============================================================
echo   SUCCESS! Your project is now LIVE on GitHub!
echo ============================================================
echo.
echo   Repo : https://github.com/Mrsingh1012/agentic-ai-roadmap-2026
echo   PDF  : https://github.com/Mrsingh1012/agentic-ai-roadmap-2026/blob/main/90_Day_Agentic_AI_Fresher_Roadmap_2026.pdf
echo.
echo   Opening repo in browser...
start https://github.com/Mrsingh1012/agentic-ai-roadmap-2026

echo.
echo   Share on LinkedIn:
echo   "I just published a FREE 80+ page Agentic AI Roadmap for freshers!"
echo   Link: https://github.com/Mrsingh1012/agentic-ai-roadmap-2026
echo.
pause
