import qrcode
import os

data = str(input("Enter a valid URL: "))
qr = qrcode.QRCode(version=1, box_size=10, border=5)
qr.add_data(data)
qr.make(fit=True)
img = qr.make_image(fill_color="black", back_color="white")

try:
    with open("qrcode.png", "wb") as f:
        img.save(f)
    print("QR code saved to qrcode.png")
    
except Exception as e:
    print(f"Failed to save QR code: {e}")
    
