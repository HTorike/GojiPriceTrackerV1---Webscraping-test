import asyncio
from playwright.sync_api import sync_playwright
import requests
from bs4 import BeautifulSoup
import sqlite3
import re
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

DATABASE_FILE = 'priceTracker.db'

def get_product_price_and_name(url):
    
    PRICE_CLASS = 'mui-1q2ojdg-price_vista'
    NAME_CLASS = 'MuiTypography-root MuiTypography-h6 mui-vrkxks-product_info_title'

    

    try:

        with sync_playwright() as p:
            browser = p.webkit.launch()
            page = browser.new_page()
            page.goto(url, wait_until="domcontentloaded", timeout=60000)
            
            page.wait_for_selector(f'.{PRICE_CLASS}', timeout=60000)
            html_content = page.content()

            browser.close

        soup = BeautifulSoup(html_content, 'html.parser')

        price_tag = soup.find(itemprop = 'price')
        name_tag = soup.find(itemprop = 'name')

        if not price_tag:
            price_tag = soup.find('div', class_= PRICE_CLASS)

        if not name_tag:
            name_tag = soup.find('h1', class_= NAME_CLASS)

        if price_tag and name_tag:

            price_text = price_tag.get('content')

            if not price_text:
                price_text = price_tag.text.strip()

            product_name = name_tag.text.strip()

            clean_text = re.sub(r'[^\d,\.]', '', price_text)
            final_price_string = clean_text.replace(',', '')

            print(f"DEBUG: Texto bruto extraído: '{price_text}'")
            print(f"DEBUG: Valor final: {float(final_price_string)}")

            return float(final_price_string), product_name
        else:
            print(f"Alerta: Encontrado HTML, mas não encontrou preço ou nome na URL: {url}")
            return None, None
        
    except Exception as e:
        print(f"Erro no scraping (Playwright) na URL {url}: {e}")
        return None, None

def send_email_alert(recipient_email, product_name, new_price, product_url):
    SENDER_EMAIL = "patrick231102@gmail.com"
    SENDER_PASSWORD = "ydnp vtxt kghy eyic"

    msg = MIMEMultipart()
    msg['From'] = SENDER_EMAIL
    msg['To'] = recipient_email
    msg['Subject'] = f"[ALERTA DE PREÇO] {product_name} baixou!"

    body = f"""

    Olá!

    O preço do {product_name} caiu abaixo do seu preço-alvo!

    Preço-Alvo: R${new_price:.2f}
    Preço Atual: R${new_price:.2f}

    Aproveite a oferta agora: {product_url}

    Att.
    GojiPriceTraker MVP
    """

    msg.attach(MIMEText (body, 'plain'))

    try: 
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(SENDER_EMAIL, SENDER_PASSWORD)
        server.sendmail(SENDER_EMAIL, recipient_email, msg.as_string())
        server.quit()
        print(f"Alerta enviado com sucesso para {recipient_email}")
    except Exception as e: 
        print(f"Falha ao enviar e-mail: {e}")

def check_all_tracks():
    conn = sqlite3.connect(DATABASE_FILE)
    c = conn.cursor()

    c.execute("SELECT url, target_price, email, last_price FROM tracks")
    tracks = c.fetchall()

    for url, target_price, email, last_price in tracks:
        print(f"\nVerificando produto na url {url}")

        current_price, product_name = get_product_price_and_name(url)

        if current_price is None:
            continue
        if current_price <= target_price:
            print(f"SUCESSO!Preço R$ {current_price:.2f} é menor/igual ao alvo R$ {target_price:.2f}")

            if last_price is None or current_price < last_price:
                send_email_alert(email, product_name, current_price, url)
            else:
                print("Preço menor que o alvo, mas não mudou desde o último rastreamento. Sem envio")
        
        c.execute("UPDATE tracks SET last_price = ? WHERE url = ?", (current_price, url))
        conn.commit()

    conn.close()
    print("\nVerificação de todos os produtos concluída")

if __name__ == "__main__":
    check_all_tracks()
