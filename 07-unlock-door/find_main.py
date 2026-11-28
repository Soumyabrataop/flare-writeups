import struct, sys
d = open(sys.argv[1], 'rb').read()
p = d.find(bytes([0xf1,0xff,0xff,0xff,0,0,1,8]))      # pclntab magic (Go 1.20+)
nfunc, nfiles, ts, fn, cu, ft, pt, pl = struct.unpack_from('<8Q', d, p+8)
for k in range(nfunc):
    eo, fo = struct.unpack_from('<II', d, p+pl+k*8)
    no = struct.unpack_from('<i', d, p+pl+fo+4)[0]
    s = p+fn+no
    name = d[s:d.index(b'\0', s)].decode('latin1')
    if name.startswith('main.'):
        print(hex(ts+eo), name)
