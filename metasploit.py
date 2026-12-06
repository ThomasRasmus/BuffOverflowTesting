# Buffer overflow concept in Python
'''
1. Run this metasploit.py in VS Code

2. Observe the vulnerable server (.c and .exe) via github link, github.com/stephenbradshaw/vulnserver 

3. Deploy 2 VMs for attacker (CSEC-Kali2) and target (CSEC-Windows10)

4. Turn off DEP (Data Execution Prevention) and ASLR (Address Space Layout Randomization) in VM OS

5. Run the vulnserver.exe via x32dbg to see registers value (EIP, EBP)
    - x64dbg.com (desktop application, must download)
    - x64.halb.it (online debugger tool)

6. In Class Activity 1 (fuzzer.py)

7. In Class Activity 2, Set up listener, run exploit.py

8. Generate malware & add NOP (No Operation) sled

9. Set up listener & hack the box
'''

# Buffer Overflow concept in Python
# Python is generally memory safe
# (unlike C/C++) Python manages memory automatically | performs bound checking on [lists] {dictionary} (tuple)
# Simulate buffer overflow logic via ctypes library

import ctypes # creates a fixed-size buffer in memory, ... mimics LLL programming

def simulate_overflow():
    buffer = ctypes.create_string_buffer(10) # create 10 bytes buffer in memory

    print(f"Buffer size: {len(buffer)} bytes")
    ui = input("Data to store: ").encode('utf-8')

    try:
        if(len(ui) > len(buffer)):
            print(f"\nWarning: Input length is {len(ui)} bytes")
            print("\nThis will overflow 10 byte allocation")

        # manually forcing write to show memory corruption
        # memmove () moves n bytes of data to the destination
        ctypes.memmove(ctypes.addressof(buffer), ui, len(ui))
        print("\nData successfully written to buffer")
        print(f"\nBuffer content: {buffer.value}")

    except ValueError as e:
        print(f"Caught a python error: {e}")
    except Exception as ex: # catches any std error that occurs outside of try block
        print(f"All other exceptions and failures: {ex}")

if __name__ == "__main__":
    simulate_overflow()