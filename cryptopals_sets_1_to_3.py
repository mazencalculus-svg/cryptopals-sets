
import random
from Crypto.Cipher import AES
from Crypto.Util.number import bytes_to_long,long_to_bytes
import base64

key = b'\x8ce\x1ct\xf1S:E_\xc2k\xb6\xf0\xe7\xb3\x88'
text = "i am mazenmazenai am mazenmazenai am mazenmazenai am mazenmazenai am mazenmazena"
sec = text + base64.b64decode("Um9sbGluJyBpbiBteSA1LjAKV2l0aCBteSByYWctdG9wIGRvd24gc28gbXkgaGFpciBjYW4gYmxvdwpUaGUgZ2lybGllcyBvbiBzdGFuZGJ5IHdhdmluZyBqdXN0IHRvIHNheSBoaQpEaWQgeW91IHN0b3A/IE5vLCBJIGp1c3QgZHJvdmUgYnkK").decode("utf8")
ans = bytearray()
def oracle(text):
    text = text + (base64.b64decode("Um9sbGluJyBpbiBteSA1LjAKV2l0aCBteSByYWctdG9wIGRvd24gc28gbXkgaGFpciBjYW4gYmxvdwpUaGUgZ2lybGllcyBvbiBzdGFuZGJ5IHdhdmluZyBqdXN0IHRvIHNheSBoaQpEaWQgeW91IHN0b3A/IE5vLCBJIGp1c3QgZHJvdmUgYnkK")).decode("utf8")
    global  key
    ans = bytearray()
    text_bin = text.encode("utf-8")
    if len(text_bin) % 16:
        pad_len = 16 - (len(text_bin) % 16)
        text_bin += bytes([pad_len] * pad_len)
    if random.randint(1,1) == 1:
            cipher = AES.new(key,AES.MODE_ECB)
    else:
            iv = random.randint(0,2**128-1).to_bytes(16)
            cipher = AES.new(key,AES.MODE_CBC,iv)
    for i in range(0,len(text_bin),16):
        ans += cipher.encrypt(text_bin[i:i+16])
    return ans.hex()
def detect (oracle):
      text = "a"*64
      res = oracle(text)
      if res[:32] == res[32:64]:
            return "ecb"
      else:
            return "cbc"
      
