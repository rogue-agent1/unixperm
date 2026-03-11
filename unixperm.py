#!/usr/bin/env python3
"""unixperm - Unix permission calculator. Zero deps."""
import sys,stat
def main():
    if len(sys.argv)<2:print('Usage: unixperm.py <755|rwxr-xr-x>');sys.exit(1)
    arg=sys.argv[1]
    if arg[0].isdigit():
        n=int(arg,8);m=stat.filemode(n|0o100000)
        print(f'Octal:   {arg}');print(f'Symbol:  {m[1:]}')
        for i,who in enumerate(['Owner','Group','Other']):
            d=int(arg[i]);r='r' if d&4 else '-';w='w' if d&2 else '-';x='x' if d&1 else '-'
            print(f'  {who}: {r}{w}{x}')
    else:
        s=arg.replace('-','');n=0
        for i,c in enumerate(arg[:9]):
            if c!='-':n|=1<<(8-i)
        print(f'Symbol: {arg}');print(f'Octal:  {oct(n)[2:]}')
if __name__=='__main__':main()
