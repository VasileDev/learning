# I used this to simply see how a frame is redden, apparently it's just a number

import cv2

video = cv2.VideoCapture('1016.mp4')

fps = video.get(cv2.CAP_PROP_FPS)
print('frames per second =', fps)

minutes = 0
seconds = 28
frame_id = int(fps*(minutes*60 + seconds))
print('frame id =',frame_id)