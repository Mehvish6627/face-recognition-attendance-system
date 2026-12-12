# FaceAttend AI — Smart Face Recognition Attendance System

FaceAttend AI is a full-stack semester project that uses a webcam to recognise registered faces and record attendance automatically. It combines a Python/Flask backend, OpenCV and dlib-based face recognition, age-group and gender estimation models, an SQLite database, and a browser dashboard with real-time updates.

## Features

- Real-time webcam face detection and recognition
- Face registration from the browser dashboard
- Automatic attendance marking for recognised students
- Age-group estimation and gender classification for detected faces
- Live dashboard with attendance statistics
- Real-time activity notifications with Socket.IO
- Attendance history with search and filtering
- Student record management
- CSV export of attendance records
- SQLite database with automatic table creation

## Technology Stack

| Layer | Technologies |
|---|---|
| Backend | Python, Flask, Flask-SocketIO, Flask-CORS |
| Computer vision | OpenCV, face_recognition, dlib |
| Database | SQLite |
| Frontend | HTML, CSS, JavaScript, Socket.IO client |
| Data handling | NumPy, Pandas, Pillow |

## Project Structure

```text
face-recognition-attendance-system/
├── backend/
│   ├── app.py              # Flask server, API routes and camera stream
│   ├── database.py         # SQLite database functions
│   ├── face_engine.py      # Face recognition and age/gender prediction
│   ├── requirements.txt    # Python dependencies
│   ├── test_system.py      # System tests
│   ├── test_cam.py         # Camera test helper
│   └── test_reg.py         # Registration test helper
├── frontend/
│   ├── index.html          # Dashboard page
│   ├── style.css           # Dashboard styling
│   └── app.js              # Dashboard and Socket.IO logic
├── data/
│   ├── models/             # Age and gender model files
│   ├── known_faces/        # Local face encodings (not committed)
│   ├── photos/             # Local registered photos (not committed)
│   └── reports/            # Local CSV reports (not committed)
├── docs/
│   ├── INSTALLATION.md     # Installation and setup guide
│   ├── DOCUMENTATION.md    # Detailed project documentation
│   └── Project_Report.pdf  # Project report
├── scripts/
│   └── download_models.py  # Downloads model files from the GitHub release
├── Dockerfile
├── docker-compose.yml
├── Makefile
└── run.py                  # Application launcher
```

## Quick Start

Clone the repository:

```bash
git clone https://github.com/Mehvish6627/face-recognition-attendance-system.git
cd face-recognition-attendance-system
```

Create and activate a virtual environment:

```bash
python -m venv .venv
```

On Windows:

```powershell
.venv\Scripts\activate
```

On macOS or Linux:

```bash
source .venv/bin/activate
```

Install the dependencies, download the age/gender model files from the GitHub release, and run the project:

```bash
pip install -r backend/requirements.txt
python scripts/download_models.py
python run.py
```

Then open the address shown in the terminal, normally:

```text
http://localhost:5000
```

For complete setup instructions, camera permissions, Docker use and troubleshooting, read [docs/INSTALLATION.md](docs/INSTALLATION.md).

For the system architecture, modules, database, API endpoints and limitations, read [docs/DOCUMENTATION.md](docs/DOCUMENTATION.md).

## Privacy Note

Registered face photos, face encodings, the local attendance database and generated reports are personal data. They are intentionally excluded from this public repository through `.gitignore` and are created locally when the application is used.

## Author

**Mehvish Qazi**  
GitHub: [@Mehvish6627](https://github.com/Mehvish6627)

Signature: *Mehvish Qazi*

---

Semester project — Face Recognition Attendance System.
