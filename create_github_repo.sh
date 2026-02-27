#!/bin/bash

echo "╔══════════════════════════════════════════════════════════════╗"
echo "║                                                              ║"
echo "║   Creating GitHub Repository: stable-diffusion-local        ║"
echo "║                                                              ║"
echo "╚══════════════════════════════════════════════════════════════╝"
echo ""

# Check if gh CLI is installed
if command -v gh &> /dev/null; then
    echo "✅ GitHub CLI found! Creating repository..."
    echo ""
    
    # Create repository using GitHub CLI
    gh repo create peymankhp/stable-diffusion-local \
        --public \
        --description "Local Stable Diffusion setup with web UI and API server - No safety checker" \
        --source=. \
        --remote=origin \
        --push
    
    if [ $? -eq 0 ]; then
        echo ""
        echo "✅ SUCCESS! Repository created and code pushed!"
        echo ""
        echo "🌐 Your repository: https://github.com/peymankhp/stable-diffusion-local"
        echo ""
    else
        echo ""
        echo "❌ Failed to create repository with gh CLI"
        echo "Please create manually (see instructions below)"
    fi
else
    echo "ℹ️  GitHub CLI not found. Please create repository manually:"
    echo ""
    echo "📋 MANUAL STEPS:"
    echo "────────────────────────────────────────────────────────────"
    echo ""
    echo "1. Open your browser and go to:"
    echo "   https://github.com/new"
    echo ""
    echo "2. Fill in the form:"
    echo "   • Repository name: stable-diffusion-local"
    echo "   • Description: Local Stable Diffusion setup with web UI and API server"
    echo "   • Visibility: Public (or Private if you prefer)"
    echo "   • ❌ DO NOT check 'Initialize with README'"
    echo "   • ❌ DO NOT add .gitignore"
    echo "   • ❌ DO NOT add license"
    echo ""
    echo "3. Click 'Create repository'"
    echo ""
    echo "4. After creation, run this command:"
    echo "   git push -u origin master"
    echo ""
    echo "5. Enter your credentials when prompted:"
    echo "   • Username: peymankhp"
    echo "   • Password: Your Personal Access Token"
    echo ""
    echo "📝 Get Personal Access Token:"
    echo "   https://github.com/settings/tokens"
    echo "   • Click 'Generate new token (classic)'"
    echo "   • Select 'repo' scope"
    echo "   • Copy the token and use it as password"
    echo ""
fi

echo "════════════════════════════════════════════════════════════════"
