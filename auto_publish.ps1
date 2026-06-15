# ============================================================
# AUTO PUBLISH SCRIPT - 90-Day Agentic AI Roadmap to GitHub
# ============================================================
# HOW TO USE:
#   1. Open PowerShell (search "PowerShell" in Start Menu)
#   2. Run: cd "C:\Users\anand\.antigravity\agentic-ai-roadmap-2026"
#   3. Run: .\auto_publish.ps1
# ============================================================

Write-Host ""
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host "  90-Day Agentic AI Roadmap - GitHub Publisher" -ForegroundColor Yellow
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host ""

# Step 1: Get GitHub Username
Write-Host "STEP 1: Your GitHub Username" -ForegroundColor Green
Write-Host "  (Login at github.com and check your profile URL)" -ForegroundColor Gray
Write-Host ""
$USERNAME = Read-Host "  Enter your GitHub username"

if ([string]::IsNullOrWhiteSpace($USERNAME)) {
    Write-Host "ERROR: Username cannot be empty!" -ForegroundColor Red
    pause
    exit 1
}

# Step 2: Get PAT Token
Write-Host ""
Write-Host "STEP 2: GitHub Personal Access Token (PAT)" -ForegroundColor Green
Write-Host "  Go to: https://github.com/settings/tokens/new" -ForegroundColor Gray
Write-Host "  - Note: 'Agentic AI Roadmap'" -ForegroundColor Gray
Write-Host "  - Expiration: 30 days" -ForegroundColor Gray
Write-Host "  - Scopes: tick [repo] checkbox" -ForegroundColor Gray
Write-Host "  - Click 'Generate token' and copy it" -ForegroundColor Gray
Write-Host ""
Start-Process "https://github.com/settings/tokens/new?description=Agentic+AI+Roadmap&scopes=repo"
Start-Sleep -Seconds 2
$TOKEN = Read-Host "  Paste your token here (starts with ghp_)" -AsSecureString
$TOKEN_PLAIN = [Runtime.InteropServices.Marshal]::PtrToStringAuto(
    [Runtime.InteropServices.Marshal]::SecureStringToBSTR($TOKEN)
)

if ([string]::IsNullOrWhiteSpace($TOKEN_PLAIN)) {
    Write-Host "ERROR: Token cannot be empty!" -ForegroundColor Red
    pause
    exit 1
}

$REPO_NAME = "agentic-ai-roadmap-2026"

Write-Host ""
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host "  Publishing to: github.com/$USERNAME/$REPO_NAME" -ForegroundColor Yellow
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host ""

# Step 3: Create repository on GitHub via API
Write-Host "[1/5] Creating repository on GitHub..." -ForegroundColor Yellow
$headers = @{
    "Authorization" = "token $TOKEN_PLAIN"
    "Accept"        = "application/vnd.github.v3+json"
    "Content-Type"  = "application/json"
}
$body = @{
    name        = $REPO_NAME
    description = "90-Day Agentic AI Fresher Job Roadmap 2026 | Hindi+English Guide | LangChain LangGraph RAG MCP Python | Free 80+ Page PDF"
    private     = $false
    has_issues  = $true
    has_wiki    = $false
    auto_init   = $false
} | ConvertTo-Json

try {
    $response = Invoke-RestMethod -Uri "https://api.github.com/user/repos" `
        -Method POST -Headers $headers -Body $body -ErrorAction Stop
    Write-Host "    [OK] Repository '$REPO_NAME' created!" -ForegroundColor Green
    Write-Host "    URL: https://github.com/$USERNAME/$REPO_NAME" -ForegroundColor Gray
} catch {
    if ($_.Exception.Response.StatusCode -eq 422) {
        Write-Host "    [OK] Repository already exists - will push to it." -ForegroundColor Green
    } else {
        Write-Host "    [ERROR] Failed to create repo: $($_.Exception.Message)" -ForegroundColor Red
        pause
        exit 1
    }
}

# Step 4: Set git config
Write-Host "[2/5] Configuring git identity..." -ForegroundColor Yellow
git config user.name $USERNAME
git config user.email "anandsingh8496@gmail.com"
Write-Host "    [OK] Git identity set!" -ForegroundColor Green

# Step 5: Set remote with token
Write-Host "[3/5] Setting up git remote..." -ForegroundColor Yellow
git remote remove origin 2>$null
git remote add origin "https://$USERNAME`:$TOKEN_PLAIN@github.com/$USERNAME/$REPO_NAME.git"
Write-Host "    [OK] Remote configured!" -ForegroundColor Green

# Step 6: Push to GitHub
Write-Host "[4/5] Pushing all files to GitHub..." -ForegroundColor Yellow
Write-Host "    (PDF + Python Script + README + LICENSE)..." -ForegroundColor Gray
git push -u origin main --force
if ($LASTEXITCODE -eq 0) {
    Write-Host "    [OK] All files pushed successfully!" -ForegroundColor Green
} else {
    Write-Host "    [ERROR] Push failed. Check username/token." -ForegroundColor Red
    pause
    exit 1
}

# Step 7: Add repository topics
Write-Host "[5/5] Adding repository topics/tags..." -ForegroundColor Yellow
$topicsBody = @{
    names = @(
        "agentic-ai", "langchain", "langgraph", "python", "rag",
        "llm", "freshers", "india", "ai-engineer", "roadmap",
        "mcp", "openai", "generative-ai", "interview-questions"
    )
} | ConvertTo-Json

try {
    Invoke-RestMethod -Uri "https://api.github.com/repos/$USERNAME/$REPO_NAME/topics" `
        -Method PUT `
        -Headers @{
            "Authorization" = "token $TOKEN_PLAIN"
            "Accept"        = "application/vnd.github.mercy-preview+json"
            "Content-Type"  = "application/json"
        } `
        -Body $topicsBody | Out-Null
    Write-Host "    [OK] Topics added: agentic-ai, langchain, python, rag, freshers..." -ForegroundColor Green
} catch {
    Write-Host "    [INFO] Topics update skipped (non-critical)" -ForegroundColor Gray
}

# Success!
Write-Host ""
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host "  SUCCESS! Your project is LIVE on GitHub!" -ForegroundColor Green
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "  GitHub Repo  : https://github.com/$USERNAME/$REPO_NAME" -ForegroundColor Yellow
Write-Host "  PDF Link     : https://github.com/$USERNAME/$REPO_NAME/raw/main/90_Day_Agentic_AI_Fresher_Roadmap_2026.pdf" -ForegroundColor Yellow
Write-Host ""
Write-Host "  Share on LinkedIn:" -ForegroundColor Cyan
Write-Host "  'I just published a FREE 80+ page Agentic AI Roadmap for Indian freshers!" -ForegroundColor White
Write-Host "   90-day plan | Hindi+English | 8 Projects | 100 Interview Q&A'" -ForegroundColor White
Write-Host "   Link: https://github.com/$USERNAME/$REPO_NAME" -ForegroundColor White
Write-Host ""
Write-Host "  Opening your repo in browser..." -ForegroundColor Gray

Start-Sleep -Seconds 2
Start-Process "https://github.com/$USERNAME/$REPO_NAME"

Write-Host ""
Write-Host "  SECURITY TIP: After publishing, you can delete this PAT at:" -ForegroundColor DarkYellow
Write-Host "  https://github.com/settings/tokens" -ForegroundColor DarkYellow
Write-Host ""
Read-Host "  Press Enter to close"
