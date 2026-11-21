from PIL import Image
import torch
from torchvision import transforms
image = Image.new("RGB", (300, 260), color=(128, 64, 32))
pipeline = transforms.Compose([
    transforms.Resize(255), transforms.CenterCrop(224),
    transforms.RandomHorizontalFlip(p=1.0), transforms.ToTensor(),
    transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225]),
])
for operation in pipeline.transforms:
    print("before:", type(operation).__name__, type(image).__name__)
    image = operation(image)
assert isinstance(image, torch.Tensor)
assert image.shape == (3, 224, 224)
assert torch.isfinite(image).all()
print("final:", image.shape, image.dtype)
