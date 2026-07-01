import hashlib
import hmac
import time
from urllib.parse import urlencode


def get_timestamp():
    """
    Returns current timestamp in milliseconds.
    """
    return int(time.time() * 1000)


def generate_signature(secret_key, params):
    """
    Generates Binance HMAC SHA256 signature.
    """
    query_string = urlencode(params)

    signature = hmac.new(
        secret_key.encode("utf-8"),
        query_string.encode("utf-8"),
        hashlib.sha256,
    ).hexdigest()

    return signature