import os
import random
from PIL import Image, ImageOps

folder1 = 'folder1'
folder2 = 'folder2'
folder3 = 'folder3'
output_folder = 'output'
num_images = 1000

min_size = 100
max_size = 300
max_offset = 50

os.makedirs(output_folder, exist_ok=True)

def get_random_image(folder):
    files = [f for f in os.listdir(folder) if f.lower().endswith(('png', 'jpg', 'jpeg'))]
    if not files:
        raise FileNotFoundError(f"No images found in {folder}")
    img_path = os.path.join(folder, random.choice(files))
    return Image.open(img_path).convert('RGBA')

def random_transform(img):
    width = random.randint(min_size, max_size)
    height = random.randint(min_size, max_size)
    img = img.resize((width, height), Image.Resampling.LANCZOS)
    if random.choice([True, False]):
        img = ImageOps.mirror(img)
    if random.choice([True, False]):
        img = ImageOps.flip(img)
    angle = random.randint(-15, 15)
    img = img.rotate(angle, expand=True)
    return img

def paste_with_random_offset(base, img, max_offset_x, max_offset_y):
    max_x = max(base.width - img.width, 0)
    max_y = max(base.height - img.height, 0)
    x = random.randint(0, max_x + max_offset_x)
    y = random.randint(0, max_y + max_offset_y)
    base.paste(img, (x, y), mask=img)

def maybe_slice_image(img):
    if random.choice([True, False]):
        slices = []
        if random.choice(['vertical', 'horizontal']) == 'vertical':
            mid = img.width // 2
            slices.append(img.crop((0, 0, mid, img.height)))
            slices.append(img.crop((mid, 0, img.width, img.height)))
        else:
            mid = img.height // 2
            slices.append(img.crop((0, 0, img.width, mid)))
            slices.append(img.crop((0, mid, img.width, img.height)))
        return slices
    else:
        return [img]

for i in range(num_images):
    images = []
    for folder in [folder1, folder2, folder3]:
        img = get_random_image(folder)
        parts = maybe_slice_image(img)
        for part in parts:
            images.append(random_transform(part))

    layout = random.choice(['horizontal', 'vertical'])

    if layout == 'horizontal':
        total_width = sum(img.width for img in images) + max_offset * 2
        max_height = max(img.height for img in images) + max_offset * 2
        new_img = Image.new('RGBA', (total_width, max_height), (0, 0, 0, 0))
    else:
        total_height = sum(img.height for img in images) + max_offset * 2
        max_width = max(img.width for img in images) + max_offset * 2
        new_img = Image.new('RGBA', (max_width, total_height), (0, 0, 0, 0))

    for img in images:
        paste_with_random_offset(new_img, img, max_offset, max_offset)

    out_path = os.path.join(output_folder, f'image_{i+1:04}.png')
    new_img.save(out_path)

    if (i + 1) % 100 == 0:
        print(f'Generated {i + 1} images')

print("All done with slicing and transforming")
