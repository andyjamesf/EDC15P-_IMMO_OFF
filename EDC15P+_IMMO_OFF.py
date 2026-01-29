import os
import sys
import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Sequências em hexadecimal
IMMO_ON = bytes([0x08, 0x00, 0x2C, 0x01, 0x08])
IMMO_OFF = bytes([0x08, 0x00, 0x2C, 0xFF, 0x08])

def ask(msg):
    return input(msg).strip()

def error(msg):
    print(f"\n[ERROR] {msg}")
    sys.exit(1)

def log(msg):
    print(msg)
    with open(LOGFILE, "a") as f:
        f.write(msg + "\n")

print("\n" + "=" * 40)
print("     EDC15P+ IMMO OFF TOOL (Terminal)")
print("=" * 40 + "\n")

# ---------- STEP 1: LIST BIN FILES ----------
bin_files = [f for f in os.listdir(BASE_DIR) if f.lower().endswith(".bin")]

if not bin_files:
    error("No .bin files found in the tool directory")

print("BIN files found:\n")
for i, f in enumerate(bin_files, start=1):
    print(f"{i}) {f}")

choice = ask("\nSelect BIN file number:\n> ")

if not choice.isdigit() or not (1 <= int(choice) <= len(bin_files)):
    error("Invalid selection")

bin_name = bin_files[int(choice) - 1]
BIN_IN = os.path.join(BASE_DIR, bin_name)

# ---------- OUTPUT ----------
base, ext = os.path.splitext(bin_name)
DEFAULT_OUT = base + "_IMMO_OFF.bin"
BIN_OUT = os.path.join(BASE_DIR, DEFAULT_OUT)

# ---------- LOG ----------
LOGFILE = os.path.join(BASE_DIR, base + "_IMMO_OFF.log")

log("\n" + "=" * 60)
log(f"Execution   : {datetime.datetime.now()}")
log(f"Input BIN   : {bin_name}")
log(f"Output BIN  : {DEFAULT_OUT}")

# ---------- OPEN BIN ----------
with open(BIN_IN, "rb") as f:
    data = bytearray(f.read())

log(f"BIN size: {len(data)} bytes")

# ---------- SEARCH SEQUENCES ----------
def find_sequence(data, sequence):
    positions = []
    for i in range(len(data) - len(sequence) + 1):
        if data[i:i+len(sequence)] == sequence:
            positions.append(i)
    return positions

# Procurar IMMO ON
immo_on_positions = find_sequence(data, IMMO_ON)
log(f"\n[*] Searching for IMMO ON sequence (08 00 2C 01 08)...")
log(f"[*] Found {len(immo_on_positions)} occurrence(s)")

if immo_on_positions:
    # Encontrou IMMO ON
    print(f"\n[✓] IMMO ON sequence found ({len(immo_on_positions)} occurrence(s))")
    for pos in immo_on_positions:
        print(f"    Position: 0x{pos:X}")
        log(f"    Position: 0x{pos:X}")
    
    confirm = ask("\nDo you want to change to IMMO OFF? (y/n): ").lower()
    
    if confirm == "y":
        if os.path.exists(BIN_OUT):
            error("Output file already exists")
        
        # Aplicar patch
        for pos in immo_on_positions:
            data[pos:pos+len(IMMO_OFF)] = IMMO_OFF
            log(f"[+] Patched at position 0x{pos:X}")
        
        # Escrever ficheiro
        with open(BIN_OUT, "wb") as f:
            f.write(data)
        
        log(f"[✓] BIN written successfully ({len(immo_on_positions)} patch(es) applied)")
        print(f"\n[✓] IMMO OFF applied successfully!")
        print(f"[✓] Output file: {DEFAULT_OUT}")
    else:
        log("[*] Operation cancelled by user")
        print("\n[*] Operation cancelled")
else:
    # Não encontrou IMMO ON, procurar IMMO OFF
    log(f"\n[*] IMMO ON not found. Searching for IMMO OFF sequence (08 00 2C FF 08)...")
    immo_off_positions = find_sequence(data, IMMO_OFF)
    log(f"[*] Found {len(immo_off_positions)} occurrence(s)")
    
    if immo_off_positions:
        # Já tem IMMO OFF
        print(f"\n[✓] IMMO OFF sequence found ({len(immo_off_positions)} occurrence(s))")
        print("[i] This map already has IMMO OFF!")
        for pos in immo_off_positions:
            print(f"    Position: 0x{pos:X}")
            log(f"    Position: 0x{pos:X}")
        log("[i] Map already has IMMO OFF")
    else:
        # Não encontrou nenhuma das sequências
        print("\n[!] Neither IMMO ON nor IMMO OFF sequence found")
        print("[!] This may not be a compatible ECU map")
        log("[!] No IMMO found in the file")

log("=" * 60)
print("\n[✓] Process completed")
