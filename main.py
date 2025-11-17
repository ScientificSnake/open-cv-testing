import cv2
import matplotlib.pyplot as plt
import time
import os # Import the OS module

# Define the path to your cascade file
# Make sure you downloaded this file to the same directory as main.py
CASCADE_FILE_PATH = 'haarcascade_frontalface_default.xml'


def live_cam():
    # Load the cascade classifier
    if not os.path.exists(CASCADE_FILE_PATH):
        print(f"Error: Cascade file not found at {CASCADE_FILE_PATH}")
        print("Please download 'haarcascade_frontalface_default.xml' from OpenCV GitHub.")
        exit()
        
    face_cascade = cv2.CascadeClassifier(CASCADE_FILE_PATH)
    
    # --- Camera Setup (as before) ---
    # Use the headless package, V4L2 backend flag is still fine
    cap = cv2.VideoCapture(0, cv2.CAP_V4L2)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
    fourcc = cv2.VideoWriter_fourcc(*'MJPG')
    cap.set(cv2.CAP_PROP_FOURCC, fourcc)
    if not cap.isOpened():
        print("Error: Could not open webcam.")
        exit()
    # Flush the buffer of old frames
    for _ in range(5):
        cap.read()
    
    # --- Matplotlib Setup (as before) ---
    plt.ion()
    fig, ax = plt.subplots()
    ret, initial_frame = cap.read()
    if not ret: return
    img_display = ax.imshow(cv2.cvtColor(initial_frame, cv2.COLOR_BGR2RGB))
    plt.show(block=False)

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Error: Could not read frame.")
            break
            
        # --- DETECTION LOGIC ---
        # Convert frame to grayscale for cascade detection (it's faster)
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        
        # Detect faces
        # Arguments: image, scaleFactor, minNeighbors, minSize
        faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))
        
        # Draw rectangles around the faces in the original color frame
        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2) # Blue rectangle
        # -----------------------

        # --- Update the Matplotlib display (as before) ---
        # Convert BGR frame from OpenCV to RGB for Matplotlib display
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        img_display.set_data(frame_rgb)
        fig.canvas.draw()
        fig.canvas.flush_events()
        time.sleep(0.01) 

    cap.release()
    plt.close('all')


if __name__ == '__main__':
    live_cam()
