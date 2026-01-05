@echo off
echo ========================================
echo   Spam Mail Classifier - Deployment
echo ========================================
echo.

echo Step 1: Initializing Git repository...
git init

echo.
echo Step 2: Adding all files to Git...
git add .

echo.
echo Step 3: Creating initial commit...
git commit -m "Initial commit - Spam Mail Classifier with Gmail Integration"

echo.
echo ========================================
echo   Git repository initialized!
echo ========================================
echo.
echo Next Steps:
echo 1. Create a GitHub repository at https://github.com/new
echo 2. Run: git remote add origin https://github.com/YOUR-USERNAME/REPO-NAME.git
echo 3. Run: git push -u origin main
echo 4. Then deploy to Render.com following DEPLOYMENT_GUIDE.txt
echo.
pause
