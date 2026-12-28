# CODSOFT_TASK3 - Image Captioning

An AI image captioning project built for **Task 3** of the CodSoft Artificial Intelligence Internship. It uses the pre-trained **BLIP** (`Salesforce/blip-image-captioning-base`) vision-language transformer model to generate natural language captions from images, with both a **Jupyter Notebook** and a **Streamlit** web app for interactive uploads.

## Features
- Generates descriptive captions for `.jpg`, `.jpeg`, `.png`, and `.webp` images using pre-trained BLIP (`Salesforce/blip-image-captioning-base`)
- Interactive **Streamlit** web app (`app.py`) to upload an image and get a caption instantly
- **Jupyter Notebook** (`image_captioning.ipynb`) to batch-process and display images from `sample_images/`
- Model caching via `@st.cache_resource` so subsequent captions run quickly without reloading weights
- Works on CPU or CUDA-enabled GPU automatically

## Project Structure
```text
CODSOFT_TASK3/
├── app.py                   # Streamlit web app for uploading & captioning images
├── image_captioning.ipynb   # Notebook for testing captions on local sample images
├── sample_images/           # Folder for test images (.jpg, .jpeg, .png, .webp)
├── requirements.txt         # Project dependencies
├── README.md                # Project documentation
└── .gitignore               # Ignores .venv, cache, and checkpoint files
```

## Setup & Installation
1. Clone the repository:
   ```bash
   git clone [https://github.com/punit857/CODSOFT_TASK3.git](https://github.com/punit857/CODSOFT_TASK3.git)
   cd CODSOFT_TASK3
   ```
2. Create and activate a virtual environment:
   - **Windows (PowerShell):**
     ```powershell
     python -m venv .venv
     .\.venv\Scripts\python.exe -m pip install -r requirements.txt
     ```
   - **macOS / Linux:**
     ```bash
     python3 -m venv .venv
     source .venv/bin/activate
     pip install -r requirements.txt
     ```
   *(Pinned to `transformers==4.57.6` for reliable `BlipProcessor` compatibility with PyTorch.)*

## How to Run

### Option 1: Streamlit Web App
```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py
```
Open `http://localhost:8501` in your browser, upload an image, and click **Generate Caption**. *(The first run downloads the BLIP model weights and caches them locally.)*

### Option 2: Jupyter Notebook
1. Add 2–3 test photos inside `sample_images/`.
2. Open `image_captioning.ipynb` in VS Code (or Jupyter), select the `.venv` kernel, and run all cells.