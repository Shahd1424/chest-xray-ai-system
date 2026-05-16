from PIL import Image
from models.colpali_inference import ColPali
from models.medgemma_inference import MedGemma

col = ColPali()
med = MedGemma()

def generate_report(image_file, question=""):
    image = Image.open(image_file).convert("RGB")

    col_result = col.predict(image)
    med_report = med.generate_report(image, question)

    return f"""
======================
COLPALI RESULT
======================
{col_result}

======================
MEDGEMMA REPORT
======================
{med_report}
"""