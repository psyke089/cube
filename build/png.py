import zlib,struct,sys
def u(n):return struct.pack('>I',n)
def chunk(t,data):return u(len(data))+t+data+u(zlib.crc32(t+data))
w,h=map(int,sys.argv[1:3])
raw=sys.stdin.buffer.read()
assert len(raw)==w*h*3
open(sys.argv[3],'wb').write(b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',u(w)+u(h)+bytes([8,2,0,0,0]))+chunk(b'IDAT',zlib.compress(b''.join(b'\0'+raw[i:i+3*w] for i in range(0,len(raw),3*w)),8))+chunk(b'IEND',b''))
