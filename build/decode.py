from pathlib import Path
import zlib,struct,sys
def heat(data,n):
    bits=''.join(f'{i:08b}' for i in data)
    p=0
    buf=bytearray()
    while len(buf)<n:
        if bits[p]=='1':
            buf.append(int(bits[p+1:p+9],2));p+=9
        else:
            d=int(bits[p+1:p+13],2)+1
            r=int(bits[p+13:p+17],2)+1;p+=17
            for _ in range(r): buf.append(buf[-d] if len(buf)>=d else 0)
    assert len(buf)==n and len(bits)-p<8
    return buf
def meat(data):
    p=0; active=False; buf=bytearray(); chars=b'0123456789. \nGX'
    while p<len(data):
        v=data[p];p+=1
        if v==255 and data[p]==255:
            command=data[p+1];p+=2
            if command in (251,250,249):active=command==251
            elif command in (247,246):chars=b'0123456789.E\nGX' if command==247 else b'0123456789. \nGX'
            else:raise ValueError(command)
        elif not active:buf.append(v)
        else:
            for i in (v&15,v>>4):
                if i==15:buf.append(data[p]);p+=1
                else:buf.append(chars[i])
                if buf[-1]==10:break
    return buf
for name in sys.argv[1:]:
 f=open(name,'rb')
 assert f.read(10)==b'GCDE\x01\0\0\0\x01\0'
 out=Path('build',Path(name).stem+'.txt').open('wb')
 blocks=0
 while h:=f.read(8):
    t,c,n=struct.unpack('<HHI',h)
    if c:h+=f.read(4)
    size=int.from_bytes(h[8:],'little') if c else n
    par=f.read(6 if t==5 else 2)
    data=f.read(size)
    assert zlib.crc32(h+par+data)==int.from_bytes(f.read(4),'little')
    blocks+=1
    if c==1:data=zlib.decompress(data)
    if c==3:data=heat(data,n)
    assert len(data)==n
    if t==1:
        assert par==b'\x02\0'
        out.write(meat(data))
    if t==3:Path('build',Path(name).stem+'.meta').write_bytes(data)
 out.close()
 print(name,blocks,'CRC32 OK')
