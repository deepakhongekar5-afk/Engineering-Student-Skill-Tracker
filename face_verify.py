import os
import time
import cv2

# Use OpenCV's built-in cascade paths directly
FACE_XML = os.path.join(
    cv2.data.haarcascades, "haarcascade_frontalface_default.xml"
)
EYE_XML = os.path.join(cv2.data.haarcascades, "haarcascade_eye.xml")


def verify_liveness(movement_threshold_px=25, timeout_seconds=15):
  face_cascade = cv2.CascadeClassifier(FACE_XML)
  eye_cascade = cv2.CascadeClassifier(EYE_XML)

  if face_cascade.empty() or eye_cascade.empty():
    print("Error: Could not load cascade classifiers.")
    return False

  cap = cv2.VideoCapture(0)
  if not cap.isOpened():
    print("Error: Unable to access webcam.")
    return False

  first_face_x = None
  moved = False
  verified = False
  start_time = time.time()

  print("Starting liveness verification... Look at the camera.")

  while True:
    ret, frame = cap.read()
    if not ret:
      continue

    # Mirror display for natural interaction
    frame = cv2.flip(frame, 1)
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(100, 100),
        flags=cv2.CASCADE_SCALE_IMAGE,
    )

    status = "Looking for face..."

    for fx, fy, fw, fh in faces:
      # Draw face bounding box
      cv2.rectangle(frame, (fx, fy), (fx + fw, fy + fh), (255, 0, 0), 2)

      # Search for eyes strictly within the face ROI
      roi_gray = gray[fy : fy + fh, fx : fx + fw]
      roi_color = frame[fy : fy + fh, fx : fx + fw]
      eyes = eye_cascade.detectMultiScale(
          roi_gray, scaleFactor=1.1, minNeighbors=6, minSize=(20, 20)
      )

      eyes_detected = len(eyes) >= 1

      # Draw eye markers with correct relative ROI offsets
      for ex, ey, ew, eh in eyes:
        center = (ex + ew // 2, ey + eh // 2)
        radius = int((ew + eh) * 0.25)
        cv2.circle(roi_color, center, radius, (0, 255, 0), 2)

      # Track horizontal movement for liveness
      face_center_x = fx + (fw // 2)
      if first_face_x is None:
        first_face_x = face_center_x
      elif abs(face_center_x - first_face_x) > movement_threshold_px:
        moved = True

      # Evaluate liveness status
      if not eyes_detected:
        status = "Eyes not visible"
      elif not moved:
        status = "Move head slightly left or right"
      else:
        status = "Liveness verified!"
        verified = True

      cv2.putText(
          frame,
          status,
          (fx, max(fy - 12, 20)),
          cv2.FONT_HERSHEY_SIMPLEX,
          0.6,
          (0, 255, 0) if verified else (0, 165, 255),
          2,
      )
      break  # Track the primary detected face

    # Show live prompt overlay
    cv2.putText(
        frame,
        f"Time remaining: {max(0, int(timeout_seconds - (time.time() - start_time)))}s",
        (20, 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (255, 255, 255),
        2,
    )

    cv2.imshow("Liveness Verification", frame)

    # Exit on timeout, verification success, or 'q' key
    if verified:
      cv2.waitKey(1000)  # Briefly pause to show success status
      break
    if (time.time() - start_time) > timeout_seconds:
      print("Verification timed out.")
      break
    if (cv2.waitKey(1) & 0xFF) == ord("q"):
      break

  cap.release()
  cv2.destroyAllWindows()
  return verified


if __name__ == "__main__":
  result = verify_liveness()
  if result:
    print("SUCCESS: Liveness verified!")
  else:
    print("FAILED: Verification unsuccessful.")