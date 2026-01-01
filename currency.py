import requests

API_URL = "https://api.exchangerate-api.com/v4/latest/{}"

def convert(amount, from_cur, to_cur):
    try:
        data = requests.get(API_URL.format(from_cur)).json()
        rate = data["rates"].get(to_cur)
        if not rate:
            return "Invalid currency"
        return amount * rate
    except Exception as e:
        return f"API error: {str(e)}"
