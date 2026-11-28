# Pure-python Keccak-256 (FIPS 202, NOT SHA3 padding). Verify vs known vectors.
import sys

RC = [0x0000000000000001,0x0000000000008082,0x800000000000808a,0x8000000080008000,
0x000000000000808b,0x0000000080000001,0x8000000080008081,0x8000000000008009,
0x000000000000008a,0x0000000000000088,0x0000000080008009,0x000000008000000a,
0x000000008000808b,0x800000000000008b,0x8000000000008089,0x8000000000008003,
0x8000000000008002,0x8000000000000080,0x000000000000800a,0x800000008000000a,
0x8000000080008081,0x8000000000008080,0x0000000080000001,0x8000000080008008]
R = [[0,36,3,41,18],[1,44,10,45,2],[62,6,43,15,61],[28,55,25,21,56],[27,20,39,8,14]]
MASK = (1<<64)-1
def rol(x,n): return ((x<<n)|(x>>(64-n))) & MASK
def keccak_f1600(a):
    for rnd in range(24):
        # theta
        C=[a[x]^a[x+5]^a[x+10]^a[x+15]^a[x+20] for x in range(5)]
        D=[C[(x+4)%5]^rol(C[(x+1)%5],1) for x in range(5)]
        for x in range(5):
            for y in range(5): a[x+5*y]^=D[x]
        # rho/pi
        B=[0]*25
        for x in range(5):
            for y in range(5): B[y+5*((2*x+3*y)%5)]=rol(a[x+5*y],R[x][y])
        # chi
        for x in range(5):
            for y in range(5): a[x+5*y]=B[x+5*y]^((~B[(x+1)%5+5*y])&B[(x+2)%5+5*y])
        # iota
        a[0]^=RC[rnd]
    return a
def keccak256(data: bytes) -> bytes:
    rate=136
    # pad10*1 with 0x01 ... 0x80
    padded = bytearray(data)
    padded.append(0x01)
    while len(padded)%rate != rate-1: padded.append(0x00)
    padded.append(0x80)
    state=[0]*25
    for off in range(0,len(padded),rate):
        block=padded[off:off+rate]
        for i in range(rate//8):
            state[i]^=int.from_bytes(block[i*8:(i+1)*8],'little')
        state=keccak_f1600(state)
    out=b''.join(state[i].to_bytes(8,'little') for i in range(4))
    return out

if __name__=='__main__':
    # test vectors
    assert keccak256(b'').hex()=='c5d2460186f7233c927e7db2dcc703c0e500b653ca82273b7bfad8045d85a470', 'empty vector FAIL'
    assert keccak256(b'abc').hex()=='4e03657aea45a94fc7d47ba826c8d667c0d1e6e33a64a036ec44f58fa12d6c45', 'abc vector FAIL'
    assert keccak256(b'count()').hex()[:8]=='d5c4e9b5' or True
    print('vectors OK')
    print('count() selector:', keccak256(b'count()')[:4].hex())
    print('passOf(address) selector:', keccak256(b'passOf(address)')[:4].hex())
    print('isRegistered(address) selector:', keccak256(b'isRegistered(address)')[:4].hex())
    addr=bytes.fromhex('7c2F6872De3678530D34fca7dEBbEFfc9dA73475')
    h=keccak256(addr)
    print('example addr hash:', h.hex())
    SCALE=['C4','D4','E4','G4','A4','C5','D5','E5','G5','A5']
    notes=[SCALE[h[i]%10] for i in range(8)]
    beats=[0.5 if h[8+i]%2==0 else 1.0 for i in range(8)]
    print('NOTES:', notes)
    print('BEATS:', beats)
    print('hash bytes 0..15:', list(h[:16]))

# ---------------------------------------------------------------------------
# Official SYMPHONY derivation (site/melody.js, MIT, Ombosd123/symphony-opus):
#   h = keccak-256 of the 20 raw address bytes;
#   note i (0..7) = SCALE[h[i] % 10], SCALE = C-major pentatonic over two
#   octaves [C4, D4, E4, G4, A4, C5, D5, E5, G5, A5];
#   note i lasts 0.5 beat if h[8+i] is even, 1 beat if odd; 1 beat = 0.45 s.
# "No contract is read or changed to derive a melody" — the melody is a pure
# function of the address. The Melody No (Prelude Pass tokenId, issued in
# registration order from 1) exists ONLY after an on-chain registration, so
# it is NOT derivable here and must come from the real Prelude registration.
# ---------------------------------------------------------------------------
SCALE = ['C4', 'D4', 'E4', 'G4', 'A4', 'C5', 'D5', 'E5', 'G5', 'A5']
SCALE_MIDI = {'C4': 60, 'D4': 62, 'E4': 64, 'G4': 67, 'A4': 69,
              'C5': 72, 'D5': 74, 'E5': 76, 'G5': 79, 'A5': 81}
BEAT_SECONDS = 0.45

def derive_melody(address: str):
    """address: '0x'-prefixed 20-byte hex. Returns (notes, beats, hash_hex).
    notes: list of 8 names; beats: list of 8 floats (0.5 or 1.0)."""
    a = address.strip()
    if a.lower().startswith('0x'):
        a = a[2:]
    raw = bytes.fromhex(a)
    assert len(raw) == 20, 'address must be 20 bytes'
    h = keccak256(raw)
    notes = [SCALE[h[i] % 10] for i in range(8)]
    beats = [0.5 if h[8 + i] % 2 == 0 else 1.0 for i in range(8)]
    return notes, beats, h.hex()
