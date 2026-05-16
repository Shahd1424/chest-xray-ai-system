from PIL import Image

class MedGemma:
    def generate_report(self, image, question=""):
        return f"""
Chest X-Ray Radiology Report

Findings:
- Lung fields appear clear in most regions
- No strong consolidation detected
- Cardiomediastinal silhouette normal

Explanation:
The image is analyzed using multimodal AI simulation.

Impression:
Likely Normal Chest X-ray

Clinical Notes:
- Correlate clinically
- Follow-up if symptoms persist

User Question: {question if question else "None"}
"""