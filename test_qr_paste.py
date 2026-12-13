import cv2
import numpy as np
from PIL import Image

from qr_paste import decode, is_web

for text in ("https://example.com/a?b=1", "Xin chào, đây là văn bản"):
    qr = cv2.QRCodeEncoder.create().encode(text)  # module 1px, như ảnh snip rất nhỏ
    img = Image.fromarray(np.pad(qr, 20, constant_values=255)).resize((qr.shape[1] * 3 + 120,) * 2, Image.NEAREST)
    assert decode(img) == [text], decode(img)

assert is_web("HTTPS://x.com") and not is_web("javascript:alert(1)") and not is_web("file:///C:/x")
assert decode(Image.new("RGB", (200, 200), "white")) == []
print("OK")
