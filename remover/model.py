import torch
from ben2 import BEN_Base
from PIL import Image

MODEL_ID = "PramaLLC/BEN2"
REFINE_EDGES = True  # встроенная доводка краев - чуть медленнее, можно False

_device = "cuda" if torch.cuda.is_available() else "cpu"


class BackgroundRemover:
    def __init__(self):
        self.model = BEN_Base.from_pretrained(MODEL_ID)
        self.model.to(_device).eval()

    @torch.inference_mode()
    def remove(self, image: Image.Image) -> Image.Image:
        # inference сразу возвращает RGBA с прозрачным фоном
        result = self.model.inference(image.convert("RGB"), refine_foreground=REFINE_EDGES)
        assert isinstance(result, Image.Image)
        return result
