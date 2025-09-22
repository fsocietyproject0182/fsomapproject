#!/usr/bin/env python3
import sys
import socket
import ssl
import time
import json
import re
import os
import ipaddress
import argparse
import concurrent.futures
import select
import random
import hashlib
import struct
from datetime import datetime
from colorama import Fore, Back, Style, init

banner = """
⣿⠛⠛⠛⠛⠛⠛⠛⠛⠛⠛⣛⣛⣛⣛⣛⣛⣛⣛⡛⠛⠛⠛⠛⠛⠛⠛⠛⠛⣿
⣿⠀⠀⠀⠀⢀⣠⣤⣶⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣶⣦⣤⣀⠀⠀⠀⠀⣿
⣿⠀⠀⣠⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⣤⡀⠀⣿
⣿⣠⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣤⣿
⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
⣿⠀⠈⢻⣿⠿⠛⠛⠛⠛⠛⢿⣿⣿⣿⣿⣿⣿⡿⠟⠛⠛⠛⠛⠻⣿⣿⠋⠀⣿
⣿⠛⠁⢸⣥⣴⣾⣿⣷⣦⡀⠀⠈⠛⣿⣿⠛⠋⠀⢀⣠⣾⣿⣷⣦⣤⡿⠈⢉⣿
⣿⢋⣩⣼⡿⣿⣿⣿⡿⠿⢿⣷⣤⣤⣿⣿⣦⣤⣴⣿⠿⠿⣿⣿⣿⢿⣷⣬⣉⣿
⣿⣿⣿⣿⣷⣿⡟⠁⠀⠀⠀⠈⢿⣿⣿⣿⢿⣿⠋⠀⠀⠀⠈⢻⣿⣧⣿⣿⣿⣿
⣿⣿⣿⣿⣿⣿⣥⣶⣶⣶⣤⣴⣿⡿⣼⣿⡿⣿⣇⣤⣴⣶⣶⣾⣿⣿⣿⣿⣿⣿
⣿⣿⣿⡿⢛⣿⣿⣿⣿⣿⣿⡿⣯⣾⣿⣿⣿⣮⣿⣿⣿⣿⣿⣿⣿⡟⠿⣿⣿⣿
⣿⣿⡏⠀⠸⣿⣿⣿⣿⣿⠿⠓⠛⢿⣿⣿⡿⠛⠛⠻⢿⣿⣿⣿⣿⡇⠀⠹⣿⣿
⣿⣿⡁⠀⠀⠈⠙⠛⠉⠀⠀⠀⠀⠀⠉⠉⠀⠀⠀⠀⠀⠈⠙⠛⠉⠀⠀⠀⣿⣿
⣿⠛⢇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡸⠛⣿
⣿⠀⠈⢳⣶⣤⣤⣤⣤⡄⠀⠀⠠⠤⠤⠤⠤⠤⠀⠀⢀⣤⣤⣤⣤⣴⣾⠃⠀⣿
⣿⠀⠀⠈⣿⣿⣿⣿⣿⣿⣦⣀⡀⠀⠀⠀⠀⠀⣀⣤⣾⣿⣿⣿⣿⣿⠇⠀⠀⣿
⣿⠀⠀⠀⢹⣿⣿⣿⣿⣿⣿⣿⣿⣷⣶⣶⣶⣿⣿⣿⣿⣿⣿⣿⣿⣿⠀⠀⠀⣿
⣿⠀⠀⠀⠈⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠃⠀⠀⠀⣿
⣿⠀⠀⠀⠀⠀⠻⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠿⠁⠀⠀⠀⠀⣿
⣿⠀⠀⠀⠀⠀⠀⠈⠙⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠟⠁⠀⠀⠀⠀⠀⠀⣿
⠛⠀⠀⠀⠀⠀⠀⠀⠀⠈⠛⠛⠛⠛⠉⠉⠛⠛⠛⠛⠁⠀⠀⠀⠀⠀⠀⠀⠀⠛
⠀⠀⠀⣶⡶⠆⣴⡿⡖⣠⣾⣷⣆⢠⣶⣿⣆⣶⢲⣶⠶⢰⣶⣿⢻⣷⣴⡖⠀⠀
⠀⠀⢠⣿⣷⠂⠻⣷⡄⣿⠁⢸⣿⣿⡏⠀⢹⣿⢸⣿⡆⠀⣿⠇⠀⣿⡟⠀⠀⠀
⠀⠀⢸⣿⠀⠰⣷⡿⠃⠻⣿⡿⠃⠹⣿⡿⣸⡏⣾⣷⡆⢠⣿⠀⠀⣿⠃⠀⠀⠀
"""

print(banner)

init(autoreset=True)

USER_AGENT = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
DEFAULT_TIMEOUT = 1.2
MAX_THREADS = 300
CONNECT_RETRIES = 3
SCAN_DELAY = 0.03

