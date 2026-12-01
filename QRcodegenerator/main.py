import qrcode
url = input("Enter the URL :").strip()
filename = input("Filename you want to save it as:").strip()
#strip() is used to remove any leading or trailing whitespace from the input strings. 
if not(filename.endswith(".png")):
    filename = filename + ".png"
img =qrcode.make(url)
img.save(filename)
print(f"QR code saved successfully as {filename}")