"""QR Paste: chụp QR bằng Snipping Tool, bấm Ctrl+V vào cửa sổ này để đọc.
Link http/https -> mở trình duyệt mặc định; nội dung khác -> hiện để xem/copy."""
import tkinter as tk
import webbrowser

import cv2
import numpy as np
from PIL import Image, ImageGrab

detector = cv2.QRCodeDetector()


def decode(img):
    """Trả về list nội dung các QR trong ảnh PIL."""
    arr = cv2.cvtColor(np.array(img.convert("RGB")), cv2.COLOR_RGB2BGR)
    for a in (arr, cv2.resize(arr, None, fx=2, fy=2, interpolation=cv2.INTER_NEAREST)):  # ảnh snip nhỏ đọc dễ hơn khi phóng to
        ok, texts, _, _ = detector.detectAndDecodeMulti(a)
        texts = [t for t in texts if t] if ok else []
        if texts:
            return texts
    text, _, _ = detector.detectAndDecode(arr)
    return [text] if text else []


def is_web(text):
    # chỉ tự mở http/https, không mở file:, javascript:... từ QR lạ
    return text.lower().startswith(("http://", "https://"))


def on_paste(_=None):
    clip = ImageGrab.grabclipboard()
    if isinstance(clip, list):  # copy file ảnh trong Explorer
        clip = next((Image.open(p) for p in clip if p.lower().endswith((".png", ".jpg", ".jpeg", ".bmp", ".gif", ".webp"))), None)
    if not isinstance(clip, Image.Image):
        return show("Clipboard không có ảnh. Hãy chụp QR (Win+Shift+S) rồi Ctrl+V.")
    texts = decode(clip)
    if not texts:
        return show("Không đọc được QR trong ảnh. Thử chụp rõ/to hơn.")
    for t in texts:
        if is_web(t):
            webbrowser.open(t)
    show("\n\n".join(("[Đã mở trình duyệt] " if is_web(t) else "") + t for t in texts))


def show(msg):
    box.delete("1.0", tk.END)
    box.insert("1.0", msg)


def copy_all():
    root.clipboard_clear()
    root.clipboard_append(box.get("1.0", "end-1c"))


if __name__ == "__main__":
    root = tk.Tk()
    root.title("QR Paste - Ctrl+V để quét")
    root.geometry("520x320")
    box = tk.Text(root, wrap="word", font=("Segoe UI", 11))
    box.pack(fill="both", expand=True, padx=8, pady=(8, 4))
    bar = tk.Frame(root)
    bar.pack(fill="x", padx=8, pady=(0, 8))
    tk.Button(bar, text="Dán ảnh QR (Ctrl+V)", command=on_paste).pack(side="left")
    tk.Button(bar, text="Copy nội dung", command=copy_all).pack(side="left", padx=6)
    for w in (box, root):  # bind trên box + "break" để Text không tự dán chữ
        for key in ("<Control-v>", "<Control-V>"):
            w.bind(key, lambda e: on_paste() or "break")
    show("Chụp QR bằng Snipping Tool (Win+Shift+S), rồi bấm Ctrl+V vào đây.")
    root.mainloop()