SERVICE_DB = {
    21: ('ftp', 'FTP Server'), 22: ('ssh', 'Secure Shell'), 23: ('telnet', 'Telnet'),
    25: ('smtp', 'Simple Mail Transfer'), 53: ('dns', 'Domain Name Service'), 
    80: ('http', 'Web Server'), 110: ('pop3', 'Post Office Protocol v3'),
    135: ('msrpc', 'Microsoft RPC'), 139: ('netbios', 'NetBIOS Session Service'),
    143: ('imap', 'Internet Message Access'), 443: ('https', 'Secure HTTP'),
    445: ('smb', 'SMB/CIFS'), 993: ('imaps', 'Secure IMAP'), 995: ('pop3s', 'Secure POP3'),
    1433: ('mssql', 'Microsoft SQL Server'), 1521: ('oracle', 'Oracle Database'),
    1723: ('pptp', 'Point-to-Point Tunneling'), 3306: ('mysql', 'MySQL Database'),
    3389: ('rdp', 'Remote Desktop'), 5432: ('postgres', 'PostgreSQL'),
    5900: ('vnc', 'Virtual Network Computing'), 6379: ('redis', 'Redis Database'),
    8080: ('http-proxy', 'HTTP Proxy'), 8443: ('https-alt', 'Alternative HTTPS'),
    27017: ('mongodb', 'MongoDB'), 9200: ('elastic', 'Elasticsearch'),
    11211: ('memcache', 'Memcached'), 1080: ('socks', 'SOCKS Proxy'),
    5060: ('sip', 'Session Initiation Protocol'), 161: ('snmp', 'SNMP'),
    636: ('ldaps', 'Secure LDAP'), 389: ('ldap', 'LDAP'), 2049: ('nfs', 'Network File System'),
    111: ('rpcbind', 'RPC Bind'), 2121: ('ftp-proxy', 'FTP Proxy'),
    5984: ('couchdb', 'CouchDB'), 6667: ('irc', 'Internet Relay Chat'),
    9092: ('kafka', 'Apache Kafka'), 27018: ('mongodb-shard', 'MongoDB Shard'),
    50000: ('db2', 'IBM DB2'), 1521: ('oracle', 'Oracle TNS'),
    7001: ('cassandra', 'Cassandra'), 9042: ('cassandra-cql', 'Cassandra CQL'),
    5672: ('rabbitmq', 'RabbitMQ'), 15672: ('rabbitmq-mgmt', 'RabbitMQ Management'),
    8086: ('influxdb', 'InfluxDB'), 9300: ('elastic-transport', 'Elasticsearch Transport')
}

TOP_PORTS = [21,22,23,25,53,80,110,135,139,143,443,445,993,995,1433,1521,1723,3306,3389,5432,5900,6379,8080,8443,27017,161,389,636,1080,2049,111,5060,9200,11211]

