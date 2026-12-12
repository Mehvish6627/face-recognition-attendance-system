# Installation and Setup Guide

This guide explains how to install and run the FaceAttend AI — Smart Face Recognition Attendance System on a local computer.

## 1. Requirements

Before starting, make sure the following are available:

- A computer with a working webcam
- Python 3.10 or 3.11 recommended
- Git
- A modern web browser such as Chrome, Edge or Firefox
- Internet access for downloading Python packages

Python 3.10 or 3.11 is recommended because the `dlib` and `face_recognition` packages may not provide ready-made wheels for every newer Python version or operating system.

## 2. Clone the Repository

Open a terminal and run:

```bash
git clone https://github.com/Mehvish6627/face-recognition-attendance-system.git
cd face-recognition-attendance-system
```

## 3. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

Activate it on macOS or Linux:

```bash
source .venv/bin/activate
```

After activation, the terminal prompt normally shows `(.venv)`.

## 4. Install Dependencies

```bash
python -m pip install --upgrade pip
pip install -r backend/requirements.txt
```

The main packages are Flask, Flask-SocketIO, Flask-CORS, OpenCV, face_recognition, dlib, NumPy, Pandas and Pillow.

### If dlib installation fails

Try one of the following:

1. Use Python 3.10 or 3.11 instead of a newer Python version.
2. Upgrade pip and try again.
3. On Windows, install the Microsoft C++ Build Tools if pip tries to compile dlib from source.
4. On macOS, install CMake with Homebrew: `brew install cmake`.
5. On Linux, install the build tools and CMake using the system package manager.

## 5. Download the Model Files

The two large `.caffemodel` files are published in the project's GitHub Release instead of being stored directly in the Git repository. Download and extract them with:

```bash
python scripts/download_models.py
```

After running the script, the age and gender models should be present in:

```text
data/models/
├── age_deploy.prototxt
├── age_net.caffemodel
├── gender_deploy.prototxt
└── gender_net.caffemodel
```

The application can still start if these files are missing, but age and gender predictions will not be available.

## 6. Run the Application

From the project root directory, run:

```bash
python run.py
```

The launcher starts the Flask backend and opens the dashboard in the browser. The normal address is:

```text
http://localhost:5000
```

If port 5000 is already in use, the launcher tries the next available ports and prints the selected address in the terminal.

Keep the terminal open while using the application. Press `Ctrl + C` in the terminal to stop the server.

## 7. First-Time Use

1. Allow camera access if the browser or operating system asks for permission.
2. Open the dashboard.
3. Go to the face registration section.
4. Enter the student ID, name and department.
5. Capture a clear front-facing photo in good light.
6. Save the registration.
7. Open the live recognition section and start recognition.
8. When a registered face is recognised, attendance is recorded.
9. Use the attendance and reports sections to search records or export a CSV file.

## 8. Local Data Created by the Application

The application creates local runtime data in the `data` directory:

```text
data/attendance.db
data/known_faces/encodings.pkl
data/photos/
data/reports/
```

These files contain personal attendance and face data, so they are excluded from Git and should not be uploaded to a public repository.

## 9. Optional: Run with Docker

Docker files are included for users who prefer containers:

```bash
docker compose up --build
```

Then open:

```text
http://localhost:5000
```

Webcam access inside Docker depends on the operating system. It is generally easiest on Linux, where the included `docker-compose.yml` maps `/dev/video0`. On Windows and macOS, running the project directly with Python is usually simpler.

## 10. Optional: Makefile Commands

On macOS or Linux, the included Makefile provides:

```bash
make install
make run
make test
```

## 11. Troubleshooting

### The camera does not open

- Close other applications that may be using the webcam.
- Check the operating system's camera privacy permissions.
- Restart the application after granting permission.
- Try a different USB port if using an external camera.

### The browser page does not load

- Make sure `python run.py` is still running.
- Use the exact address printed in the terminal.
- Check whether another program is using port 5000.

### A registered face is not recognised

- Register again with a clear, front-facing photo.
- Improve the lighting and avoid strong backlight.
- Keep the face close enough to the camera.
- Remove anything covering a large part of the face.

### Age or gender is shown as unknown

- Confirm that all four files exist in `data/models`.
- Restart the application after restoring missing model files.
- Remember that age and gender outputs are model estimates, not exact values.

### Package installation errors

- Confirm the virtual environment is activated.
- Confirm the Python version with `python --version`.
- Re-run `pip install -r backend/requirements.txt` and read the first error shown, not only the final line.

## Author

**Mehvish** — GitHub: [@Mehvish6627](https://github.com/Mehvish6627)

Signature: *Mehvish*