def decr():
    last_byte = {}
    pre = len(oracle("a"*0))
    for i in range(0,100):
            if len(oracle("a"*i)) == pre:
                  pass
            else:
                leng = (len(oracle("a"*i)) - pre) // 2 - 1
                break

    if detect(oracle) == 'ecb':
        text = ""
        
        for i in range(1,pre//2+1):
            if (i % 16 == 1) and (i > 1):
                leng = 15
            b = (i-1) // 16
            know = "a"*(leng)
            mat = oracle(know)[b*32:(b+1)*32]
            for j in range(255):
                c = chr(j)
                if mat == oracle(know+text+c)[b*32:(b+1)*32]:
                    text += c
                    leng -= 1
                    break
                
        return text
print(len(decr()))
print(decr())


def profile_for(email):
    global users,users_dict
    email = email.split("&")[0].split("=")[0]
    if email in users_dict:
        pass
    else:
        users += 1
        users_dict[email] = users
    return oracle("email="+email+"&uid="+str(users_dict[email])+"&role=user")



import random
from Crypto.Cipher import AES
from Crypto.Util.number import bytes_to_long,long_to_bytes
import base64

key = b'\x8ce\x1ct\xf1S:E_\xc2k\xb6\xf0\xe7\xb3\x88'
text = "i am mazenmazenai am mazenmazenai am mazenmazenai am mazenmazenai am mazenmazena"
sec = base64.b64decode("Um9sbGluJyBpbiBteSA1LjAKV2l0aCBteSByYWctdG9wIGRvd24gc28gbXkgaGFpciBjYW4gYmxvdwpUaGUgZ2lybGllcyBvbiBzdGFuZGJ5IHdhdmluZyBqdXN0IHRvIHNheSBoaQpEaWQgeW91IHN0b3A/IE5vLCBJIGp1c3QgZHJvdmUgYnkK").decode("utf8")
ans = bytearray()
def oracle(text):
    sec =  base64.b64decode("Um9sbGluJyBpbiBteSA1LjAKV2l0aCBteSByYWctdG9wIGRvd24gc28gbXkgaGFpciBjYW4gYmxvdwpUaGUgZ2lybGllcyBvbiBzdGFuZGJ5IHdhdmluZyBqdXN0IHRvIHNheSBoaQpEaWQgeW91IHN0b3A/IE5vLCBJIGp1c3QgZHJvdmUgYnkK")
    #text = text + (sec).decode("utf8")
    global  key
    ans = bytearray()
    text_bin = text.encode("utf-8")
    if len(text_bin) % 16:
        pad_len = 16 - (len(text_bin) % 16)
        text_bin += bytes([pad_len] * pad_len)
    if random.randint(1,1) == 1:
            cipher = AES.new(key,AES.MODE_ECB)
    else:
            iv = random.randint(0,2**128-1).to_bytes(16)
            cipher = AES.new(key,AES.MODE_CBC,iv)
    for i in range(0,len(text_bin),16):
        ans += cipher.encrypt(text_bin[i:i+16])
    return ans.hex()
def detect (oracle):
      text = "a"*64
      res = oracle(text)
      if res[:32] == res[32:64]:
            return "ecb"
      else:
            return "cbc"
      
def decr():
    last_byte = {}
    pre = len(oracle("a"*0))
    for i in range(0,100):
            if len(oracle("a"*i)) == pre:
                  pass
            else:
                leng = (len(oracle("a"*i)) - pre) // 2 - 1
                break

    if detect(oracle) == 'ecb':
        text = ""
        
        for i in range(1,pre//2+1):
            if (i % 16 == 1) and (i > 1):
                leng = 15
            b = (i-1) // 16
            know = "a"*(leng)
            mat = oracle(know)[b*32:(b+1)*32]
            
            for j in range(0,255):
                c = chr(j)
                if mat == oracle(know+text+c)[b*32:(b+1)*32]:
                    text += c
                    leng -= 1
                    break
                
        return text

def parse(text):
    encoded = {}
    l = text.split("&")
    for i in range(len(l)):
        encoded[l[i].split("=")[0]] = l[i].split("=")[1]
    return str(encoded)
users = 0
users_dict = {}
def profile_for(email):
    global users,users_dict
    email = email.split("&")[0].split("=")[0]
    if email in users_dict:
        pass
    else:
        users += 1
        users_dict[email] = users
    return oracle("email="+email+"&uid="+str(users_dict[email])+"&role=user")




cipher = AES.new(key,AES.MODE_ECB)
def atack_parse():
    
    pass
print(profile_for("rolerole12rolem"))
print(profile_for("mazen@gmail.com"))
print(cipher.decrypt(bytes.fromhex(profile_for("mazen@gmail.com"))))



import random
from Crypto.Cipher import AES
from Crypto.Util.number import bytes_to_long,long_to_bytes
import base64
n = random.randint(0,64)
key = b'\x8ce\x1ct\xf1S:E_\xc2k\xb6\xf0\xe7\xb3\x88'
pre = random.randint(0,2**(n*8)-1).to_bytes(n)
text = "i am mazenmazenai am mazenmazenai am mazenmazenai am mazenmazenai am mazenmazena"
sec = base64.b64decode("Um9sbGluJyBpbiBteSA1LjAKV2l0aCBteSByYWctdG9wIGRvd24gc28gbXkgaGFpciBjYW4gYmxvdwpUaGUgZ2lybGllcyBvbiBzdGFuZGJ5IHdhdmluZyBqdXN0IHRvIHNheSBoaQpEaWQgeW91IHN0b3A/IE5vLCBJIGp1c3QgZHJvdmUgYnkK").decode("utf8")
ans = bytearray()
def oracle(text):
    global pre
    sec =  base64.b64decode("Um9sbGluJyBpbiBteSA1LjAKV2l0aCBteSByYWctdG9wIGRvd24gc28gbXkgaGFpciBjYW4gYmxvdwpUaGUgZ2lybGllcyBvbiBzdGFuZGJ5IHdhdmluZyBqdXN0IHRvIHNheSBoaQpEaWQgeW91IHN0b3A/IE5vLCBJIGp1c3QgZHJvdmUgYnkK")
    text = text + (sec).decode("utf8")
    global  key
    ans = bytearray()
    text_bin = bytes.fromhex(pre.hex())+text.encode("utf-8")
    if len(text_bin) % 16:
        pad_len = 16 - (len(text_bin) % 16)
        text_bin += bytes([pad_len] * pad_len)
    if random.randint(1,1) == 1:
            cipher = AES.new(key,AES.MODE_ECB)
    else:
            iv = random.randint(0,2**128-1).to_bytes(16)
            cipher = AES.new(key,AES.MODE_CBC,iv)
    for i in range(0,len(text_bin),16):
        ans += cipher.encrypt(text_bin[i:i+16])
    return ans.hex()
def detect (oracle):
      text = "a"*64
      res = oracle(text)
      if res[:32] == res[32:64]:
            return "ecb"
      else:
            return "cbc"
      
def decr():
    pre = oracle("a")
    m = -1
    for m in range(0,1+(len(pre) // 32)):
            off = 1
            pre = oracle("a"*off)
            curr = oracle("a"*(off+1))
            if curr[m*32:32*m+32] != pre[m*32:32*m+32]:
                    mm = m
                    break
    while curr[mm*32:32*m+32] != pre[mm*32:32*mm+32]:
                off +=1
                pre = oracle("a"*off)
                curr = oracle("a"*(off+1))

    pre = len(oracle("a"*0))
    if True:
        text = ""
        leng = 15 + off
        for i in range(1,pre//2+1):
            if (i % 16 == 1) and (i > 1):
                leng = 15 + off
            b = (i-1) // 16 + 1 + mm
            know = "a"*(leng)
            mat = oracle(know)[b*32:(b+1)*32]
            
            for j in range(0,255):
                c = chr(j)
                if mat == oracle(know+text+c)[b*32:(b+1)*32]:
                    text += c
                    leng -= 1
                    break
        return text
        

def parse(text):
    encoded = {}
    l = text.split("&")
    for i in range(len(l)):
        encoded[l[i].split("=")[0]] = l[i].split("=")[1]
    return str(encoded)
users = 0
users_dict = {}
def profile_for(email):
    global users,users_dict
    email = email.split("&")[0].split("=")[0]
    if email in users_dict:
        pass
    else:
        users += 1
        users_dict[email] = users
    return oracle("email="+email+"&uid="+str(users_dict[email])+"&role=user")




cipher = AES.new(key,AES.MODE_ECB)
def atack_parse():
    firstpart = profile_for("maze@gmail")[:32]
    middle_part = profile_for("maze@gmail.com")[32:64]
    final_pard = profile_for("maze@gmail"+"admin" + bytes([11] * 11).decode("utf-8"))[32:64]
    total = firstpart + middle_part + final_pard
    return total

print(decr(),n)


def app(text):
    soso = AES.new(key,AES.MODE_CBC,iv)
    f1 = "comment1=retertre%20MCwts;userdatwetera=trtewtatrat"
    f2 = r";comment2=%20like%20a%20pound%20of%20bacon"
    q = 0
    for i in range(len(text)):
        if q:
             q = 0
             continue
        if text[i] == ";" or text[i] == "=":
            text = text[:i] + '"' + text[i] + '"' + text[i+1:]
            q = 1
    text = f1 + text + f2
    text_bin = text.encode("utf-8")
    if len(text_bin) % 16:
        pad_len = 16 - (len(text_bin) % 16)
        text_bin += bytes([pad_len] * pad_len)
     
    return soso.encrypt(text_bin)

def admin(text):
    soso2 = AES.new(key,AES.MODE_CBC,iv)
    ans = bytes.fromhex(soso2.decrypt(text).hex()).decode("utf-8",errors="replace")
    f = ans.find(";admin=true;")
    if f == -1:
         return False
    else:
         return True


target = ";admin=true;"
pre = app("a")
pre2 = app("b")
for i in range(len(pre)):
     if pre[i] != pre2[i]:
          size = i
          break
play = (32+16- (size % 16))*"a"
if size % 16:
     size += 16- (size % 16)

cryp = app(play)
koko1 = bytearray(cryp)


for i in range(len(target)):
            koko1[i+size] = koko1[i+size] ^ ord("a") ^ ord(target[i])

print(admin(koko1))



def sel():
    global iv,key
    lines = []
    n = random.randint(0,9)
    with open("st.txt") as f:
        for line in f:
            lines.append(line)
    string = lines[n].strip()
    string_bin = string.encode("utf-8")
    if len(string_bin) % 16:
        pad_len = 16 - (len(string_bin) % 16)
        string_bin += bytes([pad_len] * pad_len)
    cipher  = AES.new(key,AES.MODE_CBC,iv)
    enc = cipher.encrypt(string_bin)
    return enc
def desel(enc):
     cipher = AES.new(key,AES.MODE_CBC,iv)
     text = cipher.decrypt(enc)
     return bool(depad(text))

toto12 = sel()
shosho = bytearray(toto12).copy()   
def paddint_atack(input):
    global iv
    iv = bytearray(iv)
    toto = bytearray(input)
    lyuy = []
    orig = toto.copy()
    superorig = iv.copy() + toto.copy()
    for shalm in range(0,len(superorig),16):
        toto = superorig.copy()
        toto = toto[:len(toto)-16*(shalm //  16)]
        orig2 = toto.copy()
        if len(toto) == 16:
             break
        if desel(toto):
                for i in range(len(toto)-32,len(toto)-16):
                        toto[i] =  1
                        if not desel(toto):
                            pad = i
                            break
                pad_len = 16 - pad % 16
                padded = bytearray(bytes([pad_len]*pad_len))
                d = xor(orig2[pad:len(toto)-16],padded)
                toto = orig2.copy()
                pad -=1
                
        else:   
                for i in range(256):
                    toto[len(toto)-17] = i
                    if desel(toto):
                            pad_len = 1
                            padded = bytearray(bytes([pad_len]*pad_len))
                            d = bytearray([i ^ padded[0]])
                            if True or chr(d[0] ^ orig[len(toto)-17]).lower().isalnum() or (chr(d[0] ^ orig[len(toto)-17]) == "="):
                                lyuy.append(chr(d[0] ^ orig2[len(toto)-17]))
                                toto = orig2.copy()
                                pad = len(toto)-18
        for i in range(16-pad_len):
                        #print(i,pad_len,len(d),ci.decrypt(orig2))
                        pad_len +=1
                        padded = bytearray(bytes([pad_len]*pad_len))
                        toto = toto[:pad+1] + xor(d,padded[1:]) + toto[len(toto)-16:]
                        for iop in range(256):
                                toto[pad] = iop
                                #print(ci.decrypt(toto))
                                if desel(toto):
                                    if chr(iop ^ padded[0] ^ orig2[pad]).lower().isalnum() or chr(iop ^ padded[0] ^ orig2[pad]) == "=":
                                        d = bytearray([iop ^ padded[0]]) + d
                                        lyuy.append(chr(iop ^ padded[0] ^ orig2[pad]))
                                        pad -= 1
                                        break
    for i in range(16):
        break
        lyuy.append("_")
    ll = lyuy[::-1]  
    return "".join(ll)
ten = AES.new(key,AES.MODE_CBC,ajdflkadjs)
final = paddint_atack(toto12)
if depad(ten.decrypt(shosho)):
    finalCheck = depad((ten.decrypt(shosho)))
else:
     finalCheck = (ten.decrypt(shosho))
'''print(final)
print(finalCheck)
print(final.encode("utf-8"))'''
jjj = []
with open("st.txt") as f:
    for line in f:
         jjj.append(line.strip())
if final in jjj:
     print("horray!!")



word1 = data[4]
word2 = data[-3]
final = xor(word1,word2)
print(xor(final[33:33+2],b"th"))
superset = set()
allowed = "':; ,.-!?"

for byte in range(32,len(word1)):
    superset = set()
    for j in range(255):
                if chr(j).isascii():
                        superset.add(chr(j))
    for i in range(len(data)):
            if byte >= len(data[i]):
                 continue
            s = set()
            diff = int(xor(word1,data[i])[byte])
            for j in range(256):
                c = j
                if ((chr(c ^ diff).isalpha() or (chr(c ^ diff) in allowed )) and ((chr(c).isalpha() or (chr(c) in allowed)))):
                        s.add(chr(c).lower())
                        #print(chr(c),chr(c ^ diff),end=" , ")
            superset = superset.intersection(s)
            #print("----------")
    print(superset,byte)

guess = b"I have passed with a nod of the head"



n  = 624
r = 31
w = 32
m = 397
lower_mask = (1 << r) - 1
upper_mask = (~ lower_mask) & ((1 << w) - 1)
seed = 6294
l = 18
a = 0x9908B0DF
u = 11
d = 0xFFFFFFFF
b = 0x9D2C5680
c = 0xEFC60000
s = 7
t = 15
index = n
mt = [0] * n
def seed_mt(seed):
     global n,r,w,m,lower_mask,upper_mask,l,a,u,s,b,c,s,t,index,mt
     mt[0] = seed & 0xffffffff
     fo = 1812433253
     for i in range(1, n):
        mt[i] = (fo * (mt[i-1] ^ (mt[i-1] >> 30)) + i) & 0xffffffff
     index = n

     return mt
def twist():
     global n,r,w,m,lower_mask,upper_mask,l,a,u,s,b,c,s,t,index,mt
     for i in range(n):
        x = (mt[i] & upper_mask) + (mt[(i+1) % n] & lower_mask)
        xA = x >> 1
        if x % 2:
             xA = xA ^ a
        mt[i] = mt[(i + m) % n] ^ xA
     index = 0

def extract_number():
     global n,r,w,m,lower_mask,upper_mask,l,a,u,s,b,c,s,t,index,mt
     if index >= n:
         if index > n:
          print("error")
         twist()
 
     y  = mt[index]
     y = y ^ ((y >> u) & d)
     y = y ^ ((y << s) & b)
     y = y ^ ((y << t) & c)
     y = y ^ (y >> l)
 
     index = index + 1
     return y & (int("1"*w,2))

mt = seed_mt(seed)
rng = random.Random(seed)   # same seed
py_numbers = [rng.getrandbits(32) for _ in range(10)]
print([extract_number() for _ in range(10)])
print(py_numbers)



h = routine()
print(h)
mts = 2873217059
mskseed = 0x69e0b769
curr = time.time()
for i in range(35,1005):
     ss = seed_mt(int(curr-i))
     if extract_number() == h:
          print(curr-i)
          seedy = int(curr-i)
mt = seed_mt(int(seedy))
print(extract_number())



for i in range(len(mtot)-1,-1,-1):
        xA = mtot[(i + m) % n] ^ mtot[i]
        if (mtot[(i+1) % n] & 1):
             xA = xA ^ a
        x = (xA << 1) + (mtot[(i+1) % n] & 1)
        
        mtot[i] = x & upper_mask
        if i != n-1:
            mtot[(i+1) % n] = (mtot[(i+1) % n] & upper_mask) | (x & lower_mask)



def atack_seed(inmp):
    global n,r,w,m,lower_mask,upper_mask,l,a,u,s,b,c,s,t,index
    y = inmp ^ (inmp >> l)
    y = (((int("1"*17,2) & y) << t) & c) ^ y
    l1 = int("1"*7,2) & y
    l2 = ((l1 << s) & b) & (int("1"*7,2) << s)
    l2 = (y  ^ l2) & (int("1"*7,2) << s)

    l3 = ((l2 << s) & b) & (int("1"*7,2) << 14)
    l3 = (y  ^ l3)  & (int("1"*7,2) << 14)

    l4 = ((l3 << s) & b) & (int("1"*7,2) << 21)
    l4 = (y  ^ l4)  & (int("1"*7,2) << 21)

    l5 = ((l4 << s) & b) & (int("1"*7,2) << 28)
    l5 = (y  ^ l5)  & (int("1"*7,2) << 28)
    y = l1 + l2  + l3  + l4+l5
    l1 = (int("1"*11,2)<< 21) & y

    l2 = ((l1 >> 11)) 
    l2 = (y  ^ l2) & (int("1"*11,2) << 10)

    l3 = ((l2 >> 11)) 
    l3 = (y  ^ l3)  & (int("1"*10,2))
    y = l1+l2+l3
    return y

ty = 60
seed_mt(seed)
kokko = mt.copy()
output = []
for i in range(n):
     output.append(extract_number())
mtot = [0] * n
for i in range(len(mt)):
     mtot[i] = atack_seed(output[i])

print(mtot[0])
for i in range(len(mtot)-1,-1,-1):
        xA = mtot[(i + m) % n] ^ mtot[i]
        msb = xA & upper_mask
        if msb:
             xA = xA ^ a 
             x = (xA << 1) + 1
        else:
             x = (xA << 1) 
        
        mtot[i] = x & upper_mask
        if i != n-1:
            mtot[(i+1) % n] = (mtot[(i+1) % n] & upper_mask) | (x & lower_mask)