AGGRESSIVE_PORTS = [
    1, 3, 4, 6, 7, 9, 13, 17, 19, 20, 21, 22, 23, 24, 25, 26, 30, 32, 33, 37, 42, 43, 49, 53, 70, 79, 80, 81, 82, 83, 84, 85, 88, 89, 90, 99, 100,
    106, 109, 110, 111, 113, 119, 125, 135, 139, 143, 144, 146, 161, 163, 179, 199, 211, 212, 222, 254, 255, 256, 259, 264, 280, 301, 306, 311, 340, 366, 389, 406, 407, 416, 417, 425, 427, 443, 444, 445, 458, 464, 465, 481, 497, 500, 512, 513, 514, 515, 524, 541, 543, 544, 545, 548, 554, 555, 563, 587, 593, 616, 617, 625, 631, 636, 646, 648, 666, 667, 668, 683, 687, 691, 700, 705, 711, 714, 720, 722, 726, 749, 765, 777, 783, 787, 800, 801, 808, 843, 873, 880, 888, 898, 900, 901, 902, 903, 911, 912, 981, 987, 990, 992, 993, 995, 999, 1000, 1001, 1002, 1007, 1009, 1010, 1011, 1021, 1022, 1023, 1024, 1025, 1026, 1027, 1028, 1029, 1030, 1031, 1032, 1033, 1034, 1035, 1036, 1037, 1038, 1039, 1040, 1041, 1042, 1043, 1044, 1045, 1046, 1047, 1048, 1049, 1050, 1051, 1052, 1053, 1054, 1055, 1056, 1057, 1058, 1059, 1060, 1061, 1062, 1063, 1064, 1065, 1066, 1067, 1068, 1069, 1070, 1071, 1072, 1073, 1074, 1075, 1076, 1077, 1078, 1079, 1080, 1081, 1082, 1083, 1084, 1085, 1086, 1087, 1088, 1089, 1090, 1091, 1092, 1093, 1094, 1095, 1096, 1097, 1098, 1099, 1100, 1102, 1104, 1105, 1106, 1107, 1108, 1110, 1111, 1112, 1113, 1114, 1117, 1119, 1121, 1122, 1123, 1124, 1126, 1130, 1131, 1132, 1137, 1138, 1141, 1145, 1147, 1148, 1149, 1151, 1152, 1154, 1163, 1164, 1165, 1166, 1169, 1174, 1175, 1183, 1185, 1186, 1187, 1192, 1198, 1199, 1201, 1213, 1216, 1217, 1218, 1233, 1234, 1236, 1244, 1247, 1248, 1259, 1271, 1272, 1277, 1287, 1296, 1300, 1301, 1309, 1310, 1311, 1322, 1328, 1334, 1352, 1417, 1433, 1434, 1443, 1455, 1461, 1494, 1500, 1501, 1503, 1521, 1524, 1533, 1556, 1580, 1583, 1594, 1600, 1641, 1658, 1666, 1687, 1688, 1700, 1717, 1718, 1719, 1720, 1721, 1723, 1755, 1761, 1782, 1783, 1801, 1805, 1812, 1839, 1840, 1862, 1863, 1864, 1875, 1900, 1914, 1935, 1947, 1971, 1972, 1974, 1984, 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2013, 2020, 2021, 2022, 2030, 2033, 2034, 2035, 2038, 2040, 2041, 2042, 2043, 2045, 2046, 2047, 2048, 2049, 2065, 2068, 2099, 2100, 2103, 2105, 2106, 2107, 2111, 2119, 2121, 2126, 2135, 2144, 2160, 2161, 2170, 2179, 2190, 2191, 2196, 2200, 2222, 2251, 2260, 2288, 2301, 2323, 2366, 2381, 2382, 2383, 2393, 2394, 2399, 2401, 2492, 2500, 2522, 2525, 2557, 2601, 2602, 2604, 2605, 2607, 2608, 2638, 2701, 2702, 2710, 2717, 2718, 2725, 2800, 2809, 2811, 2869, 2875, 2909, 2910, 2920, 2967, 2968, 2998, 3000, 3001, 3003, 3005, 3006, 3007, 3011, 3013, 3017, 3030, 3031, 3052, 3071, 3077, 3128, 3168, 3211, 3221, 3260, 3261, 3268, 3269, 3283, 3300, 3301, 3306, 3322, 3323, 3324, 3325, 3333, 3351, 3367, 3369, 3370, 3371, 3372, 3389, 3390, 3404, 3476, 3493, 3517, 3527, 3546, 3551, 3580, 3659, 3689, 3690, 3703, 3737, 3766, 3784, 3800, 3801, 3809, 3814, 3826, 3827, 3828, 3851, 3869, 3871, 3878, 3880, 3889, 3905, 3914, 3918, 3920, 3945, 3971, 3986, 3995, 3998, 4000, 4001, 4002, 4003, 4004, 4005, 4006, 4045, 4111, 4125, 4126, 4129, 4224, 4242, 4279, 4321, 4343, 4443, 4444, 4445, 4446, 4449, 4550, 4567, 4662, 4848, 4899, 4900, 4998, 5000, 5001, 5002, 5003, 5004, 5009, 5030, 5033, 5050, 5051, 5054, 5060, 5061, 5080, 5087, 5100, 5101, 5102, 5120, 5190, 5200, 5214, 5221, 5222, 5225, 5226, 5269, 5280, 5298, 5357, 5405, 5414, 5431, 5432, 5440, 5500, 5510, 5544, 5550, 5555, 5560, 5566, 5631, 5633, 5666, 5672, 5678, 5679, 5718, 5730, 5800, 5801, 5802, 5810, 5811, 5815, 5822, 5825, 5850, 5859, 5862, 5877, 5900, 5901, 5902, 5903, 5904, 5906, 5907, 5910, 5911, 5915, 5922, 5925, 5950, 5952, 5959, 5960, 5961, 5962, 5963, 5987, 5988, 5989, 5998, 5999, 6000, 6001, 6002, 6003, 6004, 6005, 6006, 6007, 6009, 6025, 6059, 6100, 6101, 6106, 6112, 6123, 6129, 6156, 6346, 6389, 6502, 6510, 6543, 6547, 6565, 6566, 6567, 6580, 6646, 6666, 6667, 6668, 6669, 6689, 6692, 6699, 6779, 6788, 6789, 6792, 6839, 6881, 6901, 6969, 7000, 7001, 7002, 7004, 7007, 7019, 7025, 7070, 7100, 7103, 7106, 7200, 7201, 7402, 7435, 7443, 7496, 7512, 7625, 7627, 7676, 7741, 7777, 7778, 7800, 7911, 7920, 7921, 7937, 7938, 7999, 8000, 8001, 8002, 8007, 8008, 8009, 8010, 8011, 8021, 8022, 8031, 8042, 8045, 8080, 8081, 8082, 8083, 8084, 8085, 8086, 8087, 8088, 8089, 8090, 8093, 8099, 8100, 8180, 8181, 8192, 8193, 8194, 8200, 8222, 8254, 8290, 8291, 8292, 8300, 8333, 8383, 8400, 8402, 8443, 8500, 8600, 8649, 8651, 8652, 8654, 8701, 8800, 8873, 8888, 8899, 8994, 9000, 9001, 9002, 9003, 9009, 9010, 9011, 9040, 9050, 9071, 9080, 9081, 9090, 9091, 9099, 9100, 9101, 9102, 9103, 9110, 9111, 9200, 9207, 9220, 9290, 9415, 9418, 9485, 9500, 9502, 9503, 9535, 9575, 9593, 9594, 9595, 9618, 9666, 9876, 9877, 9878, 9898, 9900, 9917, 9929, 9943, 9944, 9968, 9998, 9999, 10000, 10001, 10002, 10003, 10004, 10009, 10010, 10012, 10024, 10025, 10082, 10180, 10215, 10243, 10566, 10616, 10617, 10621, 10626, 10628, 10629, 10778, 11110, 11111, 11967, 12000, 12174, 12265, 12345, 13456, 13722, 13782, 13783, 14000, 14238, 14441, 14442, 15000, 15002, 15003, 15004, 15660, 15742, 16000, 16001, 16012, 16016, 16018, 16080, 16113, 16992, 16993, 17877, 17988, 18040, 18101, 18988, 19101, 19283, 19315, 19350, 19780, 19801, 19842, 20000, 20005, 20031, 20221, 20222, 20828, 21571, 22939, 23502, 24444, 24800, 25734, 25735, 26214, 27000, 27352, 27353, 27355, 27356, 27715, 28201, 30000, 30718, 30951, 31038, 31337, 32768, 32769, 32770, 32771, 32772, 32773, 32774, 32775, 32776, 32777, 32778, 32779, 32780, 32781, 32782, 32783, 32784, 32785, 33354, 33899, 34571, 34572, 34573, 35500, 38292, 40193, 40911, 41511, 42510, 44176, 44442, 44443, 44501, 45100, 48080, 49152, 49153, 49154, 49155, 49156, 49157, 49158, 49159, 49160, 49161, 49163, 49165, 49167, 49175, 49176, 49400, 49999, 50000, 50001, 50002, 50003, 50006, 50300, 50389, 50500, 50636, 50800, 51103, 51493, 52673, 52822, 52848, 52869, 54045, 54328, 55055, 55056, 55555, 55600, 56737, 56738, 57294, 57797, 58080, 60020, 60443, 61532, 61900, 62078, 63331, 64623, 64680, 65000, 65129, 65389
]

