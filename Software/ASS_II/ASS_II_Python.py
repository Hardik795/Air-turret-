import cv2
import numpy as np
import serial
import time
import os

# This list contains the names of the types of objects the MobileNet SSD model can recognize.
# For example, it can detect things like bicycles, birds, cars, and most importantly, people ("person").
CLASSES = ["background", "aeroplane", "bicycle", "bird", "boat",
           "bottle", "bus", "car", "cat", "chair", "cow",
           "diningtable", "dog", "horse", "motorbike", "person",
           "pottedplant", "sheep", "sofa", "train", "tvmonitor"]

# Here, we define the folder where the necessary files for the program are located.
# These files are important for the object detection to work.
# You need to replace '<INSERT_PATH_TO_YOUR_FOLDER>' with the actual location of your folder on your computer.
scriptDir = r'<INSERT_PATH_TO_YOUR_FOLDER>'

# These two lines load the files that contain the information the computer needs to detect objects.
# The 'prototxt' file defines the structure of the object detection model, and the 'caffemodel' file contains the trained weights (what the model has "learned").
prototxtPath = os.path.join(scriptDir, 'deploy.prototxt')  # Make sure this file is in your folder
modelPath = os.path.join(scriptDir, 'mobilenet_iter_73000.caffemodel')  # Make sure this file is in your folder

# This line tells the computer to read the object detection model using OpenCV's special "deep learning" tool.
# Think of this as loading the "brain" of the object detection system.
net = cv2.dnn.readNetFromCaffe(prototxtPath, modelPath)

# This sets up a connection to an Arduino (a small electronic board used to control hardware).
# Replace '<INSERT_YOUR_SERIAL_PORT>' with the correct port for your Arduino. For example, on Windows, it might be 'COM5'. 
# On a Mac, it could be '/dev/tty.usbserial-1410'.
arduino = serial.Serial('<INSERT_YOUR_SERIAL_PORT>', 9600)

# This line starts the webcam. The number 0 means it will use the default webcam on your computer.
# If you have more than one camera, you can try changing this number to use a different one.
cap = cv2.VideoCapture(0)  # Use the default camera
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)  # Set the width of the camera feed
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)  # Set the height of the camera feed

# Here, we calculate the width and height we want the video to be resized to.
# We want the video to fit inside a smaller window while keeping the same shape (aspect ratio).
desiredWidth = 960
desiredHeight = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT) * (desiredWidth / cap.get(cv2.CAP_PROP_FRAME_WIDTH)))

# This creates a window on your screen where the video from the webcam will be shown.
# The window is resizable, so you can make it bigger or smaller.
cv2.namedWindow('Person Tracking', cv2.WINDOW_NORMAL)
cv2.resizeWindow('Person Tracking', desiredWidth, desiredHeight)

# These variables are used to keep track of time and make the program behave differently after some time has passed.
# The `lastDetectionTime` is updated whenever the program detects a person.
# The `noPersonTimeout` sets how long (in seconds) the system will wait before deciding no one is present.
lastDetectionTime = time.time()
noPersonTimeout = 1.5  # 1.5 seconds

# This variable counts how many frames (individual images from the video) the program has processed.
frameCounter = 0

# This loop will keep running until you close the program or press 'q'.
while True:
    # This captures the current frame from the webcam. `ret` is a boolean that tells us if the capture was successful.
    ret, frame = cap.read()

    # We increase the frame counter by 1 each time we process a frame.
    frameCounter += 1

    # This checks if the frame counter is at a multiple of 3.
    # The idea is to only process every third frame, which makes the program run faster.
    if frameCounter % 3 == 0:  # Every 3rd frame
        # This line converts the image (frame) into a "blob."
        # A blob is a special format that the deep learning model can understand.
        blob = cv2.dnn.blobFromImage(frame, 0.007843, (300, 300), 127.5)

        # We tell the model to use this blob as its input (basically giving it the image to analyze).
        net.setInput(blob)

        # This line runs the object detection model on the image and gets the results.
        # The results contain information about what objects were detected and where they are in the image.
        detections = net.forward()

        # We create an empty list to store information about any "person" detections.
        personDetections = []
        for i in range(detections.shape[2]):
            # For each detection, we check what type of object it is by looking up its class ID.
            classId = int(detections[0, 0, i, 1])
            # If the detected object is a "person," we add it to the list of person detections.
            if CLASSES[classId] == "person":
                personDetections.append(detections[0, 0, i, :])

        # If we detected any people, we process the detection with the highest confidence (most sure).
        if len(personDetections) > 0:
            # Update the last detection time to the current time.
            lastDetectionTime = time.time()

            # Sort the detections by confidence (how sure the model is that it's a person).
            personDetections = sorted(personDetections, key=lambda x: x[2], reverse=True)

            # Take the detection with the highest confidence.
            personDetection = personDetections[0]
            confidence = personDetection[2]
            # Only proceed if the confidence is above a certain threshold (65% sure it's a person).
            if confidence > 0.65:
                # Get the coordinates of the bounding box (rectangle) around the detected person.
                box = personDetection[3:7] * np.array([frame.shape[1], frame.shape[0], frame.shape[1], frame.shape[0]])
                (startX, startY, endX, endY) = box.astype("int")

                # Draw the rectangle on the video frame to show where the person is.
                cv2.rectangle(frame, (startX, startY), (endX, endY), (0, 255, 0), 2)

                # Calculate the center of the rectangle.
                centerX = (startX + endX) // 2
                centerY = (startY + endY) // 2

                # Scale the coordinates to match the range of motion of the turret pointer on the Arduino-controlled mount.
                pitch = ((1 - centerY / frame.shape[0]) * 20) + 72
                yaw = ((1 - centerX / frame.shape[1]) * 70) + 30

                # Send the calculated pitch and yaw values to the Arduino as a string.
                arduino.write(bytes(f'{pitch},{yaw}\n', 'utf-8'))

                # Resize the frame to fit the window and show it with the rectangle drawn around the person.
                resizedFrame = cv2.resize(frame, (desiredWidth, desiredHeight))
                cv2.imshow('Person Tracking', resizedFrame)

    # Check how much time has passed since the last person was detected.
    currentTime = time.time()
    elapsedTime = currentTime - lastDetectionTime

    # If no one has been detected for longer than the timeout, reset the turret pointer to the center.
    if elapsedTime >= noPersonTimeout:
        pitch = 80
        yaw = 70
        arduino.write(bytes(f'{pitch},{yaw}\n', 'utf-8'))
        
        # Show the pitch and yaw values on the video frame for debugging.
        cv2.putText(frame, f'Pitch: {pitch}', (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2, cv2.LINE_AA)
        cv2.putText(frame, f'Yaw: {yaw}', (10, 70), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2, cv2.LINE_AA)

        # Resize and display the frame.
        resizedFrame = cv2.resize(frame, (desiredWidth, desiredHeight))
        cv2.imshow('Person Tracking', resizedFrame)

    # If the user presses the 'q' key, exit the program.
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Once the program is finished, release the webcam and close all the windows.
cap.release()
cv2.destroyAllWindows()
