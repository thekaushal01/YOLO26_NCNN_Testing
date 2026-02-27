# YOLO26 NCNN Testing
This project provides scripts and tools for testing YOLO26 models with NCNN on Windows.

## Structure
- `export_ncnn.py`: Export model to NCNN format
- `yolo_realtime_ncnn.py`: Run real-time inference using NCNN
- `yolo26n.pt`: PyTorch model file
- `yolo26n_ncnn_model/`: NCNN model files and metadata
- `yolo_env/`: Python virtual environment

## Quick Start: From Git Clone to Implementation

### 1. Clone the Repository
Clone the project from GitHub:
```powershell
git clone https://github.com/thekaushal01/YOLO26_NCNN_Testing.git
cd YOLO26_NCNN_Testing
```

### 2. Install Python 3.11+ (If already not Installed)
- Download Python from https://www.python.org/downloads/
- Add Python to PATH during installation.

### 3. Create a Virtual Environment
```powershell
python -m venv yolo_env
```

### 4. Activate the Virtual Environment
- On Windows:
  ```powershell
  & yolo_env\Scripts\Activate.ps1
  ```
- On Linux/macOS:
  ```bash
  source yolo_env/bin/activate
  ```

### 5. Upgrade pip (optional but recommended)
```powershell
python -m pip install --upgrade pip
```

### 6. Install Dependencies
```powershell
pip install -r requirements.txt
```

### 7. Export Model to NCNN Format (Re-run if any error occured)
```powershell
python export_ncnn.py
```

### 8. Run Real-Time Inference
```powershell
python yolo_realtime_ncnn.py
```

### 9. Troubleshooting
- If you encounter errors, check:
  - Python version (should be 3.11+)
  - Virtual environment is activated
  - All dependencies are installed
  - Model files are in correct locations

## Credits
- This project uses the [Ultralytics YOLO](https://github.com/ultralytics/ultralytics) library for model loading, export, and inference.

## Notes
- Model files and virtual environment are excluded from this GitHub Repo.
- For issues, please open an issue on this GitHub Repo.
