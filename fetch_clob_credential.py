from py_clob_client.client import ClobClient
import os

from dotenv import load_dotenv
load_dotenv()

client = ClobClient('https://clob.polymarket.com', key=os.getenv("PRIVATE_KEY"), chain_id=137)
creds = client.create_or_derive_api_creds()
print(f'POLY_API_KEY={creds.api_key}')
print(f'POLY_API_SECRET={creds.api_secret}')
print(f'POLY_API_PASSPHRASE={creds.api_passphrase}')
