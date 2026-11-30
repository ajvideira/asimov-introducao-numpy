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

cv2.imshow('Imagem original', img)

cv2.waitKey(0)

blue = rescale(img[:,:,0], 0.5)
green = rescale(img[:, :, 1], 0.5)
red = rescale(img[:, :, 2], 0.5)

new_img = np.stack([blue,green,red], axis=2)
cv2.imshow('Imagem nova', new_img)
cv2.waitKey(0)