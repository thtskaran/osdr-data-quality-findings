import struct, numpy as np, gzip
def read_cel(path):
    op = gzip.open if str(path).endswith('.gz') else open
    b = op(path,'rb').read()
    magic, ver, cols, rows, ncell, hl = struct.unpack('<6i', b[:24])
    assert magic == 64 and ver == 4, (magic, ver)
    p = 24 + hl
    for _ in range(2):  # algorithm, parameters
        n, = struct.unpack('<i', b[p:p+4]); p += 4 + n
    p += 4  # cell margin
    nout, nmask, nsub = struct.unpack('<3i', b[p:p+12]); p += 12
    dt = np.dtype([('m','<f4'),('s','<f4'),('n','<i2')])
    a = np.frombuffer(b[p:p+10*ncell], dtype=dt)
    return cols, rows, a['m'].astype(float), b[24:24+hl].decode('latin1')
