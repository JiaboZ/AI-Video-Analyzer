import cv2

video = cv2.VideoCapture("videos/sample_video.mp4")

prev_frame = None
scene_count = 0

while True:

    ret, frame = video.read()

    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    if prev_frame is not None:

        diff = cv2.absdiff(prev_frame, gray)

        if diff.mean() > 30:
            scene_count += 1
            print("Scene change detected")

    prev_frame = gray

print("Total scenes:", scene_count)