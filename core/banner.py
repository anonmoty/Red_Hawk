import os
import sys
import time
import shutil
import random
import subprocess
from datetime import datetime
from core.colors import Colors as C

# ============ HACKER VOICE ENGINE ============
def speak(text: str):
    """Word-by-word hacker print + background espeak voice"""
    print(f"{C.RED}{C.BOLD}[MAXOD CORE]{C.RESET} ", end="", flush=True)
    for word in text.split():
        print(f"{C.GREEN}{word}{C.RESET} ", end="", flush=True)
        time.sleep(0.10)
    print()
    exe = shutil.which("espeak")
    if exe:
        subprocess.run(
            [exe, "-a", "300", text],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            check=False
        )

# ============ HEAVY HACKER BOOT SEQUENCE ============
def hacker_boot():
    """Cyberpunk memory dump, progress bar & module injection effect"""
    print(f"{C.GREEN}{C.DIM}[KERNEL] Bypassing standard terminal restrictions...{C.RESET}")
    time.sleep(0.12)
    
    # Memory allocation hex dump
    mem_blocks = [
        ("0x7ffe53a100", "SYSCALL_HOOK", "READ_WRITE_EXEC"),
        ("0x8f3c110b40", "NET_RAW_SOCK", "PROMISCUOUS_MODE"),
        ("0x004aef91c8", "SSL_TLS_ENGN", "CIPHER_AES256_GCM"),
        ("0x12c984f0e2", "OSINT_SPIDER", "MULTI_THREAD_SYNC"),
    ]
    for addr, mod, flag in mem_blocks:
        print(f"  {C.GREEN}[MEM]{C.RESET} {addr} :: {C.CYAN}{mod:<13}{C.RESET} -> {C.DIM}{flag}{C.RESET}")
        time.sleep(0.04)

    print(f"\n{C.GREEN}╔══════════════════════════════════════════════════════════════╗{C.RESET}")
    print(f"{C.GREEN}║  [BOOT] RED HAWK OSINT FRAMEWORK // TERMINAL LOADER v3.0     ║{C.RESET}")
    print(f"{C.GREEN}╚══════════════════════════════════════════════════════════════╝{C.RESET}\n")

    modules = [
        ("core.colors",   "ANSI Palette Matrix"),
        ("raw.sockets",   "Async Packet Injector"),
        ("tls.Wrapper",   "Zero-Trust SSL Layer"),
        ("osint.crawler", "Deep Web Recon Spider"),
        ("report.engine", "Auto-Loot JSON Compiler"),
    ]

    for mod, desc in modules:
        print(f"  {C.GREEN}[+]{C.RESET} Mounting {mod:<15} {C.GREEN}[████████████]{C.RESET} 100% | {C.WHITE}{desc}{C.RESET}")
        time.sleep(0.07)

    print(f"\n{C.GREEN}  █████████████████████ ACCESS GRANTED : ROOT █████████████████████{C.RESET}\n")
    time.sleep(0.3)