SERVICE_SIGNATURES = {
    'ftp': [b'220', b'FTP', b'vsFTPd', b'ProFTPD'],
    'ssh': [b'SSH-', b'OpenSSH', b'libssh'],
    'telnet': [b'\xff\xfb', b'\xff\xfd', b'login:', b'Username:'],
    'smtp': [b'220', b'SMTP', b'ESMTP', b'Postfix', b'Sendmail'],
    'http': [b'HTTP/', b'<html>', b'<!DOCTYPE', b'Server:', b'nginx', b'Apache'],
    'https': [b'HTTP/', b'<html>', b'<!DOCTYPE', b'Server:'],
    'rdp': [b'\x03\x00\x00', b'CredSSP', b'NTLM'],
    'mysql': [b'\x0a', b'mysql', b'MariaDB', b'\x00\x00\x00\x0a'],
    'mssql': [b'\x04\x01\x00', b'Microsoft SQL Server'],
    'oracle': [b'\x00\xd6\x00\x00', b'TNS', b'Oracle'],
    'vnc': [b'RFB ', b'ProtocolVersion'],
    'redis': [b'-ERR', b'+PONG', b'Redis'],
    'mongodb': [b'ismaster', b'MongoDB'],
    'elastic': [b'\"cluster_name\"', b'elasticsearch'],
    'memcache': [b'ERROR', b'STORED', b'VERSION'],
    'postgres': [b'PostgreSQL', b'database system'],
    'smb': [b'SMB', b'\xffSMB', b'NetBIOS'],
    'ldap': [b'LDAP', b'objectClass'],
    'snmp': [b'\x30\x82', b'public', b'private']
}

def print_banner():
    banner = f"""
{Fore.CYAN}╔═══════════════════════════════════════════════════════════════╗
║                          {Fore.RED}FsoMap v2.1{Fore.CYAN}                           ║
║                   {Fore.YELLOW}Advanced Port Scanner Pro{Fore.CYAN}                   ║
║                                                               ║
║ {Fore.GREEN}[+]{Fore.CYAN} Advanced Banner Grabbing  {Fore.GREEN}[+]{Fore.CYAN} SSL/TLS Detection     ║
║ {Fore.GREEN}[+]{Fore.CYAN} Service Fingerprinting     {Fore.GREEN}[+]{Fore.CYAN} Multi-threading       ║
║ {Fore.GREEN}[+]{Fore.CYAN} Network Range Support      {Fore.GREEN}[+]{Fore.CYAN} Port Knocking         ║
║ {Fore.GREEN}[+]{Fore.CYAN} Aggressive Port Scanning   {Fore.GREEN}[+]{Fore.CYAN} Fast/Stealth Modes    ║
╚═══════════════════════════════════════════════════════════════╝{Style.RESET_ALL}
"""
    print(banner)

def get_banner_hash(banner):
    clean_banner = re.sub(r'\s+', ' ', banner.strip())
    return hashlib.md5(clean_banner.encode()).hexdigest()[:8]

