from bs4 import BeautifulSoup
import re
import requests
import time
import json
import sys
import os
from datetime import datetime
from typing import Optional, Dict, Any
from urllib.parse import quote
import threading
from enum import Enum
import shutil
# WhatsApp API configuration
WHATSAPP_API_URL = "https://api.scrapingant.com/v2/general?url={url}&x-api-key={api_key}&browser=false"

# ANSI Color Codes
class Colors:
    # Basic colors
    RED = '\033[91m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    MAGENTA = '\033[95m'
    CYAN = '\033[96m'
    WHITE = '\033[97m'
    
    # Bright colors
    BRIGHT_RED = '\033[1;91m'
    BRIGHT_GREEN = '\033[1;92m'
    BRIGHT_YELLOW = '\033[1;93m'
    BRIGHT_BLUE = '\033[1;94m'
    BRIGHT_MAGENTA = '\033[1;95m'
    BRIGHT_CYAN = '\033[1;96m'
    BRIGHT_WHITE = '\033[1;97m'
    
    # Backgrounds
    BG_RED = '\033[41m'
    BG_GREEN = '\033[42m'
    BG_YELLOW = '\033[43m'
    BG_BLUE = '\033[44m'
    BG_MAGENTA = '\033[45m'
    BG_CYAN = '\033[46m'
    
    # Styles
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    REVERSE = '\033[7m'
    RESET = '\033[0m'
    
    # Unicode symbols
    CHECK = '✅'
    CROSS = '❌'
    WARNING = '⚠️'
    INFO = 'ℹ️'
    SEARCH = '🔍'
    LOCK = '🔐'
    KEY = '🔑'
    PHONE = '📱'
    CLOCK = '⏰'
    HOURGLASS = '⏳'
    ARROW = '➡️'
    STAR = '⭐'
    FIRE = '🔥'
    ROCKET = '🚀'
    ROBOT = '🤖'
    SATELLITE = '🛰️'
    SIGNAL = '📶'
    COMPASS = '🧭'
    GEAR = '⚙️'
    LINK = '🔗'
    EYES = '👀'
    PARTY = '🎉'
    THUMBS_UP = '👍'
    THUMBS_DOWN = '👎'
    HEART = '❤️'
    MONEY = '💰'
    TROPHY = '🏆'
    SHIELD = '🛡️'
    BELL = '🔔'
    MAIL = '📧'

class StatusType(Enum):
    SUCCESS = "SUCCESS"
    ERROR = "ERROR"
    WARNING = "WARNING"
    INFO = "INFO"
    PROCESSING = "PROCESSING"

class ConsoleUI:
    @staticmethod
    def clear_screen():
        """Clear terminal screen"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    @staticmethod
    def clear_line():
        """Clear current line"""
        print('\r' + ' ' * 100 + '\r', end='')
    
    @staticmethod
    def print_header():
        """Print main header"""
        ConsoleUI.clear_screen()
        print(f"{Colors.BRIGHT_CYAN}{'='*70}")
        print(f"{Colors.BRIGHT_MAGENTA}{Colors.BOLD}🤖 MNIT NETWORK AUTO BOT PRO v2.0{Colors.RESET}")
        print(f"{Colors.BRIGHT_CYAN}{'='*70}{Colors.RESET}")



    @staticmethod
    def print_banner():
     """Print ASCII art banner that auto-fits terminal width"""
     # Get terminal width
     try:
        width = shutil.get_terminal_size().columns
     except:
        width = 80
    
     # Ensure minimum width
     width = max(70, width)
    
     # Create border strings
     top_border = f"{Colors.BRIGHT_CYAN}╔{'═' * (width - 2)}╗"
     bottom_border = f"{Colors.BRIGHT_CYAN}╚{'═' * (width - 2)}╝{Colors.RESET}"
    
     banner = f"""
{top_border}
║{Colors.BRIGHT_MAGENTA}  ███╗   ███╗███╗   ██╗██╗████████╗   ███████╗ ██████╗ ████████╗  {Colors.BRIGHT_CYAN}║
║{Colors.BRIGHT_MAGENTA}  ████╗ ████║████╗  ██║██║╚══██╔══╝   ██╔════╝██╔═══██╗╚══██╔══╝  {Colors.BRIGHT_CYAN}║
║{Colors.BRIGHT_MAGENTA}  ██╔████╔██║██╔██╗ ██║██║   ██║█████╗███████╗██║   ██║   ██║     {Colors.BRIGHT_CYAN}║
║{Colors.BRIGHT_MAGENTA}  ██║╚██╔╝██║██║╚██╗██║██║   ██║╚════╝╚════██║██║   ██║   ██║     {Colors.BRIGHT_CYAN}║
║{Colors.BRIGHT_MAGENTA}  ██║ ╚═╝ ██║██║ ╚████║██║   ██║      ███████║╚██████╔╝   ██║     {Colors.BRIGHT_CYAN}║
║{Colors.BRIGHT_MAGENTA}  ╚═╝     ╚═╝╚═╝  ╚═══╝╚═╝   ╚═╝      ╚══════╝ ╚═════╝    ╚═╝     {Colors.BRIGHT_CYAN}║
║{Colors.BRIGHT_YELLOW}           ╔══════════════════════════════════════════════════╗      {Colors.BRIGHT_CYAN}║
║{Colors.BRIGHT_YELLOW}           ║     WITH WHATSAPP & FACEBOOK FILTER SYSTEM BY AMAN      ║      {Colors.BRIGHT_CYAN}║
║{Colors.BRIGHT_YELLOW}           ╚══════════════════════════════════════════════════╝      {Colors.BRIGHT_CYAN}║
{bottom_border}
     """
     print(banner)





    @staticmethod
    def print_status(message, status_type=StatusType.INFO, icon=None, newline=True):
        """Print status message with color coding"""
        colors = {
            StatusType.SUCCESS: Colors.GREEN,
            StatusType.ERROR: Colors.RED,
            StatusType.WARNING: Colors.YELLOW,
            StatusType.INFO: Colors.CYAN,
            StatusType.PROCESSING: Colors.MAGENTA
        }
        
        icons = {
            StatusType.SUCCESS: Colors.CHECK,
            StatusType.ERROR: Colors.CROSS,
            StatusType.WARNING: Colors.WARNING,
            StatusType.INFO: Colors.INFO,
            StatusType.PROCESSING: Colors.GEAR
        }
        
        color = colors.get(status_type, Colors.WHITE)
        display_icon = icon if icon else icons.get(status_type, "")
        
        if newline:
            print(f"{color}{display_icon} {message}{Colors.RESET}")
        else:
            print(f"{color}{display_icon} {message}{Colors.RESET}", end='', flush=True)
    
    @staticmethod
    def print_boxed(text, color=Colors.BRIGHT_CYAN):
        """Print text in a box"""
        lines = text.split('\n')
        max_len = max(len(line) for line in lines)
        
        print(f"{color}╔{'═'*(max_len+2)}╗{Colors.RESET}")
        for line in lines:
            padding = max_len - len(line)
            print(f"{color}║ {line}{' '*padding} ║{Colors.RESET}")
        print(f"{color}╚{'═'*(max_len+2)}╝{Colors.RESET}")
    
    @staticmethod
    def print_table(data, headers, colors=None):
        """Print data in a table format"""
        if not data:
            return
        
        col_widths = [len(str(h)) for h in headers]
        for row in data:
            for i, cell in enumerate(row):
                col_widths[i] = max(col_widths[i], len(str(cell)))
        
        # Print header
        header_line = "┌"
        for i, width in enumerate(col_widths):
            header_line += "─" * (width + 2)
            if i < len(col_widths) - 1:
                header_line += "┬"
        header_line += "┐"
        print(f"{Colors.BRIGHT_BLUE}{header_line}{Colors.RESET}")
        
        # Print headers
        header_cells = []
        for i, header in enumerate(headers):
            header_cells.append(f" {str(header).ljust(col_widths[i])} ")
        print(f"{Colors.BRIGHT_BLUE}│{Colors.BRIGHT_WHITE}{'│'.join(header_cells)}{Colors.BRIGHT_BLUE}│{Colors.RESET}")
        
        # Print separator
        sep_line = "├"
        for i, width in enumerate(col_widths):
            sep_line += "─" * (width + 2)
            if i < len(col_widths) - 1:
                sep_line += "┼"
        sep_line += "┤"
        print(f"{Colors.BRIGHT_BLUE}{sep_line}{Colors.RESET}")
        
        # Print rows
        for row_idx, row in enumerate(data):
            row_cells = []
            for i, cell in enumerate(row):
                cell_color = colors[i] if colors and i < len(colors) else Colors.WHITE
                row_cells.append(f"{cell_color} {str(cell).ljust(col_widths[i])} {Colors.RESET}")
            print(f"{Colors.BRIGHT_BLUE}│{'│'.join(row_cells)}{Colors.BRIGHT_BLUE}│{Colors.RESET}")
        
        # Print footer
        footer_line = "└"
        for i, width in enumerate(col_widths):
            footer_line += "─" * (width + 2)
            if i < len(col_widths) - 1:
                footer_line += "┴"
        footer_line += "┘"
        print(f"{Colors.BRIGHT_BLUE}{footer_line}{Colors.RESET}")
    
    @staticmethod
    def progress_bar(iteration, total, prefix='', suffix='', length=30, fill='█', empty='░', color_start=Colors.BRIGHT_BLUE, color_end=Colors.RESET):
        """Display clean progress bar with less updates"""
        percent = ("{0:.1f}").format(100 * (iteration / float(total)))
        filled_length = int(length * iteration // total)
        bar = fill * filled_length + empty * (length - filled_length)
        
        # Add color based on percentage
        if percent >= 75:
            bar_color = Colors.GREEN
        elif percent >= 40:
            bar_color = Colors.YELLOW
        else:
            bar_color = Colors.RED
        
        return f'{color_start}{prefix}{Colors.RESET} {bar_color}[{bar}]{Colors.RESET} {Colors.BRIGHT_WHITE}{percent}%{Colors.RESET} {color_start}{suffix}{Colors.RESET}'

class OTPMonitor:
    """Clean OTP monitoring with better animation control"""
    def __init__(self, bot_instance):
        self.bot = bot_instance
        self.spinner_chars = ['⠋', '⠙', '⠹', '⠸', '⠼', '⠴', '⠦', '⠧', '⠇', '⠏']
        self.spinner_idx = 0
        self.last_update_time = 0
        self.update_interval = 0.5  # Update every 0.5 seconds
    
    def monitor(self, target_number: str, timeout: int = 120):
        """Clean OTP monitoring with controlled updates"""
        start_time = time.time()
        check_count = 0
        last_progress = -1
        last_display = ""
        
        # Print initial status
        print(f"\n{Colors.BRIGHT_CYAN}{Colors.HOURGLASS} OTP Monitoring Started")
        print(f"{Colors.BRIGHT_WHITE}📱 Target: {Colors.BRIGHT_GREEN}{target_number}")
        print(f"{Colors.BRIGHT_WHITE}⏰ Timeout: {Colors.BRIGHT_YELLOW}{timeout}s")
        print(f"{Colors.BRIGHT_WHITE}📝 Press {Colors.BRIGHT_GREEN}ENTER{Colors.BRIGHT_WHITE} to skip")
        print(f"{Colors.BRIGHT_CYAN}{'─'*60}{Colors.RESET}\n")
        
        while time.time() - start_time < timeout:
            current_time = time.time()
            elapsed = int(current_time - start_time)
            remaining = timeout - elapsed
            
            # Check for skip
            if self.bot.check_for_enter():
                ConsoleUI.clear_line()
                print(f"\n{Colors.BRIGHT_YELLOW}⏩ Skipping to next number...{Colors.RESET}")
                return None
            
            # Check for OTP every 2 seconds (not too frequent)
            if elapsed % 2 == 0 and elapsed > check_count:
                check_count += 1
                result = self.bot.check_otp_once()
                if result:
                    for num in result:
                        if num['number'] == target_number:
                            if num['status'] == 'success' and num['otp']:
                                return self._handle_success(num, elapsed, check_count)
                            elif num['status'] == 'failed':
                                return self._handle_failure(target_number)
            
            # Only update display if enough time has passed
            if current_time - self.last_update_time >= self.update_interval:
                self.last_update_time = current_time
                progress = int((elapsed / timeout) * 100)
                
                # Only update if progress changed or spinner should move
                if progress != last_progress or self.spinner_idx % 2 == 0:
                    last_progress = progress
                    self._update_display(elapsed, remaining, progress, check_count)
            
            # Small sleep to prevent CPU hogging
            time.sleep(0.1)
        
        # Timeout reached
        print(f"\n{Colors.BRIGHT_YELLOW}{Colors.CLOCK} Timeout! No OTP received in {timeout}s{Colors.RESET}")
        return None
    
    def _update_display(self, elapsed, remaining, progress, check_count):
        """Update the display with progress"""
        # Update spinner
        self.spinner_idx = (self.spinner_idx + 1) % len(self.spinner_chars)
        spinner = self.spinner_chars[self.spinner_idx]
        
        # Create progress bar (only update when progress changes)
        bar_length = 30
        filled = int(progress / 100 * bar_length)
        bar = f"{Colors.GREEN}█{Colors.RESET}" * filled + f"{Colors.WHITE}░{Colors.RESET}" * (bar_length - filled)
        
        # Format time display
        time_display = f"{Colors.YELLOW}{elapsed:3d}s{Colors.RESET} / {Colors.CYAN}{remaining:3d}s{Colors.RESET}"
        
        display = f"\r\033[K{Colors.CYAN}{spinner}{Colors.RESET} " \
          f"{Colors.BRIGHT_WHITE}Waiting for OTP{Colors.RESET} " \
          f"[{bar}] " \
          f"{Colors.MAGENTA}Checks: {check_count:2d}{Colors.RESET}"

        print(display, end='', flush=True)
    def _handle_success(self, num_data, elapsed, check_count):
        """Handle successful OTP reception"""
        print(f"\n\n{Colors.BRIGHT_GREEN}{Colors.PARTY} OTP RECEIVED! {Colors.PARTY}")
        print(f"{Colors.BRIGHT_WHITE}⏱️  Time: {elapsed}s | 🔍 Checks: {check_count}")
        print(f"{Colors.BRIGHT_CYAN}{'─'*50}{Colors.RESET}")
        
        # Display OTP in a nice box
        otp_box = f"""
{Colors.BRIGHT_GREEN}┌{'─'*48}┐
│{Colors.BRIGHT_WHITE}{'🎉 OTP SUCCESS!':^48}{Colors.BRIGHT_GREEN}│
├{'─'*48}┤
│{Colors.BRIGHT_CYAN}  📱 Number: {Colors.BRIGHT_YELLOW}{num_data['number']:<34}{Colors.BRIGHT_GREEN}│
│{Colors.BRIGHT_CYAN}  🔐 OTP Code: {Colors.BRIGHT_YELLOW}{Colors.BOLD}{num_data['otp']}{Colors.RESET}{Colors.BRIGHT_GREEN}{' '*27}│
└{'─'*48}┘{Colors.RESET}
        """
        print(otp_box)
        
        if num_data.get('sms_content'):
            print(f"\n{Colors.BRIGHT_CYAN}📨 SMS Content:{Colors.RESET}")
            print(f"{Colors.WHITE}{num_data['sms_content']}{Colors.RESET}")
        
        return num_data
    
    def _handle_failure(self, target_number):
        """Handle OTP failure"""
        print(f"\n{Colors.BRIGHT_RED}{Colors.CROSS} Number failed: {target_number}{Colors.RESET}")
        return {'status': 'failed', 'number': target_number}

class MNITAutoBot:
    def __init__(self, email: str, password: str, scrapingant_api_key: str, base_url: str = "https://v2.mnitnetwork.com"):
        self.email = email
        self.password = password
        self.scrapingant_api_key = scrapingant_api_key
        self.base_url = base_url
        self.session_token = None
        self.auth_token = None
        self.session = requests.Session()
        self.otp_monitor = OTPMonitor(self)
        self.stats = {
            "total_checked": 0,
            "whatsapp_numbers": 0,
            "facebook_numbers": 0,
            "valid_numbers": 0,
            "otp_received": 0,
            "errors": 0,
            "skipped": 0
        }
        
        # Set common headers
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Mobile Safari/537.36',
            'sec-ch-ua': '"Chromium";v="137", "Not/A)Brand";v="24"',
            'sec-ch-ua-mobile': '?1',
            'sec-ch-ua-platform': '"Android"',
            'x-requested-with': 'XMLHttpRequest',
            'origin': base_url,
            'sec-fetch-site': 'same-origin',
            'sec-fetch-mode': 'cors',
            'sec-fetch-dest': 'empty',
            'accept-language': 'en-US,en;q=0.9',
        })
        
        # Initial cookies
        self.session.cookies.set('_ga', 'GA1.1.1116963727.1764768972')
        self.session.cookies.set('_ga_DTBL962NC5', 'GS2.1.s1764768972$o1$g1$t1764771132$j16$l0$h0')
    
    def extract_fb_tokens(self):
        url = "https://www.facebook.com/login/identify"
        headers = {
            'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64; rv:145.0) Gecko/20100101 Firefox/145.0',
            'Accept': '*/*',
            'Accept-Language': 'en-US,en;q=0.5',
            'Referer': 'https://www.facebook.com/login/identify',
            'Origin': 'https://www.facebook.com',
            'Alt-Used': 'www.facebook.com',
            'Connection': 'keep-alive',
            'Sec-Fetch-Dest': 'empty',
            'Sec-Fetch-Mode': 'cors',
            'Sec-Fetch-Site': 'same-origin',
        }
        try:
            ConsoleUI.print_status("Extracting Facebook tokens...", StatusType.PROCESSING, Colors.EYES)
            r = requests.get(url, headers=headers, timeout=30)
            soup = BeautifulSoup(r.text, "html.parser")
            lsd_input = soup.find("input", {"name": "lsd"})
            lsd_value = lsd_input.get("value") if lsd_input else None
            
            script_tags = soup.find_all('script')
            js_datr = None
            for script in script_tags:
                if script.string:
                    pattern = r'DeferredCookie.*?addToQueue.*?\["_js_datr","([^"]+)"'
                    match = re.search(pattern, script.string, re.DOTALL)
                    if match:
                        js_datr = match.group(1)
                        break
            
            if lsd_value and js_datr:
                ConsoleUI.print_status("Facebook tokens extracted", StatusType.SUCCESS)
                return lsd_value, js_datr
            else:
                ConsoleUI.print_status("Failed to extract Facebook tokens", StatusType.WARNING)
                return None, None
        except Exception as e:
            ConsoleUI.print_status(f"Error extracting tokens: {str(e)[:50]}", StatusType.ERROR)
            return None, None
    
    def check_facebook_single(self, number, lsd, js):
        """Check Facebook for a single number"""
        if not lsd or not js:
            return "TOKEN_ERROR"
        
        cookies = {'datr': js}
        headers = {
            'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64; rv:145.0) Gecko/20100101 Firefox/145.0',
            'Accept': '*/*',
            'Accept-Language': 'en-US,en;q=0.5',
            'Referer': 'https://www.facebook.com/login/identify/?_rdr',
            'Content-Type': 'application/x-www-form-urlencoded',
            'Origin': 'https://www.facebook.com',
            'Alt-Used': 'www.facebook.com',
            'Connection': 'keep-alive',
            'Sec-Fetch-Dest': 'empty',
            'Sec-Fetch-Mode': 'cors',
            'Sec-Fetch-Site': 'same-origin',
        }
        params = {'ctx': 'recover'}
        data = {
            'lsd': lsd,
            'email': number,
            'did_submit': '1',
            '__a': '1'
        }
        
        try:
            response = requests.post(
                'https://www.facebook.com/ajax/login/help/identify.php',
                params=params,
                cookies=cookies,
                headers=headers,
                data=data,
                timeout=30
            )
            
            if "Your search did not return any results" in response.text:
                return "NO_FACEBOOK"
            elif "These accounts matched your search" in response.text:
                self.stats["facebook_numbers"] += 1
                return "HAS_FACEBOOK"
            elif "justknobxData" in response.text:
                self.stats["facebook_numbers"] += 1
                return "HAS_FACEBOOK"
            else:
                print(response.text)
                return "UNKNOWN"
        except Exception as e:
            self.stats["errors"] += 1
            return f"ERROR: {str(e)[:30]}"
    
    def check_whatsapp(self, number: str) -> str:
        """Check if number is on WhatsApp using umnico.com via ScrapingAnt"""
        clean_number = number.replace('+', '')
        umnico_url = f"https://umnico.com/api/tools/checker?phone={clean_number}"
        encoded_url = quote(umnico_url, safe='')
        scrapingant_url = WHATSAPP_API_URL.format(
            url=encoded_url,
            api_key=self.scrapingant_api_key
        )
        
        try:
            response = requests.get(scrapingant_url, timeout=30)
            
            if response.status_code == 200:
                try:
                    content = response.text
                    if content:
                        try:
                            umnico_data = json.loads(content)
                            if 'exists' in umnico_data:
                                exists = umnico_data['exists']
                                result = "NO WHATSAPP" if not exists else "ON WHATSAPP"
                                if exists:
                                    self.stats["whatsapp_numbers"] += 1
                                return result
                            elif 'is_on_whatsapp' in umnico_data:
                                exists = umnico_data['is_on_whatsapp']
                                result = "NO WHATSAPP" if not exists else "ON WHATSAPP"
                                if exists:
                                    self.stats["whatsapp_numbers"] += 1
                                return result
                        except json.JSONDecodeError:
                            content_lower = content.lower()
                            if 'true' in content_lower or 'exists' in content_lower:
                                self.stats["whatsapp_numbers"] += 1
                                return "ON WHATSAPP"
                            elif 'false' in content_lower or 'not found' in content_lower:
                                return "NO WHATSAPP"
                    
                    return "UNKNOWN_RESPONSE"
                except Exception as e:
                    return "PARSE_ERROR"
            else:
                return f"API_ERROR: HTTP {response.status_code}"
        except requests.exceptions.Timeout:
            return "TIMEOUT"
        except Exception as e:
            return f"API_ERROR: {str(e)[:30]}"
    
    def login(self) -> bool:
        """Login to MNIT Network and get session token"""
        ConsoleUI.print_status("Initializing login sequence...", StatusType.PROCESSING, Colors.LOCK)
        
        url = f"{self.base_url}/api/v1/mnitnetworkcom/auth/login"
        headers = {
            'content-type': 'application/x-www-form-urlencoded',
            'referer': f'{self.base_url}/auth/login'
        }
        data = {'email': self.email, 'password': self.password}
        
        try:
            # Show login animation
            print(f"{Colors.CYAN}⠋ Logging in...", end='', flush=True)
            response = self.session.post(url, headers=headers, data=data, timeout=30)
            ConsoleUI.clear_line()
            
            if response.status_code == 200:
                result = response.json()
                if result.get('meta', {}).get('code') == 201:
                    self.session_token = result['data']['user']['session']
                    self.session.cookies.set('mnitnetworkcom_session', self.session_token)
                    self.session.cookies.set('mnitnetworkcom_accountType', 'user')
                    
                    user_info = result['data']['user']
                    ConsoleUI.print_status(f"Welcome, {user_info['fullname']}!", StatusType.SUCCESS, Colors.CHECK)
                    return True
                else:
                    ConsoleUI.print_status("Login failed: Invalid credentials", StatusType.ERROR)
                    return False
            else:
                ConsoleUI.print_status(f"HTTP error: {response.status_code}", StatusType.ERROR)
                return False
        except Exception as e:
            ConsoleUI.print_status(f"Login error: {str(e)[:50]}", StatusType.ERROR)
            return False
    
    def get_auth_token(self) -> bool:
        """Get the hitauth token for API access"""
        if not self.session_token:
            ConsoleUI.print_status("No session token available", StatusType.ERROR)
            return False
        
        ConsoleUI.print_status("Requesting authentication token...", StatusType.PROCESSING, Colors.KEY)
        
        url = f"{self.base_url}/api/v1/mnitnetworkcom/auth/hitauth"
        headers = {
            'content-type': 'application/x-www-form-urlencoded',
            'referer': f'{self.base_url}/dashboard/getnum'
        }
        data = {
            'mnitnetworkcom_session': self.session_token,
            'mnitnetworkcom_url': f'{self.base_url}/dashboard/getnum'
        }
        
        try:
            print(f"{Colors.MAGENTA}⠋ Generating secure token...", end='', flush=True)
            response = self.session.post(url, headers=headers, data=data, timeout=30)
            ConsoleUI.clear_line()
            
            if response.status_code == 200:
                result = response.json()
                if result.get('meta', {}).get('code') == 201:
                    self.auth_token = result['data']['token']
                    self.session.cookies.set('mnitnetworkcom_mhitauth', self.auth_token)
                    ConsoleUI.print_status("Token generated", StatusType.SUCCESS, Colors.CHECK)
                    return True
                else:
                    ConsoleUI.print_status("Token generation failed", StatusType.ERROR)
                    return False
            else:
                ConsoleUI.print_status(f"HTTP error: {response.status_code}", StatusType.ERROR)
                return False
        except Exception as e:
            ConsoleUI.print_status(f"Token error: {str(e)[:50]}", StatusType.ERROR)
            return False
    
    def get_number(self, range_pattern: str) -> Optional[Dict[str, Any]]:
        """Get a phone number from specified range"""
        if not self.auth_token:
            ConsoleUI.print_status("Not authenticated", StatusType.ERROR)
            return None
        
        url = f"{self.base_url}/api/v1/mnitnetworkcom/dashboard/getnum"
        headers = {
            'content-type': 'application/x-www-form-urlencoded',
            'mhitauth': self.auth_token,
            'referer': f'{self.base_url}/dashboard/getnum?range={range_pattern}'
        }
        data = {
            'range': range_pattern,
            'national': 'false',
            'removePlus': 'false',
            'app': 'null',
            'carrier': 'null'
        }
        
        try:
            print(f"{Colors.CYAN}⠋ Fetching number...", end='', flush=True)
            response = self.session.post(url, headers=headers, data=data, timeout=30)
            ConsoleUI.clear_line()
            
            if response.status_code == 200:
                result = response.json()
                if result.get('meta', {}).get('code') == 201:
                    number_data = result['data']
                    return number_data
                else:
                    ConsoleUI.print_status(f"Failed: {result.get('message', 'Unknown')}", StatusType.WARNING)
                    return None
            else:
                ConsoleUI.print_status(f"HTTP error: {response.status_code}", StatusType.WARNING)
                return None
        except Exception as e:
            ConsoleUI.print_status(f"Network error: {str(e)[:50]}", StatusType.WARNING)
            return None
    
    def find_valid_number(self, range_pattern: str, lsd, js, max_attempts: int = 20) -> Optional[Dict[str, Any]]:
        """Find a valid number (has Facebook, no WhatsApp)"""
        attempts = 0
        
        ConsoleUI.print_boxed(f"🔍 SEARCHING: {range_pattern}\n🎯 TARGET: Facebook ✓ | WhatsApp ✗", Colors.BRIGHT_YELLOW)
        
        while attempts < max_attempts:
            attempts += 1
            self.stats["total_checked"] += 1
            
            # Show attempt counter
            attempt_display = f"{Colors.BRIGHT_CYAN}Attempt {attempts}/{max_attempts}{Colors.RESET}"
            print(f"\r{attempt_display}", end='', flush=True)
            
            # Get number
            number_data = self.get_number(range_pattern)
            if not number_data:
                time.sleep(1)
                continue
            
            number = number_data['number']
            
            # Check Facebook
            fb_status = self.check_facebook_single(number, lsd, js)
            
            if fb_status == "HAS_FACEBOOK":
                # Check WhatsApp only if Facebook exists
                whatsapp_status = self.check_whatsapp(number)
                
                if whatsapp_status == "NO WHATSAPP":
                    ConsoleUI.clear_line()
                    print(f"\n{Colors.BRIGHT_GREEN}{Colors.TROPHY} PERFECT NUMBER FOUND!{Colors.RESET}")
                    print(f"{Colors.BRIGHT_WHITE}📱 Number: {Colors.BRIGHT_GREEN}{number}")
                    print(f"{Colors.BRIGHT_WHITE}🌍 Country: {Colors.BRIGHT_CYAN}{number_data['cantryName']}")
                    print(f"{Colors.BRIGHT_WHITE}⏰ Expires: {Colors.BRIGHT_YELLOW}{number_data['expary']}")
                    print(f"{Colors.BRIGHT_GREEN}✓ Has Facebook ✓ No WhatsApp{Colors.RESET}")
                    
                    self.stats["valid_numbers"] += 1
                    return number_data
                elif whatsapp_status == "ON WHATSAPP":
                    print(f" {Colors.YELLOW}✗ WhatsApp{Colors.RESET}", end='', flush=True)
                    time.sleep(0.5)
                else:
                    print(f" {Colors.RED}⚠️ Error{Colors.RESET}", end='', flush=True)
                    time.sleep(1)
            elif fb_status == "NO_FACEBOOK":
                print(f" {Colors.CYAN}✗ No FB{Colors.RESET}", end='', flush=True)
                time.sleep(0.5)
            else:
                print(f" {Colors.RED}⚠️ Error{Colors.RESET}", end='', flush=True)
                time.sleep(1)
        
        ConsoleUI.clear_line()
        print(f"\n{Colors.BRIGHT_RED}{Colors.CROSS} No valid numbers found after {max_attempts} attempts{Colors.RESET}")
        return None
    
    def check_otp(self, target_number: str, timeout: int = 120) -> Optional[Dict[str, Any]]:
        """Monitor for OTP using the cleaner monitor"""
        return self.otp_monitor.monitor(target_number, timeout)
    
    def check_otp_once(self) -> Optional[list]:
        """Check OTP status once for all numbers"""
        current_date = "04_12_2025" #datetime.now().strftime("%d_%m_%Y")
        timestamp = int(time.time() * 1000)
        
        url = f"{self.base_url}/api/v1/mnitnetworkcom/dashboard/getnuminfo?_date={current_date}&_page=1&_={timestamp}"
        headers = {'mhitauth': self.auth_token, 'referer': f'{self.base_url}/dashboard/getnum'}
        
        try:
            response = self.session.get(url, headers=headers, timeout=10)
            if response.status_code == 200:
                result = response.json()
                if result.get('meta', {}).get('code') == 200:
                    return result['data']['num']
        except:
            pass
        
        return None
    
    def check_for_enter(self) -> bool:
        """Check if user pressed ENTER (non-blocking)"""
        try:
            import select
            if sys.stdin in select.select([sys.stdin], [], [], 0)[0]:
                sys.stdin.readline()
                self.stats["skipped"] += 1
                return True
        except:
            pass
        return False
    
    def display_stats(self):
        """Display current statistics"""
        stats_table = [
            ["Total Checked", self.stats["total_checked"]],
            ["Valid Numbers", self.stats["valid_numbers"]],
            ["WhatsApp Numbers", self.stats["whatsapp_numbers"]],
            ["Facebook Numbers", self.stats["facebook_numbers"]],
            ["OTP Received", self.stats["otp_received"]],
            ["Skipped", self.stats["skipped"]],
            ["Errors", self.stats["errors"]]
        ]
        
        ConsoleUI.print_table(stats_table, ["Metric", "Count"], [Colors.BRIGHT_CYAN, Colors.BRIGHT_GREEN])
    
    def auto_flow(self, range_pattern: str = "22501515751XXX", otp_timeout: int = 120):
        """Main automatic flow with WhatsApp filtering"""
        ConsoleUI.print_header()
        ConsoleUI.print_banner()
        
        ConsoleUI.print_status("Initializing bot systems...", StatusType.PROCESSING, Colors.ROBOT)
        ConsoleUI.print_status(f"ScrapingAnt API: {self.scrapingant_api_key[:12]}...", StatusType.INFO, Colors.SATELLITE)
        
        # Login
        if not self.login():
            ConsoleUI.print_status("Login failed. Exiting...", StatusType.ERROR)
            return
        
        # Get auth token
        if not self.get_auth_token():
            ConsoleUI.print_status("Authentication failed. Exiting...", StatusType.ERROR)
            return
        
        # Get Facebook tokens
        ConsoleUI.print_status("Preparing Facebook checker...", StatusType.PROCESSING, Colors.EYES)
        lsd, js = self.extract_fb_tokens()
        
        current_range = range_pattern
        
        while True:
            self.get_auth_token()
            ConsoleUI.print_header()
            ConsoleUI.print_banner()
            
            # Display dashboard
            dashboard = f"""
{Colors.BRIGHT_CYAN}╔{'═'*64}╗
║{Colors.BRIGHT_YELLOW}{'📊 DASHBOARD':<64}{Colors.BRIGHT_CYAN}║
╠{'═'*64}╣
║{Colors.BRIGHT_WHITE}  Range:    {Colors.BRIGHT_GREEN}{current_range:<56}{Colors.BRIGHT_CYAN}║
║{Colors.BRIGHT_WHITE}  User:     {Colors.BRIGHT_CYAN}{self.email:<56}{Colors.BRIGHT_CYAN}║
║{Colors.BRIGHT_WHITE}  OTP Timeout: {Colors.BRIGHT_YELLOW}{otp_timeout}s{' '*45}{Colors.BRIGHT_CYAN}║
╚{'═'*64}╝{Colors.RESET}
            """
            print(dashboard)
            
            self.display_stats()
            
            # Show controls
            controls = f"""
{Colors.BRIGHT_MAGENTA}╔{'═'*68}╗
║{Colors.BRIGHT_WHITE}{'🎮 CONTROLS':<68}{Colors.BRIGHT_MAGENTA}║
╠{'═'*68}╣
║{Colors.BRIGHT_GREEN}  ENTER{Colors.BRIGHT_WHITE} - Get next number (filtered){' '*28}{Colors.BRIGHT_MAGENTA}║
║{Colors.BRIGHT_YELLOW}  R{Colors.BRIGHT_WHITE}     - Change range pattern{' '*37}{Colors.BRIGHT_MAGENTA}║
║{Colors.BRIGHT_CYAN}  S{Colors.BRIGHT_WHITE}     - Show current stats{' '*39}{Colors.BRIGHT_MAGENTA}║
║{Colors.BRIGHT_RED}  Q{Colors.BRIGHT_WHITE}     - Quit bot{' '*49}{Colors.BRIGHT_MAGENTA}║
╚{'═'*68}╝{Colors.RESET}
            """
            print(controls)
            
            # Find valid number
            print(f"\n{Colors.BRIGHT_CYAN}{Colors.SEARCH} Searching for valid number...{Colors.RESET}")
            number_data = self.find_valid_number(current_range, lsd, js)
            
            if not number_data:
                print(f"\n{Colors.BRIGHT_YELLOW}⚠️  Press ENTER to retry or R to change range...{Colors.RESET}")
                choice = input().strip().lower()
                if choice == 'r':
                    current_range = input(f"New range [{current_range}]: ").strip() or current_range
                continue
            
            number = number_data['number']
            
            # Monitor for OTP
            print(f"\n{Colors.BRIGHT_GREEN}🎯 Number acquired! Starting OTP monitoring...{Colors.RESET}")
            otp_result = self.check_otp(number, otp_timeout)
            
            if otp_result and 'otp' in otp_result and otp_result['otp']:
                self.stats["otp_received"] += 1
                # Wait a moment for user to see the result
                time.sleep(2)
            
            # Ask for next action
            print(f"\n{Colors.BRIGHT_CYAN}{'─'*60}{Colors.RESET}")
            print(f"{Colors.BRIGHT_WHITE}Choose next action:{Colors.RESET}")
            
            choice = input(f"{Colors.BRIGHT_CYAN}[{Colors.BRIGHT_GREEN}ENTER{Colors.BRIGHT_CYAN}] Next | "
                          f"{Colors.BRIGHT_YELLOW}R{Colors.BRIGHT_CYAN}] Range | "
                          f"{Colors.BRIGHT_CYAN}S{Colors.BRIGHT_CYAN}] Stats | "
                          f"{Colors.BRIGHT_RED}Q{Colors.BRIGHT_CYAN}] Quit: {Colors.RESET}").strip().lower()
            
            if choice == 'q':
                self._show_farewell()
                break
            elif choice == 'r':
                new_range = input(f"New range [{current_range}]: ").strip()
                if new_range:
                    current_range = new_range
            elif choice == 's':
                continue
            
            # Small delay before next iteration
            time.sleep(1)
    
    def _show_farewell(self):
        """Show farewell message with stats"""
        ConsoleUI.print_header()
        farewell = f"""
{Colors.BRIGHT_MAGENTA}{'☆'*70}
{'☆'*70}
{'☆'*20}{Colors.BRIGHT_YELLOW} BOT SESSION ENDED {Colors.BRIGHT_MAGENTA}{'☆'*20}
{'☆'*70}
{'☆'*70}{Colors.RESET}

{Colors.BRIGHT_CYAN}╔{'═'*68}╗
║{Colors.BRIGHT_WHITE}{'📊 FINAL STATISTICS':^68}{Colors.BRIGHT_CYAN}║
╠{'═'*68}╣
"""
        print(farewell)
        self.display_stats()
        print(f"{Colors.BRIGHT_CYAN}╚{'═'*68}╝{Colors.RESET}")
        print(f"\n{Colors.BRIGHT_GREEN}👋 Thank you for using MNIT Auto Bot!{Colors.RESET}\n")

def save_config():
    """Save configuration to file"""
    ConsoleUI.clear_screen()
    ConsoleUI.print_header()
    
    title = f"""
{Colors.BRIGHT_CYAN}╔{'═'*68}╗
║{Colors.BRIGHT_YELLOW}{'⚙️  BOT CONFIGURATION SETUP':^68}{Colors.BRIGHT_CYAN}║
╚{'═'*68}╝{Colors.RESET}
    """
    print(title)
    
    print(f"\n{Colors.BRIGHT_WHITE}Please enter your credentials:{Colors.RESET}")
    
    email = input(f"{Colors.BRIGHT_CYAN}📧 Email:{Colors.BRIGHT_WHITE} ").strip()
    password = input(f"{Colors.BRIGHT_CYAN}🔐 Password:{Colors.BRIGHT_WHITE} ")
    scrapingant_key = input(f"{Colors.BRIGHT_CYAN}🛰️  ScrapingAnt API Key:{Colors.BRIGHT_WHITE} ").strip()
    
    config = {
        'email': email,
        'password': password,
        'scrapingant_api_key': scrapingant_key
    }
    
    with open('mnit_config.json', 'w') as f:
        json.dump(config, f, indent=2)
    
    ConsoleUI.print_status("Configuration saved", StatusType.SUCCESS)
    return config

def load_config():
    """Load configuration from file"""
    try:
        with open('mnit_config.json', 'r') as f:
            config = json.load(f)
        ConsoleUI.print_status("Configuration loaded", StatusType.SUCCESS)
        return config
    except FileNotFoundError:
        ConsoleUI.print_status("No saved configuration found", StatusType.WARNING)
        return None
    except json.JSONDecodeError:
        ConsoleUI.print_status("Invalid configuration file", StatusType.ERROR)
        return None

def main():
    ConsoleUI.clear_screen()
    ConsoleUI.print_header()
    ConsoleUI.print_banner()
    
    # Load or create config
    config = load_config()
    
    if config:
        print(f"\n{Colors.BRIGHT_WHITE}Found saved configuration:")
        print(f"{Colors.BRIGHT_CYAN}📧 Email:{Colors.BRIGHT_WHITE} {config['email']}")
        print(f"{Colors.BRIGHT_CYAN}🛰️  API Key:{Colors.BRIGHT_WHITE} {config['scrapingant_api_key'][:15]}...")
        
        use_saved = input(f"\n{Colors.BRIGHT_YELLOW}Use saved configuration? (Y/n):{Colors.BRIGHT_WHITE} ").strip().lower()
        if use_saved != 'y' and use_saved != '':
            config = save_config()
    else:
        config = save_config()
    
    # Get settings
    ConsoleUI.print_status("Bot Configuration", StatusType.INFO, Colors.GEAR)
    
    default_range = "22501515751XXX"
    range_input = input(f"{Colors.BRIGHT_CYAN}📞 Range pattern [{default_range}]:{Colors.BRIGHT_WHITE} ").strip()
    if not range_input:
        range_input = default_range
    
    timeout_input = input(f"{Colors.BRIGHT_CYAN}⏰ OTP timeout in seconds [120]:{Colors.BRIGHT_WHITE} ").strip()
    timeout = int(timeout_input) if timeout_input else 120
    
    # Create and run bot
    ConsoleUI.print_status("Initializing bot...", StatusType.PROCESSING, Colors.ROBOT)
    
    bot = MNITAutoBot(
        email=config['email'],
        password=config['password'],
        scrapingant_api_key=config['scrapingant_api_key']
    )
    
    try:
        ConsoleUI.clear_screen()
        bot.auto_flow(range_input, timeout)
    except KeyboardInterrupt:
        print(f"\n\n{Colors.BRIGHT_YELLOW}⚠️  Bot interrupted by user{Colors.RESET}")
    except Exception as e:
        ConsoleUI.print_status(f"Critical error: {str(e)}", StatusType.ERROR)

if __name__ == "__main__":
    main()
