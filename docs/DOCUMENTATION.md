# Project Documentation

## FaceAttend AI — Smart Face Recognition Attendance System

## 1. Introduction

FaceAttend AI is a semester project designed to automate attendance using face recognition. Instead of calling names or passing a paper register, a registered person stands in front of a webcam. The system detects the face, compares it with stored face encodings, identifies the person and records attendance in a local database.

The project also estimates an age group and gender for detected faces, displays live statistics in a web dashboard, and allows attendance records to be searched and exported as CSV.

## 2. Objectives

- Automate the manual attendance process
- Reduce the time needed to mark attendance
- Maintain student and attendance records digitally
- Provide a live dashboard for monitoring attendance
- Make attendance history searchable and exportable
- Demonstrate the practical use of computer vision and machine learning in a web application

## 3. Main Features

### 3.1 Face registration

An administrator can register a person from the dashboard by entering a student ID, name and department and capturing a face photo from the webcam. The system generates a face encoding and stores the registration information.

### 3.2 Real-time recognition

The backend reads frames from the webcam with OpenCV. Detected faces are compared with the registered face encodings. A recognised person is shown with their identity information on the live video stream.

### 3.3 Automatic attendance

When a registered person is recognised, the system records their attendance with the date and time. A cooldown and database checks help prevent the same attendance from being recorded repeatedly in a short period.

### 3.4 Age-group and gender estimation

Pre-trained Caffe models in `data/models` estimate an age group and gender for a detected face. These values are predictions made by the models and should be treated as estimates, not exact personal information.

### 3.5 Dashboard and live updates

The frontend dashboard shows registered students, present and absent counts, attendance rate and recent activity. Flask-SocketIO sends live updates to the browser without requiring a page refresh.

### 3.6 Attendance history and reports

Attendance records can be viewed in a table, searched by name or student ID, and filtered by department and date. Filtered records can be exported as a CSV report.

### 3.7 Student management

Registered students can be viewed from the dashboard. A student record and its associated face data can be removed when it is no longer needed.

## 4. Technology Stack

| Component | Technology | Purpose |
|---|---|---|
| Backend | Python and Flask | Web server and API |
| Real-time communication | Flask-SocketIO | Live dashboard updates |
| Cross-origin support | Flask-CORS | Browser/API communication |
| Face recognition | face_recognition and dlib | Face detection and identity matching |
| Computer vision | OpenCV | Webcam frames and DNN model inference |
| Database | SQLite | Student and attendance records |
| Frontend | HTML, CSS and JavaScript | User dashboard |
| Data processing | NumPy, Pandas and Pillow | Arrays, reports and images |

## 5. System Architecture

```text
Webcam
   |
   v
OpenCV frame capture
   |
   v
Face detection and encoding  ---->  Age/gender Caffe models
   |
   v
Comparison with registered encodings
   |
   +---- Unknown face: shown as unknown
   |
   +---- Known face: identity returned
                         |
                         v
                 Attendance database
                         |
                         v
              Flask API + Socket.IO
                         |
                         v
                  Browser dashboard
```

## 6. Project Modules

### `run.py`

Starts the application, selects an available port, opens the browser and launches the Flask backend.

### `backend/app.py`

Contains the Flask application, camera handling, MJPEG video stream, REST API routes and Socket.IO events.

### `backend/face_engine.py`

Handles face registration, stored face encodings, face recognition, deletion of face data, and age-group and gender prediction using the Caffe models.

### `backend/database.py`

Creates and manages the SQLite database. It contains functions for adding, listing and deleting students, marking attendance, searching attendance records and calculating dashboard statistics.

### `frontend/index.html`

Defines the dashboard sections for overview, live recognition, registration, attendance records, reports, registered students and settings.

### `frontend/style.css`

Provides the dashboard layout, colours, cards, tables, forms and responsive styling.

### `frontend/app.js`

Controls dashboard navigation, API requests, Socket.IO updates, photo capture, filters, CSV export and toast notifications.

### `data/models`

