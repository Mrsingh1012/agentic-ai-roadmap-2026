@echo off
REM Usage: push_to_github.bat YOUR_GITHUB_USERNAME YOUR_PAT_TOKEN
REM Example: push_to_github.bat anandsingh8496 ghp_xxxxxxxxxxxxxx

SET USERNAME=%1
SET TOKEN=%2
SET REPO_NAME=agentic-ai-roadmap-2026

IF "%USERNAME%"=="" (
    echo ERROR: Please provide your GitHub username!
    echo Usage: push_to_github.bat YOUR_USERNAME YOUR_PAT_TOKEN
    pause
    exit /b 1
)

IF "%TOKEN%"=="" (
    echo ERROR: Please provide your GitHub Personal Access Token!
    echo Usage: push_to_github.bat YOUR_USERNAME YOUR_PAT_TOKEN
    pause
    exit /b 1
)

echo.
echo ============================================================
echo   Publishing 90-Day Agentic AI Roadmap to GitHub
echo ============================================================
echo   Username : %USERNAME%
echo   Repo     : %REPO_NAME%
echo ============================================================
echo.

REM Step 1: Create the repo on GitHub via API
echo [1/4] Creating GitHub repository...
curl -s -X POST ^
  -H "Authorization: token %TOKEN%" ^
  -H "Accept: application/vnd.github.v3+json" ^
  -H "Content-Type: application/json" ^
  https://api.github.com/user/repos ^
  -d "{\"name\":\"%REPO_NAME%\",\"description\":\"90-Day Agentic AI Fresher Job Roadmap 2026 - Complete Hindi+English Guide | LangChain LangGraph RAG MCP Python | Free PDF\",\"private\":false,\"has_issues\":true,\"has_wiki\":false,\"auto_init\":false}" > repo_response.txt

type repo_response.txt | findstr "full_name" >nul
IF %ERRORLEVEL% EQU 0 (
    echo     [OK] Repository created successfully!
) ELSE (
    type repo_response.txt | findstr "already exists" >nul
    IF %ERRORLEVEL% EQU 0 (
        echo     [OK] Repository already exists, continuing...
    ) ELSE (
        echo     [INFO] Repo response:
        type repo_response.txt
    )
)
del repo_response.txt 2>nul

REM Step 2: Set remote URL with credentials
echo [2/4] Configuring git remote...
git remote remove origin 2>nul
git remote add origin https://%USERNAME%:%TOKEN%@github.com/%USERNAME%/%REPO_NAME%.git
echo     [OK] Remote configured!

REM Step 3: Push to GitHub
echo [3/4] Pushing files to GitHub...
git push -u origin main --force
IF %ERRORLEVEL% EQU 0 (
    echo     [OK] Files pushed successfully!
) ELSE (
    echo     [ERROR] Push failed. Check your credentials.
    pause
    exit /b 1
)

REM Step 4: Add topics/tags to the repo
echo [4/4] Adding repository topics...
curl -s -X PUT ^
  -H "Authorization: token %TOKEN%" ^
  -H "Accept: application/vnd.github.mercy-preview+json" ^
  -H "Content-Type: application/json" ^
  https://api.github.com/repos/%USERNAME%/%REPO_NAME%/topics ^
  -d "{\"names\":[\"agentic-ai\",\"langchain\",\"langgraph\",\"python\",\"rag\",\"llm\",\"freshers\",\"india\",\"ai-engineer\",\"roadmap\",\"mcp\",\"openai\",\"generative-ai\",\"interview-questions\"]}" > nul

echo.
echo ============================================================
echo   SUCCESS! Your project is now LIVE on GitHub!
echo ============================================================
echo.
echo   Repository URL:
echo   https://github.com/%USERNAME%/%REPO_NAME%
echo.
echo   PDF Direct Link:
echo   https://github.com/%USERNAME%/%REPO_NAME%/blob/main/90_Day_Agentic_AI_Fresher_Roadmap_2026.pdf
echo.
echo   Share this link on LinkedIn, WhatsApp, Twitter!
echo ============================================================
echo.

REM Open the repo in browser
start https://github.com/%USERNAME%/%REPO_NAME%

pause
