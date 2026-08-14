#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Decode Madocsa2 item_proto (MIPX + MCOZ + TEA + LZO1X)."""
import struct, sys

KEY = [0x0002A4A1, 0x045415AA, 0x185A8BE7, 0x01AAD6AB]
M2_MAX_OFFSET = 0x0800

def m2(x):
    return x & 0xFFFFFFFF

def tea_decrypt_block(v0, v1, k):
    s = 0xC6EF3720
    delta = 0x61C88647
    for _ in range(32):
        v1 = m2(v1 - (m2(v0 + m2(16 * v0 ^ (v0 >> 5))) ^ m2(s + k[(s >> 11) & 3])))
        s = m2(s + delta)
        v0 = m2(v0 - (m2(v1 + m2(16 * v1 ^ (v1 >> 5))) ^ m2(s + k[s & 3])))
    return v0, v1

def tea_decrypt(data):
    out = bytearray(data)
    for i in range(0, len(out) - 7, 8):
        v0, v1 = struct.unpack_from("<II", out, i)
        v0, v1 = tea_decrypt_block(v0, v1, KEY)
        struct.pack_into("<II", out, i, v0, v1)
    return bytes(out)

def lzo1x_decompress(src):
    """LZO1X decompressor (Linux-kernel doc semantics, verified on item_proto)."""
    out = bytearray()
    ip = 0
    n = len(src)

    def integer():
        nonlocal ip
        length = 0
        while True:
            b = src[ip]; ip += 1
            if b:
                return length + b
            length += 0xFF
            if length > 0x100000:
                raise RuntimeError("too many zeros")

    def literal(count):
        nonlocal ip
        out.extend(src[ip:ip + count]); ip += count

    def copy(distance, length):
        if distance > len(out):
            raise RuntimeError("distance %d > bufsize %d" % (distance, len(out)))
        if distance > length:
            start = len(out) - distance
            out.extend(out[start:start + length])
        else:
            block = bytes(out[-distance:])
            while len(block) < length:
                block += block[:length - len(block)]
            out.extend(block[:length])

    state = 0
    first = src[ip]; ip += 1
    if first == 0x10:
        raise RuntimeError("invalid first 0x10")
    elif first <= 0x12:
        ip -= 1
    elif first <= 0x15:
        state = first - 0x11
        literal(state)
    else:
        state = 4
        literal(first - 0x11)
    while True:
        instruction = src[ip]; ip += 1
        if instruction < 0x10:
            if state == 0:
                length = instruction or integer() + 15
                state = length + 3
                if state < 4:
                    raise RuntimeError("literal too short")
            else:
                st = instruction & 0b11
                D = (instruction & 0b1100) >> 2
                H = src[ip]; ip += 1
                distance = (H << 2) + D + 1
                if st >= 4:
                    distance += 0x800
                    length = 3
                else:
                    length = 2
                copy(distance, length)
                state = 0
        elif instruction < 0x20:
            L = instruction & 0b111
            H = instruction & 0b1000
            length = L or integer() + 7
            argument = src[ip] | (src[ip + 1] << 8); ip += 2
            state = argument & 3
            distance = (H << 11) + (argument >> 2)
            if not distance:
                return bytes(out)
            copy(distance + 0x4000, length + 2)
        elif instruction < 0x40:
            L = instruction & 0b11111
            length = L or integer() + 31
            argument = src[ip] | (src[ip + 1] << 8); ip += 2
            state = argument & 3
            distance = (argument >> 2) + 1
            copy(distance, length + 2)
        else:
            if instruction < 0x80:
                length = 3 + ((instruction >> 5) & 1)
            else:
                length = 5 + ((instruction >> 5) & 3)
            H = src[ip]; ip += 1
            D = (instruction & 0b11100) >> 2
            state = instruction & 3
            distance = (H << 3) + D + 1
            copy(distance, length)
        if state:
            literal(state)
            state = 0

def parse_item(buf):
    return {
        "vnum": struct.unpack_from("<I", buf, 0)[0],
        "name": buf[29:54].split(b"\x00")[0],
        "type": buf[54],
        "subtype": buf[55],
        "gold": struct.unpack_from("<I", buf, 74)[0],
        "buy_price": struct.unpack_from("<I", buf, 78)[0],
    }

def main(path):
    with open(path, "rb") as f:
        raw = f.read()
    magic, ver, item_len, item_count, lzo_size = struct.unpack_from("<5I", raw, 0)
    print("header: magic=%r ver=%d item_len=%d item_count=%d lzo_size=%d" %
          (raw[:4], ver, item_len, item_count, lzo_size))
    hdr2 = struct.unpack_from("<4I", raw, 20)
    print("lzo header: magic=%r dec=%d comp=%d decomp=%d" %
          (raw[20:24], hdr2[0], hdr2[1], hdr2[2]))
    dec_size = hdr2[0]
    comp_size = hdr2[1]
    enc = raw[36:36 + dec_size]
    dec = tea_decrypt(enc)
    assert dec[:4] == b"MCOZ", dec[:8]
    print("TEA ok, MCOZ confirmed")
    comp = dec[4:4 + comp_size]
    out = lzo1x_decompress(comp)
    print("LZO ok, decompressed %d bytes (%d items)" % (len(out), len(out) // 152))
    return out

if __name__ == "__main__":
    data = main(sys.argv[1] if len(sys.argv) > 1 else
                "20110915_ymir_item_proto")
    if len(sys.argv) > 2 and sys.argv[2] == "dump":
        items = [parse_item(data[i:i + 152]) for i in range(0, len(data), 152)]
        for it in items[:50]:
            try:
                nm = it["name"].decode("euc-kr")
            except Exception:
                nm = repr(it["name"])
            print(it["vnum"], nm, "gold=%d" % it["gold"], "buy=%d" % it["buy_price"])