def get_service_info(port):
    return SERVICE_DB.get(port, (f'unknown-{port}', 'Unknown Service'))

def resolve_target(target):
    try:
        target = target.strip()
        
        if target.startswith(('http://', 'https://', 'ftp://', 'ftps://')):
            target = re.sub(r'^[a-z]+://', '', target)
        
        if '/' in target:
            target = target.split('/')[0]
        
        if ':' in target and not target.count(':') > 1:
            parts = target.split(':')
            if len(parts) == 2 and parts[1].isdigit():
                target = parts[0]
        
        target = target.lower().strip()
        
        try:
            ipaddress.ip_address(target)
            return target
        except ValueError:
            pass
        
        if not target or '..' in target or target.startswith('.') or target.endswith('.'):
            return None
            
        ip = socket.gethostbyname(target)
        return ip
    except (socket.gaierror, socket.error):
        return None
    except Exception:
        return None

def parse_targets(target_spec):
    targets = set()
    
    if os.path.isfile(target_spec):
        try:
            with open(target_spec, 'r') as f:
                for line in f:
                    line = line.strip()
                    if line and not line.startswith('#'):
                        targets.update(parse_targets(line))
        except Exception:
            pass
        return list(targets)
    
    target_spec = target_spec.strip()
    
    if target_spec.startswith(('http://', 'https://', 'ftp://', 'ftps://')):
        target_spec = re.sub(r'^[a-z]+://', '', target_spec)
    
    if '/' in target_spec and not target_spec.count('/') > 0 or '?' in target_spec:
        target_spec = target_spec.split('/')[0].split('?')[0]
    
    if target_spec.count('/') == 1 and any(char.isdigit() for char in target_spec.split('/')[-1]):
        try:
            network = ipaddress.ip_network(target_spec, strict=False)
            hosts = list(network.hosts())
            return [str(ip) for ip in hosts[:1000]]
        except ValueError:
            pass
    
    if '-' in target_spec and any(char.isdigit() for char in target_spec):
        parts = target_spec.split('-')
        if len(parts) == 2:
            try:
                start_ip, end_ip = parts[0].strip(), parts[1].strip()
                
                if '.' not in end_ip and '.' in start_ip:
                    base_ip = '.'.join(start_ip.split('.')[:-1])
                    end_ip = f"{base_ip}.{end_ip}"
                
                start = ipaddress.ip_address(start_ip)
                end = ipaddress.ip_address(end_ip)
                result = []
                current = int(start)
                while current <= int(end) and len(result) < 1000:
                    result.append(str(ipaddress.ip_address(current)))
                    current += 1
                return result
            except ValueError:
                pass
    
    ip = resolve_target(target_spec)
    if ip:
        return [ip]
    return []

def port_knocking(target, ports, delay=0.1):
    print(f"{Fore.YELLOW}[*]{Style.RESET_ALL} Performing port knocking on {target}...")
    for i, port in enumerate(ports):
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.settimeout(DEFAULT_TIMEOUT/3)
                s.connect((target, port))
                print(f"    {Fore.GREEN}Knock {i+1}/{len(ports)} -> {port}{Style.RESET_ALL}")
                time.sleep(delay)
        except:
            print(f"    {Fore.RED}Knock {i+1}/{len(ports)} -> {port} (no response){Style.RESET_ALL}")

def advanced_banner_grab(sock, port, host):
    banner = ""
    try:
        sock.settimeout(DEFAULT_TIMEOUT)
        
        if port in [80, 443, 8080, 8443]:
            request = f"GET / HTTP/1.1\r\nHost: {host}\r\nUser-Agent: {USER_AGENT}\r\nAccept: */*\r\nConnection: close\r\n\r\n"
            sock.sendall(request.encode())
            response = b""
            while len(response) < 4096:
                try:
                    chunk = sock.recv(1024)
                    if not chunk:
                        break
                    response += chunk
                except socket.timeout:
                    break
            banner = response.decode(errors='ignore')
        
        elif port == 21:
            banner = sock.recv(1024).decode(errors='ignore')
            try:
                sock.sendall(b"USER anonymous\r\n")
                banner += sock.recv(512).decode(errors='ignore')
            except:
                pass
        
        elif port == 22:
            try:
                sock.sendall(b"SSH-2.0-FsoMap_Scanner\r\n")
                banner = sock.recv(1024).decode(errors='ignore')
            except:
                banner = sock.recv(1024).decode(errors='ignore')
        
        elif port == 25:
            banner = sock.recv(1024).decode(errors='ignore')
            try:
                sock.sendall(b"EHLO scanner.local\r\n")
                banner += sock.recv(1024).decode(errors='ignore')
            except:
                pass
        
        elif port in [3306, 1433, 5432]:
            try:
                banner = sock.recv(512).decode(errors='ignore')
            except:
                pass
        
        elif port == 6379:
            try:
                sock.sendall(b"PING\r\n")
                banner = sock.recv(256).decode(errors='ignore')
            except:
                pass
        
        else:
            try:
                ready = select.select([sock], [], [], DEFAULT_TIMEOUT/2)
                if ready[0]:
                    banner = sock.recv(512).decode(errors='ignore')
                if not banner.strip():
                    sock.sendall(b"\r\n")
                    time.sleep(0.1)
                    ready = select.select([sock], [], [], DEFAULT_TIMEOUT/2)
                    if ready[0]:
                        banner += sock.recv(512).decode(errors='ignore')
            except:
                pass
                
    except Exception:
        pass
    
    return banner.strip() if banner.strip() else "No banner"

