# pip install pymupdf opencv-python-headless
import fitz, cv2, glob, os
det = cv2.QRCodeDetector()
for f in sorted(glob.glob('log/FileGrabber/Documents/*.pdf')):
    d = fitz.open(f)
    xref = d[0].get_images()[0][0]
    fitz.Pixmap(d, xref).save('/tmp/pass.png')
    im = cv2.imread('/tmp/pass.png')
    w = im.shape[1]
    print(os.path.basename(f), det.detectAndDecode(im[:, int(w*0.72):])[0])
