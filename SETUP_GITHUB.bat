@echo off
echo ============================================================
echo   STEP 1: Create GitHub Personal Access Token (PAT)
echo ============================================================
echo.
echo 1. Open this URL in your browser:
echo    https://github.com/settings/tokens/new
echo.
echo 2. Login with: anandsingh8496@gmail.com
echo.
echo 3. Token settings:
echo    - Note: "Agentic AI Roadmap Publish"
echo    - Expiration: 90 days
echo    - Scopes: Check [x] repo  (that's all you need!)
echo.
echo 4. Click "Generate token"
echo.
echo 5. COPY the token (starts with ghp_...)
echo    WARNING: You can only see it ONCE!
echo.
echo ============================================================
echo   STEP 2: Run the push script
echo ============================================================
echo.
echo After getting your token, run:
echo    push_to_github.bat YOUR_GITHUB_USERNAME YOUR_TOKEN
echo.
echo Example:
echo    push_to_github.bat anandsingh8496 ghp_xxxxxxxxxxxx
echo.
pause
