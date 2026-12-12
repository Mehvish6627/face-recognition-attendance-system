import os
import socket
import sys
import webbrowser
import subprocess
import time
from threading import Timer


def find_free_port(preferred=5000, max_attempts=10):
    for offset in range(max_attempts):
        port = preferred + offset
        addresses = ("0.0.0.0", "127.0.0.1")
        available = True
        for address in addresses:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                try:
                    s.bind((address, port))
                except OSError:
                    available = False
                    break
        if available:
            return port
    return preferred


def open_browser(port):
    time.sleep(1.5)
    webbrowser.open(f"http://localhost:{port}")


def main():
    print("========================================================")
    print("  Starting FaceAttend AI Attendance System...")
    print("========================================================")
    
    root_dir = os.path.dirname(os.path.abspath(__file__))
    backend_app = os.path.join(root_dir, "backend", "app.py")
    preferred_port = int(os.environ.get("PORT", 5000))
    port = preferred_port if "PORT" in os.environ else find_free_port(preferred_port)
    env = os.environ.copy()
    env["PORT"] = str(port)
    
    print(f"[INFO] Opening browser at http://localhost:{port} ...")
    Timer(1.5, open_browser, args=(port,)).start()
    
    print("[INFO] Starting Flask backend server...")
    try:
        subprocess.run([sys.executable, backend_app], env=env, check=True)
    except KeyboardInterrupt:
        print("\n[INFO] Server stopped by user.")
    except Exception as e:
        print(f"\n[ERROR] Failed to start server: {e}")

if __name__ == "__main__":
    main()
