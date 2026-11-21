from PIL import Image
import torch
from torchvision import transforms
images = [Image.new("RGB", (300, 300)), Image.new("RGB", (450, 300))]
short_edge = transforms.Compose([transforms.Resize(224), transforms.ToTensor()])
fixed = transforms.Compose([transforms.Resize((224, 224)), transforms.ToTensor()])
variable = [short_edge(image) for image in images]
uniform = [fixed(image) for image in images]
print("short edge:", [tuple(t.shape) for t in variable])
batch = torch.stack(uniform)
assert batch.shape == (2, 3, 224, 224)
print("fixed batch:", batch.shape)
