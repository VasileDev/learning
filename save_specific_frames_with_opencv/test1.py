import cv2
import numpy as np

cap = cv2.VideoCapture(r"1016.mp4")

# frame_lenght = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
# print(frame_lenght)

jumper = 30
frame_id = 15
i = 1

while cap.isOpened():
    cap.set(cv2.CAP_PROP_POS_FRAMES, frame_id)
    ret, frame = cap.read()

    frame_id += jumper

    #if frame is read correctly ret is True
    if not ret:
        print("Can't receive frame (stream end?). Exitting...")
        break

    
    cv2.imwrite(f'frames_saved/saved_frame{i}.png', frame)
    i +=1

    # safety exit
    if cv2.waitKey(1) == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