Contains the pre-trained age and gender model definition and weight files used by OpenCV's DNN module.

## 7. Database Design

The SQLite database is created locally at `data/attendance.db`. It contains two main tables.

### Students table

| Field | Description |
|---|---|
| `id` | Internal auto-increment ID |
| `student_id` | Unique student identifier |
| `name` | Student name |
| `department` | Student department |
| `role` | Role, normally Student |
| `gender` | Stored gender value or estimate |
| `age` | Stored age group or estimate |
| `photo_path` | Path to the locally stored profile photo |
| `registered_at` | Registration timestamp |

### Attendance table

| Field | Description |
|---|---|
| `id` | Internal auto-increment ID |
| `student_id` | Student identifier |
| `name` | Student name |
| `department` | Student department |
| `gender` | Gender value recorded with attendance |
| `age` | Age group recorded with attendance |
| `date` | Attendance date |
| `time` | Attendance time |
| `status` | Attendance status, normally Present |

## 8. API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Open the dashboard |
| GET | `/video_feed` | Live camera stream with face overlays |
| GET | `/api/stats` | Dashboard statistics |
| GET | `/api/attendance` | Attendance records with optional filters |
| GET | `/api/students` | Registered students |
| POST | `/api/register` | Register a new face |
| DELETE | `/api/students/<student_id>` | Delete a registered student |
| POST | `/api/recognition/toggle` | Start or pause recognition |
| GET | `/api/recognition/status` | Current recognition status |
| GET | `/api/export` | Export attendance as CSV |
| GET | `/api/photo/<student_id>` | Load a locally stored student photo |

## 9. Working Flow

1. The user starts the application with `python run.py`.
2. The Flask server and dashboard start locally.
3. A student is registered with an ID, name, department and webcam photo.
4. The system stores the student's details and face encoding.
5. Live recognition is started from the dashboard.
6. The webcam captures frames and the system detects faces.
7. Each detected face is compared with registered encodings.
8. If a match is found, attendance is saved with the current date and time.
9. The dashboard updates through Socket.IO.
10. The administrator can search attendance records and export a CSV report.

## 10. Testing

The project includes `backend/test_system.py` for system-level checks. Additional helper files are included for camera and registration testing:

- `backend/test_cam.py`
- `backend/test_reg.py`

Manual testing should also cover:

- Registering a new face
- Recognising a registered face
- Showing an unknown face correctly
- Preventing repeated attendance entries
- Searching and filtering attendance
- Exporting CSV records
- Deleting a registered student
- Running the dashboard when the camera is unavailable

## 11. Privacy and Security

Face photos, face encodings and attendance records are personal data. For that reason, the following local files are excluded from this public repository:

- `data/attendance.db`
- `data/known_faces/encodings.pkl`
- `data/photos/*`
- `data/reports/*.csv`
- `.env` files and other local secrets

The application source code and documentation are included in the repository. The large pre-trained age/gender model files are published as a GitHub Release asset and can be downloaded with `python scripts/download_models.py`. A production version should add administrator authentication, role-based access, encrypted storage, consent management and an audit log.

## 12. Limitations

- Recognition quality depends on lighting, camera quality, face angle and image clarity.
- The system does not include liveness detection, so it should not be treated as a high-security identity system.
- Age-group and gender outputs are model estimates and may be incorrect.
- The application is designed for local use with one webcam.
- Large classes or multiple cameras would require a more scalable architecture.

## 13. Future Improvements

- Administrator login and role-based permissions
- Liveness or anti-spoofing detection
- Multiple camera support
- Cloud database and deployment
- Email or SMS absence notifications
- Attendance analytics and monthly reports
- Mobile application support
- Improved model accuracy and faster recognition

## 14. Conclusion

FaceAttend AI demonstrates how computer vision, machine learning and web technologies can be combined to automate attendance. The system registers faces, recognises students in real time, stores attendance digitally and presents the results through a live dashboard with search and reporting features.

## Author

**Mehvish**  
GitHub: [@Mehvish6627](https://github.com/Mehvish6627)

Signature: *Mehvish*
