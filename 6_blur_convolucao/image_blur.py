import numpy as np
from skimage.transform import rescale
import scipy.ndimage
import cv2
import os

FILENAME = 'teste_img.jpg'

PATH = os.path.join('assets', FILENAME)

#a o OpenCV carrega a imagem em cores por padrão. A ordem dos índices é img[linha, coluna, canal].
#  Eixo | Significado
#   0   | Linha (y), de cima para baixo
#   1   | Coluna (x), da esquerda para a direita
#   2   | Canal de cor em ordem BGR (0 azul, 1 verde, 2 vermelho)
img = cv2.imread(PATH)

blue = rescale(img[:,:,0], 0.5)
green = rescale(img[:, :, 1], 0.5)
red = rescale(img[:, :, 2], 0.5)

new_img = np.stack([blue,green,red], axis=2)

cv2.imshow("Original", new_img)
cv2.waitKey(0)

box_blur = np.array([
    [1,1,1],
    [1,1,1],
    [1,1,1]])
box_blur = (1 / box_blur.sum()) * box_blur

big_box_blur = np.ones((10,10))
big_box_blur = big_box_blur / big_box_blur.sum()

gaussian_blur_3x3 = np.array([
    [1,2,1],
    [2,4,2],
    [1,2,1]])
gaussian_blur_3x3 = gaussian_blur_3x3 / gaussian_blur_3x3.sum()

gaussian_blur_5x5 = np.array([
    [1, 4, 6, 4, 1],
    [4, 16, 24, 16, 4],
    [6, 24, 36, 24, 6],
    [4, 16, 24, 16, 4],
    [1, 4, 6, 4, 1]])
gaussian_blur_5x5 = gaussian_blur_5x5 / gaussian_blur_5x5.sum()

kernels = {
    "Box Blur 3x3": box_blur,
    "Big Box Blur 10x10": big_box_blur,
    "Gaussian Blur 3x3": gaussian_blur_3x3,
    "Gaussian Blur 5x5": gaussian_blur_5x5,
}

for name, kernel in kernels.items():
    conv_img = scipy.ndimage.convolve(new_img, np.atleast_3d(kernel), mode='nearest')
    cv2.imshow(name, conv_img)

cv2.waitKey(0)