import qrcode

code = input("Enter the URL: ").strip()
filename = input("Enter the file name: ").strip()

qr = qrcode.QRCode(box_size=10, border=4)
qr.add_data(code)
image = qr.make_image(fill_color='black', black_color='white')
image.save(filename)
print(f"The qr is in {filename}")
