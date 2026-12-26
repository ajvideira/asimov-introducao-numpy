from pathlib import Path

import cv2
import numpy as np
import scipy
from scipy import signal
from scipy import *

PATH_XML = Path(__file__).resolve().with_name('haarcascade_frontalface_default.xml')

def generate_kernel(kernel_size = 5, sigma = 5):
    generated_1d_kernel = signal.windows.gaussian(kernel_size, sigma)
    generated_2d_kernel = np.outer(generated_1d_kernel, generated_1d_kernel)
    return generated_2d_kernel

face_cascade = cv2.CascadeClassifier(str(PATH_XML))
if face_cascade.empty():
    raise RuntimeError(f'Não foi possível carregar o classificador em {PATH_XML}')

video_capture = cv2.VideoCapture(1)

kernel = generate_kernel(kernel_size = 15, sigma = 10)
kernel_sum = kernel.sum()
kernel = kernel / kernel_sum

while True:
    ret, frame = video_capture.read()

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(30,30),
        flags=cv2.CASCADE_SCALE_IMAGE)

    for x, y, w, h in faces:
        #frame[y:y+h, x:x+w] = cv2.GaussianBlur(frame[y:y+h, x:x+w], (63, 63), 10)
        frame[y:y+h, x:x+w] = scipy.ndimage.convolve(frame[y:y+h, x:x+w], np.atleast_3d(kernel), mode='nearest')

    cv2.imshow('Asimov', frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

video_capture.release()
cv2.destroyAllWindows()
