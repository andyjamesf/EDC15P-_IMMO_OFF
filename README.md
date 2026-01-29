# EDC15P+ IMMO OFF Tool

A command-line tool for disabling the immobilizer (IMMO) on EDC15P+ ECU firmware files.

## Description

This tool automates the process of patching EDC15P+ ECU binary files to disable the immobilizer system. It searches for specific byte sequences in the firmware and replaces them with the appropriate values to turn off the IMMO functionality.

### Features

- **Automatic Detection**: Scans for IMMO ON sequences in the firmware
- **Safe Patching**: Creates a new output file without modifying the original
- **Verification**: Detects if IMMO is already disabled
- **Detailed Logging**: Generates a log file with all operations performed
- **User-Friendly**: Interactive terminal interface with clear prompts

### How It Works

The tool searches for the IMMO ON byte sequence (`08 00 2C 01 08`) in the ECU firmware and replaces it with the IMMO OFF sequence (`08 00 2C FF 08`). The process:

1. Lists all `.bin` files in the tool directory
2. Allows user to select the target firmware file
3. Scans the file for IMMO sequences
4. Reports findings and positions
5. Optionally patches the file if IMMO ON is found
6. Creates a new file with `_IMMO_OFF.bin` suffix
7. Generates a detailed log file

## Installation

### Requirements

- Python 3.6 or higher
- No external dependencies required (uses only standard library)

### Setup

1. Clone this repository:
```bash
git clone https://github.com/yourusername/EDC15P-IMMO-OFF.git
cd EDC15P-IMMO-OFF
```

2. Place your ECU `.bin` files in the same directory as the script

## Usage

1. Run the tool:
```bash
python EDC15P+_IMMO_OFF.py
```

2. Select the BIN file from the list when prompted

3. Confirm the operation if IMMO ON sequence is found

4. The tool will create:
   - `[original_name]_IMMO_OFF.bin` - Patched firmware file
   - `[original_name]_IMMO_OFF.log` - Operation log

### Example

```
========================================
     EDC15P+ IMMO OFF TOOL (Terminal)
========================================

BIN files found:

1) ecu_original.bin

Select BIN file number:
> 1

[✓] IMMO ON sequence found (1 occurrence(s))
    Position: 0x1A2B4

Do you want to change to IMMO OFF? (y/n): y

[✓] IMMO OFF applied successfully!
[✓] Output file: ecu_original_IMMO_OFF.bin
```

## ⚠️ CRITICAL WARNING - CHECKSUM CORRECTION

**🔴 EXTREMELY IMPORTANT: After using this tool, you MUST correct the checksum in the output file before flashing it to the ECU!**

The patched file will have an invalid checksum that needs to be recalculated. Flashing a file with an incorrect checksum can:
- Prevent the ECU from starting
- Cause ECU malfunction
- Potentially damage the ECU

**Always use appropriate checksum correction tools (such as ECM Titanium, WinOLS, or specific checksum calculators) before writing the modified file to the ECU.**

## Output Files

- **`[name]_IMMO_OFF.bin`**: Patched firmware file (requires checksum correction)
- **`[name]_IMMO_OFF.log`**: Detailed operation log including:
  - Execution timestamp
  - File names and sizes
  - Sequence positions found
  - Operations performed

## Compatibility

This tool is specifically designed for:
- **ECU Type**: EDC15P+ (Bosch)


## Disclaimer

**FOR EDUCATIONAL AND RESEARCH PURPOSES ONLY**

This software is provided "as is", without warranty of any kind, express or implied, including but not limited to the warranties of merchantability, fitness for a particular purpose and noninfringement.

- This tool is intended for educational purposes, vehicle research, and legitimate tuning activities only
- Modifying ECU firmware may void your vehicle warranty
- Incorrect modifications can damage your ECU or vehicle
- The authors are not responsible for any damage, loss, or legal consequences resulting from the use of this software
- Users are solely responsible for ensuring their use complies with local laws and regulations
- Always backup your original ECU firmware before making any modifications
- Professional ECU tuning and checksum correction is strongly recommended

**By using this tool, you acknowledge that you understand the risks and accept full responsibility for any consequences.**

## Legal Notice

- This tool is for use on vehicles you own or have explicit permission to modify
- Some jurisdictions have laws regarding vehicle emissions and ECU modifications
- Users must comply with all applicable local, state, and federal laws
- The authors do not condone illegal activities or emissions tampering

## Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For issues, questions, or suggestions:
- Open an issue on GitHub
- Check existing issues before creating new ones
- Provide detailed information about your ECU and the problem encountered

## Changelog

### Version 1.0.0
- Initial release
- Basic IMMO ON/OFF detection and patching
- Log file generation
- Interactive terminal interface

---

**Remember: Always verify the checksum before flashing! Never flash unchecked firmware to your ECU!**