def ssl_tunnel(sock, host, port):
    try:
        context = ssl.create_default_context()
        context.check_hostname = False
        context.verify_mode = ssl.CERT_NONE
        context.set_ciphers('ALL:@SECLEVEL=0')
        ssl_sock = context.wrap_socket(sock, server_hostname=host)
        ssl_sock.settimeout(DEFAULT_TIMEOUT)
        return ssl_sock
    except Exception:
        return None

def scan_port(target, port, scan_type='tcp'):
    result = {
        'port': port,
        'protocol': scan_type,
        'status': 'closed',
        'service': '',
        'banner': '',
        'banner_hash': '',
        'ssl': False,
        'response_time': 0
    }
    
    service, description = get_service_info(port)
    result['service'] = service
    result['description'] = description

    start_time = time.time()
    
    for attempt in range(CONNECT_RETRIES):
        try:
            if scan_type == 'tcp':
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                sock.settimeout(DEFAULT_TIMEOUT)
                sock.setsockopt(socket.SOL_SOCKET, socket.SO_LINGER, struct.pack('ii', 1, 0))
                
                connect_result = sock.connect_ex((target, port))
                if connect_result == 0:
                    result['status'] = 'open'
                    result['response_time'] = round((time.time() - start_time) * 1000, 2)
                    
                    if port in [443, 993, 995, 8443, 636, 5986]:
                        ssl_sock = ssl_tunnel(sock, target, port)
                        if ssl_sock:
                            result['ssl'] = True
                            result['banner'] = advanced_banner_grab(ssl_sock, port, target)
                            try:
                                cert = ssl_sock.getpeercert()
                                if cert:
                                    result['ssl_info'] = cert.get('subject', [])
                            except:
                                pass
                            ssl_sock.close()
                        else:
                            result['banner'] = advanced_banner_grab(sock, port, target)
                    else:
                        result['banner'] = advanced_banner_grab(sock, port, target)
                    
                    sock.close()
                    break
                sock.close()
            
            elif scan_type == 'udp':
                sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
                sock.settimeout(DEFAULT_TIMEOUT)
                
                payloads = [b"\x00" * 32, b"test", b"\x01\x00\x00\x01\x00\x00\x00\x00\x00\x00"]
                for payload in payloads:
                    try:
                        sock.sendto(payload, (target, port))
                        data, _ = sock.recvfrom(1024)
                        result['status'] = 'open'
                        result['banner'] = data.decode(errors='ignore')
                        result['response_time'] = round((time.time() - start_time) * 1000, 2)
                        break
                    except socket.timeout:
                        continue
                    except Exception:
                        break
                sock.close()
            
        except Exception:
            pass
        
        if attempt < CONNECT_RETRIES - 1:
            time.sleep(SCAN_DELAY * (attempt + 1))
    
    if result['banner']:
        result['banner_hash'] = get_banner_hash(result['banner'])
    
    return result

def service_fingerprint(banner, port):
    if not banner or "error" in banner.lower() or banner == "No banner":
        service, _ = get_service_info(port)
        return service
    
    banner_bytes = banner.encode('latin-1', errors='ignore')
    banner_lower = banner.lower()
    
    confidence_scores = {}
    
    for service, signatures in SERVICE_SIGNATURES.items():
        score = 0
        for sig in signatures:
            if isinstance(sig, bytes):
                if sig.lower() in banner_bytes.lower():
                    score += len(sig)
            elif isinstance(sig, str) and sig.lower() in banner_lower:
                score += len(sig)
        
        if score > 0:
            confidence_scores[service] = score
    
    if confidence_scores:
        best_match = max(confidence_scores.items(), key=lambda x: x[1])
        return best_match[0]
    
    service, _ = get_service_info(port)
    return service

def format_banner(banner, max_length=80):
    if not banner or banner == "No banner":
        return f"{Fore.LIGHTBLACK_EX}No banner{Style.RESET_ALL}"
    
    clean_banner = re.sub(r'[\r\n\t]+', ' ', banner).strip()
    if len(clean_banner) > max_length:
        clean_banner = clean_banner[:max_length] + "..."
    
    return f"{Fore.LIGHTCYAN_EX}{clean_banner}{Style.RESET_ALL}"

