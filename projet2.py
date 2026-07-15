import numpy as np

image = np.zeros((500, 500, 3), dtype=np.uint8)


image[100:200, 100:200] = [255,0,0]
print(image)
