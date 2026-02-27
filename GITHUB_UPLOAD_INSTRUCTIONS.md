# GitHub Upload Instructions

## 📤 How to Upload This Project to GitHub

### Step 1: Create a New Repository on GitHub

1. Go to [GitHub](https://github.com)
2. Click the **"+"** icon in the top right
3. Select **"New repository"**
4. Fill in the details:
   - **Repository name**: `stable-diffusion-local` (or your preferred name)
   - **Description**: "Local Stable Diffusion setup with web UI and API server"
   - **Visibility**: Choose **Public** or **Private**
   - **DO NOT** initialize with README (we already have one)
5. Click **"Create repository"**

### Step 2: Connect Your Local Repository

GitHub will show you commands. Use these:

```bash
# Navigate to your project
cd /Users/peimanparsa/stable-diffusion-webui

# Add GitHub as remote (replace YOUR_USERNAME and REPO_NAME)
git remote add origin https://github.com/YOUR_USERNAME/REPO_NAME.git

# Verify remote was added
git remote -v
```

### Step 3: Push to GitHub

```bash
# Push your code to GitHub
git push -u origin master
```

If prompted for credentials:
- **Username**: Your GitHub username
- **Password**: Use a **Personal Access Token** (not your password)

### Step 4: Create Personal Access Token (If Needed)

If you don't have a token:

1. Go to GitHub → Settings → Developer settings → Personal access tokens → Tokens (classic)
2. Click **"Generate new token"** → **"Generate new token (classic)"**
3. Give it a name: "Stable Diffusion Upload"
4. Select scopes: Check **"repo"** (full control of private repositories)
5. Click **"Generate token"**
6. **COPY THE TOKEN** (you won't see it again!)
7. Use this token as your password when pushing

### Alternative: Use SSH

If you prefer SSH:

```bash
# Check if you have SSH key
ls -la ~/.ssh

# If not, generate one
ssh-keygen -t ed25519 -C "peymankhparsa@gmail.com"

# Add to ssh-agent
eval "$(ssh-agent -s)"
ssh-add ~/.ssh/id_ed25519

# Copy public key
cat ~/.ssh/id_ed25519.pub

# Add to GitHub:
# GitHub → Settings → SSH and GPG keys → New SSH key
# Paste the key and save

# Change remote to SSH
git remote set-url origin git@github.com:YOUR_USERNAME/REPO_NAME.git

# Push
git push -u origin master
```

## 🔄 Quick Commands Reference

### Initial Setup (One Time)
```bash
cd /Users/peimanparsa/stable-diffusion-webui
git remote add origin https://github.com/YOUR_USERNAME/REPO_NAME.git
git push -u origin master
```

### Future Updates
```bash
# Make changes to your code
# Then:
git add .
git commit -m "Description of changes"
git push
```

## 📋 What's Being Uploaded

### ✅ Included Files
- `simple_sd_generator.py` - Command-line generator
- `webui_simple.py` - Web UI
- `sd_api_server.py` - API server
- `README.md` - Project documentation
- `STABLE_DIFFUSION_GUIDE.md` - Usage guide
- `OPEN_WEBUI_SETUP.md` - Open WebUI setup
- `COMPLETE_SETUP_GUIDE.md` - Complete guide
- `SAFETY_CHECKER_INFO.md` - Safety checker documentation
- `.gitignore` - Git ignore rules

### ❌ Excluded (via .gitignore)
- `venv/` - Virtual environment (users create their own)
- `models/` - Model files (too large, users download separately)
- `repositories/` - Cloned dependencies
- `*.png` - Generated images
- `ComfyUI/` - ComfyUI installation
- Other temporary and large files

## 🎯 Repository Structure on GitHub

```
your-repo/
├── README.md
├── .gitignore
├── simple_sd_generator.py
├── webui_simple.py
├── sd_api_server.py
├── STABLE_DIFFUSION_GUIDE.md
├── OPEN_WEBUI_SETUP.md
├── COMPLETE_SETUP_GUIDE.md
└── SAFETY_CHECKER_INFO.md
```

## 📝 Example: Complete Upload Process

```bash
# 1. Navigate to project
cd /Users/peimanparsa/stable-diffusion-webui

# 2. Add remote (replace with your details)
git remote add origin https://github.com/peimanparsa/stable-diffusion-local.git

# 3. Push to GitHub
git push -u origin master

# Enter your GitHub username and token when prompted
```

## 🔧 Troubleshooting

### Error: "remote origin already exists"
```bash
# Remove existing remote
git remote remove origin

# Add new remote
git remote add origin https://github.com/YOUR_USERNAME/REPO_NAME.git
```

### Error: "Authentication failed"
- Make sure you're using a Personal Access Token, not your password
- Token must have "repo" scope enabled
- Try SSH method instead

### Error: "Updates were rejected"
```bash
# Force push (only if you're sure)
git push -f origin master
```

### Large Files Warning
If you get warnings about large files:
```bash
# Check .gitignore is working
git status

# Remove large files from staging
git rm --cached path/to/large/file
```

## 📊 After Upload

### Verify Upload
1. Go to your GitHub repository URL
2. Check all files are present
3. Read the README to ensure it displays correctly

### Add Repository Description
1. Go to repository settings
2. Add description: "Local Stable Diffusion setup with web UI and API server"
3. Add topics: `stable-diffusion`, `image-generation`, `ai`, `python`, `gradio`

### Make Repository Public (Optional)
If you created it as private and want to make it public:
1. Go to Settings
2. Scroll to "Danger Zone"
3. Click "Change visibility"
4. Select "Make public"

## 🎉 Success!

Your project is now on GitHub! Share the URL:
```
https://github.com/YOUR_USERNAME/REPO_NAME
```

## 🔄 Keeping It Updated

When you make changes:

```bash
# Check what changed
git status

# Add changes
git add .

# Commit with message
git commit -m "Add new feature" 

# Push to GitHub
git push
```

---

**Your Stable Diffusion project is ready to share! 🚀**
