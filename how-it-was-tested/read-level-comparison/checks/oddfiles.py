import urllib.request, zlib, bz2, lzma
for n in ['SRR14491894_1','SRR14491893_1','SRR14491887_1','SRR14491904_1']:
    u=f'https://osdr.nasa.gov/geode-py/ws/studies/OSD-391/download?source=datamanager&file=GLDS-391_wgs_{n}.fastq.gz'
    req=urllib.request.Request(u,headers={'User-Agent':'research-client/1.0','Range':'bytes=0-200000'})
    b=urllib.request.urlopen(req,timeout=90).read()
    res=[]
    for nm,fn in (('rawdeflate',lambda: zlib.decompressobj(-15).decompress(b)),('zlib',lambda: zlib.decompressobj(15).decompress(b)),('bz2',lambda: bz2.BZ2Decompressor().decompress(b)),('xz',lambda: lzma.LZMADecompressor().decompress(b))):
        try: o=fn(); res.append((nm,len(o),o[:60]))
        except Exception as e: res.append((nm,'err',str(e)[:30]))
    import collections
    ent=len(set(b[:4096]))
    print(n,len(b),'distinct bytes in first 4096:',ent,res)
