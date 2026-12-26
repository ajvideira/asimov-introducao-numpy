from pathlib import Path

import cv2
import numpy as np
from scipy import signal

PATH_XML = Path(__file__).resolve().with_name('haarcascade_frontalface_default.xml')

def generate_kernel(kernel_size = 5, sigma = 5):
    generated_1d_kernel = signal.windows.gaussian(kernel_size, sigma)
    generated_2d_kernel = np.outer(generated_1d_kernel, generated_1d_kernel)
    return generated_2d_kernel

face_cascade = cv2.CascadeClassifier(str(PATH_XML))
if face_cascade.empty():
    raise RuntimeError(f'Não foi possível carregar o classificador em {PATH_XML}')

video_capture = cv2.VideoCapture(1)

kernel = generate_kernel(kernel_size = 5, sigma = 5)
kernel_sum = kernel.sum()
kernel = kernel / kernel_sum

while True:
    ret, frame = video_capture.read()

    cv2.imshow('Asimov', frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

video_capture.release()
cv2.destroyAllWindows()
