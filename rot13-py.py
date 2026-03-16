#!/usr/bin/env python3
"""ROT13 and ROT-N cipher."""
import sys,argparse,codecs
def rotn(text,n):
    result=[]
    for c in text:
        if c.isalpha():
            base=ord('A') if c.isupper() else ord('a')
            result.append(chr((ord(c)-base+n)%26+base))
        else: result.append(c)
    return "".join(result)
def main():
    p=argparse.ArgumentParser();p.add_argument("text",nargs="?");p.add_argument("-n",type=int,default=13)
    a=p.parse_args();text=a.text or sys.stdin.read()
    print(rotn(text,a.n))
if __name__=="__main__": main()