def scan_target(target, ports, scan_type='tcp'):
    results = []
    open_ports = []
    
    print(f"\n{Fore.CYAN}╔═══════════════════════════════════════════════════════════════╗")
    print(f"║  {Fore.YELLOW}Target: {target:<20} {Fore.CYAN}│ {Fore.YELLOW}Protocol: {scan_type.upper():<8} {Fore.CYAN}│ {Fore.YELLOW}Ports: {len(ports):<4} {Fore.CYAN}║")
    print(f"╚═══════════════════════════════════════════════════════════════╝{Style.RESET_ALL}")
    
    start_time = time.time()
    
    with concurrent.futures.ThreadPoolExecutor(max_workers=MAX_THREADS) as executor:
        future_to_port = {executor.submit(scan_port, target, port, scan_type): port for port in ports}
        
        completed = 0
        for future in concurrent.futures.as_completed(future_to_port):
            result = future.result()
            results.append(result)
            completed += 1
            
            if result['status'] == 'open':
                open_ports.append(result['port'])
                service = service_fingerprint(result['banner'], result['port'])
                ssl_indicator = f" {Fore.GREEN}[SSL]{Style.RESET_ALL}" if result.get('ssl') else ""
                response_time = f" {Fore.LIGHTBLACK_EX}({result['response_time']}ms){Style.RESET_ALL}"
                
                print(f"{Fore.GREEN}[+]{Style.RESET_ALL} {Fore.WHITE}{target}:{result['port']:<6}{Style.RESET_ALL} │ "
                      f"{Fore.LIGHTGREEN_EX}{service:<12}{Style.RESET_ALL} │ "
                      f"{Fore.LIGHTBLUE_EX}{result['description']:<20}{Style.RESET_ALL}"
                      f"{ssl_indicator}{response_time}")
                
                if result['banner'] and result['banner'] != "No banner":
                    print(f"    {Fore.LIGHTBLACK_EX}└──{Style.RESET_ALL} {format_banner(result['banner'])}")
            
            progress = (completed / len(ports)) * 100
            if completed % 20 == 0 or completed == len(ports):
                print(f"\r{Fore.YELLOW}[*]{Style.RESET_ALL} Progress: {progress:.1f}% ({completed}/{len(ports)})", end="")
    
    scan_time = time.time() - start_time
    
    print(f"\n\n{Fore.CYAN}╔═══════════════════════════════════════════════════════════════╗")
    print(f"║                        {Fore.YELLOW}SCAN SUMMARY{Fore.CYAN}                          ║")
    print(f"╠═══════════════════════════════════════════════════════════════╣")
    print(f"║ {Fore.GREEN}Open Ports:{Style.RESET_ALL} {len(open_ports):<8} {Fore.CYAN}│ {Fore.RED}Closed:{Style.RESET_ALL} {len(ports) - len(open_ports):<8} {Fore.CYAN}│ {Fore.YELLOW}Time:{Style.RESET_ALL} {scan_time:.2f}s {Fore.CYAN}║")
    print(f"╚═══════════════════════════════════════════════════════════════╝{Style.RESET_ALL}")
    
    if open_ports:
        print(f"\n{Fore.GREEN}Open Ports Summary:{Style.RESET_ALL} {', '.join(map(str, sorted(open_ports)))}")
    
    return {
        'target': target,
        'scan_type': scan_type,
        'open_ports': sorted(open_ports),
        'results': results,
        'scan_time': scan_time
    }

