# FsoMap v2.1 - Advanced Port Scanner Pro

High-performance network port scanner with advanced banner grabbing, SSL detection, and service fingerprinting capabilities.

## Features

- **Multi-target support** - Domains, IPs, URLs, CIDR ranges
- **Advanced port scanning** - TCP/UDP with aggressive mode
- **Service fingerprinting** - Automatic service detection
- **SSL/TLS detection** - Certificate information extraction
- **Banner grabbing** - Advanced protocol-specific banners
- **Multi-threading** - High-performance concurrent scanning
- **Port knocking** - Stealth scanning techniques
- **Multiple output formats** - Terminal and JSON export

## Installation

### Termux
```bash
pkg update && pkg upgrade
pkg install python git
pip install colorama
git clone https://github.com/fsocietyproject0182/fsomapproject
cd fsomap
chmod +x fsomap.py fsomap
```

### Linux/macOS
```bash
git clone https://github.com/fsocietyproject0182/fsomapproject
cd fsomapproject
pip3 install colorama
chmod +x fsomap.py fsomap
```

## Quick Start

```bash
# Basic scan
python3 fsomap.py google.com

# Aggressive scan (1000+ ports)
python3 fsomap.py -pa google.com

# Multiple targets
python3 fsomap.py google.com github.com 8.8.8.8

# Network range
python3 fsomap.py 192.168.1.0/24
```

## Usage

### Target Types
```bash
# Domains
python3 fsomap.py google.com
python3 fsomap.py www.example.com

# URLs
python3 fsomap.py https://www.google.com/
python3 fsomap.py http://example.com/path

# IP Addresses
python3 fsomap.py 8.8.8.8
python3 fsomap.py 192.168.1.1

# IP Ranges
python3 fsomap.py 192.168.1.1-254
python3 fsomap.py 10.0.0.1-10.0.0.50

# CIDR Networks
python3 fsomap.py 192.168.1.0/24
python3 fsomap.py 10.0.0.0/16

# Target file
python3 fsomap.py targets.txt
```

### Port Scanning Options
```bash
# Default (top 35 ports)
python3 fsomap.py target.com

# Aggressive (1000+ ports)
python3 fsomap.py -pa target.com

# All ports (1-65535)
python3 fsomap.py -p all target.com

# Custom range
python3 fsomap.py -p 1-1000 target.com

# Specific ports
python3 fsomap.py -p 80,443,22,21 target.com

# UDP scan
python3 fsomap.py -sU target.com
```

### Timing & Performance
```bash
# Timing templates (T0=slowest, T5=fastest)
python3 fsomap.py -T0 target.com  # Paranoid
python3 fsomap.py -T1 target.com  # Sneaky
python3 fsomap.py -T2 target.com  # Polite
python3 fsomap.py -T3 target.com  # Normal (default)
python3 fsomap.py -T4 target.com  # Aggressive
python3 fsomap.py -T5 target.com  # Insane

# Custom settings
python3 fsomap.py --threads 500 target.com
python3 fsomap.py --delay 0.1 target.com

# Preset modes
python3 fsomap.py --fast target.com     # Fast scan
python3 fsomap.py --stealth target.com  # Stealth mode
```

### Advanced Features
```bash
# Port knocking
python3 fsomap.py --knock 7000 8000 9000 target.com

# Save results
python3 fsomap.py -o results.json target.com

# Combined options
python3 fsomap.py -pa -T4 --threads 1000 -o scan.json target.com
```

## Examples

### Web Server Reconnaissance
```bash
python3 fsomap.py -p 80,443,8080,8443 example.com
```

### Database Server Scan
```bash
python3 fsomap.py -p 3306,5432,1433,27017 db.example.com
```

### Network Discovery
```bash
python3 fsomap.py -pa 192.168.1.0/24
```

### Comprehensive Scan
```bash
python3 fsomap.py -pa -T4 --threads 1000 target.com
```

### Stealth Scanning
```bash
python3 fsomap.py --stealth -p 1-1000 sensitive-target.com
```

## Output Example

```
╔═══════════════════════════════════════════════════════════════╗
║  Target: google.com          │ Protocol: TCP      │ Ports: 35   ║
╚═══════════════════════════════════════════════════════════════╝

[+] 142.250.191.14:80    │ http         │ Web Server              (12.5ms)
    └── HTTP/1.0 301 Moved Permanently Location: http://www.google.com/

[+] 142.250.191.14:443   │ https        │ Secure HTTP             [SSL] (15.2ms)
    └── HTTP/2 200 server: gws content-type: text/html; charset=ISO-8859-1

╔═══════════════════════════════════════════════════════════════╗
║                        SCAN SUMMARY                          ║
╠═══════════════════════════════════════════════════════════════╣
║ Open Ports: 2        │ Closed: 33     │ Time: 1.23s           ║
╚═══════════════════════════════════════════════════════════════╝
```

## Help Plugin

Use the included bash wrapper for built-in help:

```bash
./fsomap -help
```

## Command Line Options

| Option | Description |
|--------|-------------|
| `targets` | Target hosts, networks, or files |
| `-p, --ports` | Ports to scan (default: top) |
| `-pa, --port-aggressive` | Scan 1000+ most common ports |
| `-sT, --tcp` | TCP scan (default) |
| `-sU, --udp` | UDP scan |
| `-T, --timing` | Timing template (0-5) |
| `--delay` | Custom delay between probes |
| `--knock` | Port knocking sequence |
| `--threads` | Number of threads (default: 300) |
| `-o, --output` | Save results to JSON file |
| `--fast` | Fast scan mode |
| `--stealth` | Stealth scan mode |

## Performance Tips

### Local Networks
```bash
python3 fsomap.py -T5 --threads 1000 192.168.1.0/24
```

### Internet Targets
```bash
python3 fsomap.py -T3 --threads 300 target.com
```

### Stealth Scanning
```bash
python3 fsomap.py -T1 --threads 50 --delay 2.0 target.com
```

## Troubleshooting

### Permission Denied
```bash
chmod +x fsomap.py
```

### Module Not Found
```bash
pip install colorama
```

### DNS Resolution Failed
```bash
python3 fsomap.py 8.8.8.8
```

### Too Many Open Files
```bash
ulimit -n 4096
python3 fsomap.py --threads 200 target.com
```

## License

MIT License

## Contributing

1. Fork the repository
2. Create feature branch
3. Commit changes
4. Push to branch
5. Create Pull Request

## Disclaimer

This tool is for educational and authorized security testing purposes only. Users are responsible for complying with applicable laws and regulations.
