#!/usr/bin/env python3
"""YesNo — Simple yes/no prompt. HamdenTwins Digital. MIT."""
import sys
def main():
    try:
        while True:
            r = input("Continue? [y/N] ").lower()
            if r in ('y','yes'): print("Yes!"); break
            if r in ('n','no',''): print("No."); sys.exit(1)
    except (KeyboardInterrupt, EOFError): print(); sys.exit(1)
if __name__=="__main__": main()