# ============ 5 HACKER BANNERS (LARGE & SHARP) ============
BANNERS = [
    # Banner 1: Classic 3D Block
    f"""
{C.RED}{C.BOLD}
  ██████╗ ███████╗██████╗     ██╗  ██╗ █████╗ ██╗    ██╗██╗  ██╗
  ██╔══██╗██╔════╝██╔══██╗    ██║  ██║██╔══██╗██║    ██║██║ ██╔╝
  ██████╔╝█████╗  ██║  ██║    ███████║███████║██║ █╗ ██║█████╔╝ 
  ██╔══██╗██╔══╝  ██║  ██║    ██╔══██║██╔══██║██║███╗██║██╔═██╗ 
  ██║  ██║███████╗██████╔╝    ██║  ██║██║  ██║╚███╔███╔╝██║  ██╗
  ╚═╝  ╚═╝╚══════╝╚═════╝     ╚═╝  ╚═╝╚═╝  ╚═╝ ╚══╝╚══╝ ╚═╝  ╚═╝
             -= [ C Y B E R   R E C O N   S U I T E ] =-{C.RESET}""",

    # Banner 2: Double-Deck Slant Font
    f"""
{C.RED}{C.BOLD}
     ______          __   __  __               __  
    / ____/___  ____/ /  / / / /___ __      __/ /__
   / /_  / __ \\/ __  /  / /_/ / __ `/ | /| / / //_/
  / __/ / /_/ / /_/ /  / __  / /_/ /| |/ |/ / ,<   
 /_/ ___\\____/\\__,_/  /_/ /_/\\__,_/ |__/|__/_/|_|  
    / __ \\/ ___/  _/ | / /_  __/                    
   / / / /\\__ \\/ //  |/ / / /                       
  / /_/ /___/ / // /|  / / /                        
  \\____//____/___/_/ |_/ /_/  v3.0 [ELITE]{C.RESET}""",

    # Banner 3: Glitch Underground Block
    f"""
{C.RED}{C.BOLD}
 ▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄
 █░▄▄▀█░▄▄█░▄▄▀███░██░█░▄▄▀█░██░█░█▀▄███░▄▄▀█░▄▄█▄░▄█░▀██░
 █░▀▀▄█░▄▄█░██░███░▄▄░█░▀▀░█░█░░█░▄▀████░██░█▄▄▀██░██░█░█░
 █░██░█▄▄▄█▄▄▄████░██░█░██░█▄▀▄▀█░██▄███▄▄▄▄█▄▄▄█▀░▀█░██▄░
 ▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀{C.RESET}""",

    # Banner 4 (NEW - LARGE): Stacked Mega 3D + Cyber Hawk Crest
    f"""
{C.RED}{C.BOLD}
              .__.      .==========.      .__.
              (\\./)     | RED HAWK |     (\\./)
             .-`'-.     '=========='     .-`'-.
     ╔════════════════════════════════════════════════╗
     ║  ██████╗ ███████╗██████╗     ██╗   ██╗██████╗  ║
     ║  ██╔══██╗██╔════╝██╔══██╗    ██║   ██║╚════██╗ ║
     ║  ██████╔╝█████╗  ██║  ██║    ██║   ██║ █████╔╝ ║
     ║  ██╔══██╗██╔══╝  ██║  ██║    ╚██╗ ██╔╝ ╚═══██╗ ║
     ║  ██║  ██║███████╗██████╔╝     ╚████╔╝ ██████╔╝ ║
     ║  ╚═╝  ╚═╝╚══════╝╚═════╝       ╚═══╝  ╚═════╝  ║
     ║  ██╗  ██╗ █████╗ ██╗    ██╗██╗  ██╗   [OSINT]  ║
     ║  ██║  ██║██╔══██╗██║    ██║██║ ██╔╝   [RECON]  ║
     ║  ███████║███████║██║ █╗ ██║█████╔╝    [AUDIT]  ║
     ║  ██╔══██║██╔══██║██║███╗██║██╔═██╗    [PROXY]  ║
     ║  ██║  ██║██║  ██║╚███╔███╔╝██║  ██╗   [SHELL]  ║
     ║  ╚═╝  ╚═╝╚═╝  ╚═╝ ╚══╝╚══╝ ╚═╝  ╚═╝   [v3.0 ]  ║
     ╚════════════════════════════════════════════════╝{C.RESET}""",

    # Banner 5 (NEW - LARGE): Razor Sharp Gothic / Darknet Terminal
    f"""
{C.RED}{C.BOLD}
   ▄████████    ▄████████ ████████▄          ▄█    █▄       ▄████████  ▄█     █▄   ▄█   ▄█▄
  ███    ███   ███    ███ ███   ▀███        ███    ███     ███    ███ ███     ███ ███ ▄███▀
  ███    ███   ███    █▀  ███    ███        ███    ███     ███    ███ ███     ███ ███▐██▀  
 ▄███▄▄▄▄██▀  ▄███▄▄▄     ███    ███       ▄███▄▄▄▄███▄▄   ███    ███ ███     ███ ▄█████▀   
▀▀███▀▀▀▀▀   ▀▀███▀▀▀     ███    ███      ▀▀███▀▀▀▀███▀  ▀███████████ ███     ███ ▀▀█████▄  
▀███████████   ███    █▄  ███    ███        ███    ███     ███    ███ ███     ███   ███▐██▄ 
  ███    ███   ███    ███ ███   ▄███        ███    ███     ███    ███ ███ ▄█▄ ███   ███ ▀███▄
  ███    ███   ██████████ ████████▀         ███    █▀      ███    █▀   ▀███▀███▀    ███   ▀█▀
  ███    █▀      :: [ DARKNET RECONNAISSANCE & OSINT ENGINE ] ::                    ▀       {C.RESET}"""
]

# ============ MAIN SHOW BANNER FUNCTION ============
def show_banner():
    # 1. Hacker Voice Initialization
    speak("initializing red hawk osint framework. welcome  our platform.")
    speak("initializing red hawk osint framework. Maxod is owner this tool.")
    
    # 2. Clear Terminal
    os.system('cls' if os.name == 'nt' else 'clear')
    
    # 3. Heavy Hacker Boot Loader
    hacker_boot()
    
    # 4. Random Banner Print
    banner = random.choice(BANNERS)
    print(banner)

    # 5. Cyber HUD Info Panel
    border = "═" * 60
    print(f"  {C.CYAN}╔{border}╗{C.RESET}")
    print(f"  {C.CYAN}║{C.RESET} {C.BOLD}{C.WHITE} ⚡ OSINT RECONNAISSANCE FRAMEWORK v3.0 [BLACK-OPS EDITION]{C.RESET}  {C.CYAN}║{C.RESET}")
    print(f"  {C.CYAN}╠{border}╣{C.RESET}")
    print(f"  {C.CYAN}║{C.RESET}  {C.GREEN}▸ Engine     :{C.RESET} {C.WHITE}20+ Modules | Multi-Threaded | Auto-Report{C.RESET} {C.CYAN}║{C.RESET}")
    print(f"  {C.CYAN}║{C.RESET}  {C.MAGENTA}▸ Developer  :{C.RESET} {C.BOLD}Maxod Anonmoty 🔰 [UID: 0 // ROOT]{C.RESET}         {C.CYAN}║{C.RESET}")
    print(f"  {C.CYAN}║{C.RESET}  {C.YELLOW}▸ Disclaimer :{C.RESET} {C.YELLOW}Authorized & Educational Audits Only{C.RESET}       {C.CYAN}║{C.RESET}")
    print(f"  {C.CYAN}║{C.RESET}  {C.DIM}▸ Session    : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} | Encryption: TLSv1.3{C.RESET}   {C.CYAN}║{C.RESET}")
    print(f"  {C.CYAN}╚{border}╝{C.RESET}\n")
