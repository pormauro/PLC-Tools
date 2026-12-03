"""Experimental mView R1.1 layout hypotheses; NEVER a native acceptance seal.

All constructors start from exact, CRC-verified native fixtures. The byte
offsets for WORD Lamp, shape brush/pen and new bevel enums are hypotheses
and deliberately isolated from the verified StyleCodec API. No write widgets.
"""
from __future__ import annotations
import struct
from sca_core import SCAError, decode_qstring, encode_qstring
from style_codec import StyleCodec, rgb565, put


def check(ok, why):
    if not ok:
        raise SCAError(why)


def edit_strings(body, edits):
    body = bytearray(body)
    for off, old, new in sorted(edits, reverse=True):
        value,end=decode_qstring(body,off)
        check(value==old, f"QString anchor {off}: {value!r} != {old!r}")
        body[off:end]=encode_qstring(new)
    return bytes(body)


def word_lamp_candidate(codec, addr, states, rect, *, bevel=1):
    """Infer WORD read descriptor and condition list from native BIT Lamp.

    Read width 3 is observed in other native 16-bit signed widget families;
    the three control descriptors, list count and chunk layout here are
    unverified in mView for WORD. Keep strictly offline until readback.
    States = [(integer, caption, background, foreground), ...].
    """
    check(addr in ("D0","D25","D26","D4","N100","N102","N104"), "unexpected read address")
    check(1<=len(states)<=32 and len({s[0] for s in states})==len(states),"invalid states")
    check(all(type(s[0]) is int and -32768<=s[0]<=32767 for s in states),"16-bit condition")
    obj=codec.template("lamp")
    b=obj.body
    check((obj.header_a,obj.header_b,len(b))==(0,1,392),"native lamp signature")
    check(decode_qstring(b,64)==("M60",76),"read address anchor")
    check(b[60:64]==bytes(4) and b[76:80]==bytes(4) and b[86:90]==bytes(4),"control flags")
    check(decode_qstring(b,80)==("",86) and decode_qstring(b,90)==("",96),"limits anchors")
    check(int.from_bytes(b[96:100],"little")==2,"state count anchor")
    # Both state blocks have an equal layout; derive it from the fixture.
    blocks=[b[100:246],b[246:392]]
    for chunk,cond in zip(blocks,("0","1")):
        check(decode_qstring(chunk,44)==("",50),"state caption anchor")
        check(decode_qstring(chunk,50)==("Tahoma",68),"state font anchor")
        check(decode_qstring(chunk,118)==(cond,126),"state condition anchor")
        check(decode_qstring(chunk,130)==("",136) and decode_qstring(chunk,140)==("",146),"aux conditions")
    prefix=bytearray(b[:100])
    for off in (60,76,86):
        put(prefix,off,1,3)
    put(prefix,24,1,bevel)
    put(prefix,96,4,len(states))
    prefix=edit_strings(prefix,[(64,"M60",addr)])
    result=[]
    for value,caption,bg,fg in states:
        chunk=bytearray(blocks[0])
        put(chunk,0,2,rgb565(bg))
        put(chunk,4,1,1)
        put(chunk,73,1,1)
        put(chunk,74,2,rgb565(fg))
        # Native Lamp alignment is already 4 (middle/center candidate).
        result.append(edit_strings(chunk,[(44,"",caption),(118,"0",str(value))]))
    obj.body=prefix+b"".join(result)
    obj.set_rect(rect)
    check(obj.strings.count(addr)==1,"read address repeated")
    return obj


def rounded_candidate(codec, rect, fill="#087F9D"):
    """Exact native round rectangle; inferred pen color 24 / brush color 40."""
    obj=codec.template("round_rectangle")
    b=bytearray(obj.body)
    check((obj.header_a,obj.header_b,len(b))==(4,0,56),"round rectangle signature")
    check(b[20:].hex()=="000000000000000001000000010000000000000000000000010000000000000000000000","native shape style changed")
    for off in (24,40):
        put(b,off,2,rgb565(fill))
    obj.body=bytes(b)
    return obj.set_rect(rect)


def nav_bevel_candidate(obj, bevel):
    """Experimental enum only; 0/1 native circle variants; 2..8 unverified."""
    check((obj.header_a,obj.header_b)==(1,2) and obj.body[24] in (0,1),"native nav expected")
    check(type(bevel) is int and 0<=bevel<=8,"probe enum outside range")
    b=bytearray(obj.body)
    put(b,24,1,bevel)
    out=obj.clone()
    out.body=bytes(b)
    check(out.body[-4:]==obj.body[-4:],"destination changed")
    return out


def progress_max_candidate(codec, rect, *, read="N110", maximum="N112"):
    """Synthetic-only probe; dynamic Max QString and DINT32 widths unverified.

    DO NOT add to a machine candidate: zero/visibility are not established.
    Default variables are HMI internal, not PLC addresses.
    """
    check((read,maximum)==("N110","N112"),"synthetic-only progress")
    obj=codec.template("progress_constant")
    b=bytearray(obj.body)
    check((obj.header_a,obj.header_b,len(b))==(6,1,108),"progress fixture signature")
    for off in (60,76,92):
        check(b[off]==3,"16-bit flag anchor")
        put(b,off,1,5)
    obj.body=edit_strings(b,[(64,"D30",read),(80,"100",maximum)])
    return obj.set_rect(rect)