def main():
    print_banner()
    
    parser = argparse.ArgumentParser(description="FsoMap v2.0 - Enhanced Port Scanner", 
                                   formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('targets', nargs='+', help="Target hosts, networks, or files")
    parser.add_argument('-p', '--ports', default='top', 
                       help="Ports to scan: 'top', 'all', '1-1000', '80,443,22' (default: top)")
    parser.add_argument('-pa', '--port-aggressive', action='store_true',
                       help="Scan aggressive port list (1000+ most common ports)")
    parser.add_argument('-sT', '--tcp', action='store_true', default=True, help="TCP scan")
    parser.add_argument('-sU', '--udp', action='store_true', help="UDP scan")
    parser.add_argument('-T', '--timing', type=int, choices=range(6), default=3,
                       help="Timing template 0-5 (default: 3)")
    parser.add_argument('--delay', type=float, help="Custom delay between probes")
    parser.add_argument('--knock', nargs='*', type=int, 
                       help="Port knocking sequence (e.g., --knock 7000 8000 9000)")
    parser.add_argument('--threads', type=int, default=300, 
                       help="Number of threads (default: 300)")
    parser.add_argument('-o', '--output', help="Save results to JSON file")
    parser.add_argument('--fast', action='store_true',
                       help="Fast scan mode (T4 timing, top 100 ports only)")
    parser.add_argument('--stealth', action='store_true',
                       help="Stealth scan mode (T1 timing, reduced threads)")
    
    args = parser.parse_args()
    
    timing_configs = {
        0: (8.0, 1.0, 50),    # Paranoid
        1: (5.0, 0.5, 100),   # Sneaky  
        2: (3.0, 0.2, 150),   # Polite
        3: (1.2, 0.03, 300),  # Normal
        4: (0.8, 0.01, 500),  # Aggressive
        5: (0.3, 0.005, 1000) # Insane
    }
    
    global DEFAULT_TIMEOUT, SCAN_DELAY, MAX_THREADS
    DEFAULT_TIMEOUT, SCAN_DELAY, MAX_THREADS = timing_configs.get(args.timing, (1.2, 0.03, 300))
    
    if args.delay:
        SCAN_DELAY = args.delay
    if args.threads:
        MAX_THREADS = args.threads

    targets = []
    for target_spec in args.targets:
        new_targets = parse_targets(target_spec)
        if new_targets:
            targets.extend(new_targets)
        else:
            print(f"{Fore.RED}[!]{Style.RESET_ALL} Could not resolve target: {target_spec}")
    
    if not targets:
        print(f"{Fore.RED}[!] No valid targets found{Style.RESET_ALL}")
        sys.exit(1)

    if args.ports == 'top':
        ports = TOP_PORTS
    elif args.ports == 'all':
        ports = list(range(1, 65536))
    elif '-' in args.ports:
        try:
            start, end = map(int, args.ports.split('-'))
            ports = list(range(start, min(end + 1, 65536)))
        except ValueError:
            print(f"{Fore.RED}[!] Invalid port range: {args.ports}{Style.RESET_ALL}")
            sys.exit(1)
    else:
        try:
            ports = [int(p.strip()) for p in args.ports.split(',') if p.strip().isdigit()]
            ports = [p for p in ports if 1 <= p <= 65535]
        except ValueError:
            print(f"{Fore.RED}[!] Invalid port specification: {args.ports}{Style.RESET_ALL}")
            sys.exit(1)
    
    if not ports:
        print(f"{Fore.RED}[!] No valid ports specified{Style.RESET_ALL}")
        sys.exit(1)
    
    scan_type = 'udp' if args.udp else 'tcp'
    all_results = []
    
    scan_mode = "AGGRESSIVE" if args.port_aggressive else "FAST" if args.fast else "STEALTH" if args.stealth else "NORMAL"
    
    print(f"{Fore.YELLOW}[*]{Style.RESET_ALL} Starting {scan_mode} scan of {len(targets)} target(s) with {len(ports)} ports")
    print(f"{Fore.YELLOW}[*]{Style.RESET_ALL} Scan type: {scan_type.upper()} | Threads: {MAX_THREADS} | Timing: T{args.timing}")
    
    if args.port_aggressive:
        print(f"{Fore.CYAN}[*]{Style.RESET_ALL} Using aggressive port list - scanning {len(AGGRESSIVE_PORTS)} most common ports")
    elif len(ports) > 10000:
        est_time = (len(ports) * len(targets) * DEFAULT_TIMEOUT) / MAX_THREADS / 60
        print(f"{Fore.YELLOW}[*]{Style.RESET_ALL} Large port range detected - estimated time: {est_time:.1f} minutes")

    for i, target in enumerate(targets, 1):
        print(f"\n{Fore.MAGENTA}[{i}/{len(targets)}]{Style.RESET_ALL} Processing target: {target}")
        
        if args.knock:
            port_knocking(target, args.knock)
            time.sleep(0.5)
        
        scan_data = scan_target(target, ports, scan_type)
        all_results.append(scan_data)
        
        if i < len(targets):
            time.sleep(0.2)
    
    if args.output:
        try:
            output_data = {
                'scan_info': {
                    'timestamp': datetime.now().isoformat(),
                    'targets': len(targets),
                    'ports_scanned': len(ports),
                    'scan_type': scan_type,
                    'timing': args.timing
                },
                'results': all_results
            }
            with open(args.output, 'w') as f:
                json.dump(output_data, f, indent=2)
            print(f"\n{Fore.GREEN}[+]{Style.RESET_ALL} Results saved to {args.output}")
        except Exception as e:
            print(f"\n{Fore.RED}[!]{Style.RESET_ALL} Could not save results: {e}")

    total_open = sum(len(r['open_ports']) for r in all_results)
    total_time = sum(r['scan_time'] for r in all_results)
    
    print(f"\n{Fore.CYAN}╔═══════════════════════════════════════════════════════════════╗")
    print(f"║                    {Fore.YELLOW}FINAL SUMMARY{Fore.CYAN}                         ║")
    print(f"╠═══════════════════════════════════════════════════════════════╣")
    print(f"║ {Fore.WHITE}Targets Scanned:{Style.RESET_ALL} {len(targets):<4} {Fore.CYAN}│ {Fore.GREEN}Total Open Ports:{Style.RESET_ALL} {total_open:<4} {Fore.CYAN}║")
    print(f"║ {Fore.WHITE}Total Time:{Style.RESET_ALL} {total_time:.2f}s     {Fore.CYAN}│ {Fore.YELLOW}Avg per Target:{Style.RESET_ALL} {total_time/len(targets):.2f}s {Fore.CYAN}║")
    print(f"╚═══════════════════════════════════════════════════════════════╝{Style.RESET_ALL}")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n{Fore.YELLOW}[!]{Style.RESET_ALL} Scan interrupted by user")
        sys.exit(0)
    except Exception as e:
        print(f"\n{Fore.RED}[!]{Style.RESET_ALL} Unexpected error: {e}")
        sys.exit(1)
