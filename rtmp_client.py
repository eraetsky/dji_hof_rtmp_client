import av
import cv2
import numpy as np

container = av.open("rtmp://127.0.0.1/live")

for frame in container.decode(video=0):
    img = frame.to_ndarray(format="bgr24")
    cv2.imshow("DJI Stream", img)

    if cv2.waitKey(1) == 27:
        break

