from PIL import Image
import numpy as np

class ColPali:
    def predict(self, image: Image.Image):
        img = image.resize((64, 64))
        arr = np.array(img)

        score = arr.mean()

        if score < 90:
            return "Abnormal - Dense regions detected"
        elif score < 140:
            return "Mild abnormality suspected"
        else:
            return "Normal lung pattern"

        return score