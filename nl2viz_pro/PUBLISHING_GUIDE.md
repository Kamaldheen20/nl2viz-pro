# Publishing Guide for NL2Viz Pro

## Overview
This guide walks you through publishing **nl2viz-pro** to PyPI so anyone can install it with `pip install nl2viz-pro`.

## Prerequisites
- Python 3.8+ installed
- GitHub account (for source code hosting)
- PyPI account (create at https://pypi.org/account/register/)

## Step 1: Prepare Your Repository (GitHub)

### 1.1 Create a GitHub Repository
1. Go to https://github.com/new
2. Repository name: `nl2viz-pro`
3. Description: "Natural Language to Visualization Engine"
4. Make it Public
5. Click "Create repository"

### 1.2 Push Your Code to GitHub
```bash
cd d:\viz\nl2viz_pro
git init
git add .
git commit -m "Initial commit: NL2Viz Pro v1.0.0"
git branch -M main
git remote add origin https://github.com/kamaldheem20/nl2viz-pro.git
git push -u origin main
```

### 1.3 Create a GitHub Release
1. Go to your repository's Releases page
2. Click "Create a new release"
3. Tag version: `v1.0.0`
4. Release title: `NL2Viz Pro v1.0.0`
5. Description: Copy content from COMPLETION_REPORT.txt
6. Publish the release

## Step 2: Configure PyPI Access

### 2.1 Create PyPI Account
1. Visit https://pypi.org/account/register/
2. Create your account
3. Verify your email

### 2.2 Setup API Token (Recommended for Security)
1. Log in to PyPI: https://pypi.org/manage/account/
2. Go to "API tokens"
3. Click "Add API token"
4. Name: "nl2viz-pro-publish"
5. Scope: "Entire account"
6. Copy the token (starts with `pypi-`)

### 2.3 Configure Local Credentials
Create `~/.pypirc` (Windows: `%APPDATA%\pip\pip.ini`):
```ini
[distutils]
index-servers =
    pypi

[pypi]
repository = https://upload.pypi.org/legacy/
username = __token__
password = pypi-YOUR_TOKEN_HERE
```

## Step 3: Build and Publish

### 3.1 Install Build Tools
```bash
pip install build twine
```

### 3.2 Build the Package
```bash
cd d:\viz\nl2viz_pro
python -m build
```
This creates:
- `dist/nl2viz_pro-1.0.0.tar.gz` (source distribution)
- `dist/nl2viz_pro-1.0.0-py3-none-any.whl` (wheel)

### 3.3 Verify Package (Optional)
```bash
twine check dist/*
```

### 3.4 Upload to PyPI
```bash
twine upload dist/*
```
- Username: `__token__`
- Password: (paste your API token)

## Step 4: Verify Publication

1. Visit https://pypi.org/project/nl2viz-pro/
2. Check that your package is listed
3. Test installation:
   ```bash
   pip install nl2viz-pro
   python -c "from nl2viz_pro import visualize; print('Success!')"
   ```

## Updating to a New Version

### For version updates (e.g., 1.0.0 → 1.1.0):
1. Update version in `setup.py`: `version="1.1.0"`
2. Update `__init__.py`: `__version__ = "1.1.0"`
3. Create a new git tag:
   ```bash
   git tag v1.1.0
   git push origin v1.1.0
   ```
4. Build and publish:
   ```bash
   python -m build
   twine upload dist/nl2viz_pro-1.1.0*
   ```

## Documentation Links to Update

After publishing, update these links:
- In README.md: change `<repository>` to your actual GitHub URL
- In setup.py: verify the GitHub URL matches
- Create docs at: https://readthedocs.org/ (optional but recommended)

## Key Files Checklist

- ✅ `setup.py` - Package metadata
- ✅ `LICENSE` - MIT license
- ✅ `README.md` - Installation and usage guide
- ✅ `requirements.txt` - Dependencies
- ✅ `.gitignore` - Git ignore rules
- ✅ `__init__.py` - Package initialization

## Support & Maintenance

After publishing:
1. Monitor PyPI for download stats: https://pypistats.org/packages/nl2viz-pro
2. Create GitHub Issues for bug reports
3. Use GitHub Releases for version announcements
4. Consider setting up CI/CD (GitHub Actions) for automated testing

## Troubleshooting

### Upload fails with "File already exists"
- You must increment the version number in setup.py before re-uploading

### Package not found after upload
- Wait 5-10 minutes for PyPI to process
- Clear pip cache: `pip cache purge`

### Import errors after pip install
- Verify all core modules are in the main package
- Check that `__init__.py` properly exports all classes

## Questions?
Refer to official PyPI docs: https://packaging.python.org/tutorials/packaging-projects/
