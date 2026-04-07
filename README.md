# Sketchify

Sketchify is a lightweight Streamlit web app that converts uploaded photos into pencil-style sketches using OpenCV.

## Demo Features

- Upload JPG, JPEG, or PNG images
- Adjust sketch detail from a sidebar slider
- Preview original and generated sketch side by side
- Download the generated sketch as `my_sketch.png`

## Tech Stack

- Python 3.12
- Streamlit
- OpenCV (`opencv-python`)
- Pillow
- NumPy

## Project Structure

```text
Sketchify/
|- app.py
|- requirements.txt
|- README.md
|- PRD.md
|- pyproject.toml
```

## Step-by-Step: Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/Sketchify.git
cd Sketchify
```

### 2. Create a virtual environment (if needed)

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

Windows (PowerShell):

```powershell
.venv\Scripts\activate
```

macOS/Linux:

```bash
source .venv/bin/activate
```

### 4. Install dependencies

Using `pip`:

```bash
pip install -r requirements.txt
```

Using `uv` (optional):

```bash
uv pip install -r requirements.txt
```

### 5. Run the app

```bash
streamlit run app.py
```

### 6. Use the app

1. Upload an image (`.jpg`, `.jpeg`, or `.png`).
2. Adjust **Sketch Detail Level** in the sidebar.
3. View original and sketch outputs.
4. Download your sketch as `my_sketch.png`.

## Step-by-Step: Publish This Project to GitHub

Follow this if your project is local and not yet pushed to GitHub.

### 1. Create a new GitHub repository

1. Go to GitHub and click **New repository**.
2. Name it `Sketchify`.
3. Keep it Public or Private (your choice).
4. Do **not** add README/.gitignore/license if your local project already has files.
5. Click **Create repository**.

### 2. Open terminal in the project folder

```bash
cd path/to/Sketchify
```

### 3. Initialize Git (only if not initialized)

```bash
git init
```

### 4. Add and commit all files

```bash
git add .
git commit -m "Initial commit: Sketchify app"
```

### 5. Set the main branch

```bash
git branch -M main
```

### 6. Add your GitHub remote

```bash
git remote add origin https://github.com/<your-username>/Sketchify.git
```

If `origin` already exists, update it:

```bash
git remote set-url origin https://github.com/<your-username>/Sketchify.git
```

### 7. Push to GitHub

```bash
git push -u origin main
```

### 8. Confirm online

Refresh your repository page on GitHub to verify all files are uploaded.

## Optional Next Improvements

- Add image size optimization for large uploads
- Add sketch style presets (soft, medium, bold)
- Deploy publicly with Streamlit Community Cloud
