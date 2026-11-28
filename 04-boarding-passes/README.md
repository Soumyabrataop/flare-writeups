# 04 - Boarding passes

**Question:** How did the burglars know the whole family would be away?
**Flag:** `flare{w0uld_th4t_b04rd1ng_p4ss_3v3n_w0rk?}`

## Solve
1. `FileGrabber/Documents/House while we're away.txt` and `Paris packing list.txt` give the dates (Dec 19 to Jan 3).
2. The twelve `*.pdf` files are boarding passes for AA 1990, ORD to CDG, 23 Dec. Each has no real text beyond the pass, plus one embedded image (a QR code).
3. Extract the image with PyMuPDF and decode with OpenCV (see `solve.py`).
4. Eleven QR codes decode to IATA boarding data, e.g. `M1MCCALLISTER/KATE EHX7K2M ORDCDGAA 1990 ...`. Kevin's decodes to the flag.
