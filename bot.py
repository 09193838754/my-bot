import time, requests
from web3 import Web3

# تنظیمات اختصاصی ناوگان مصطفی
TOKEN = "7668373334:AAEb2Nf_M3UIno9i9FpS-6GOfG00XWf6X18"
CHAT_ID = "101825545"
RPC = "https://arb1.arbitrum.io/rpc"
# لیست ولت‌های تو برای صید هم‌زمان
WALLETS = [
    "0x6d2b9E2ad6dE8787C1a8DceE9C770A4164F9bD98",
    "0x1deD727282728272827282728272827282728272",
    "0x2beB9E2ad6dE8787C1a8DceE9C770A4164F9bD98"
]

def start_mission():
    w3 = Web3(Web3.HTTPProvider(RPC))
    msg = "🚀 مصطفی، ناوگان در سرورهای ابری مایکروسافت مستقر شد! من ۲۴ ساعته بیدارم."
    requests.get(f"https://api.telegram.org/bot{TOKEN}/sendMessage?chat_id={CHAT_ID}&text={msg}")
    
    # حلقه بی‌پایان برای رصد و جمع‌آوری امتیاز
    while True:
        for addr in WALLETS:
            try:
                checksum_addr = w3.to_checksum_address(addr)
                balance = w3.eth.get_balance(checksum_addr)
                print(f"Scanning {addr[:6]}... Bal: {balance}")
            except: pass
        time.sleep(300) # هر ۵ دقیقه یک بار شبکه را چک کن

if __name__ == "__main__":
    start_mission()
