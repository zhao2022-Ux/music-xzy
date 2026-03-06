import requests
import json
import os
import sys
from datetime import datetime

API_URL = "https://api.qijieya.cn/meting/?type=playlist&id=17805920605"
TARGET_FILE = "source/json/music.json"

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36 Edg/120.0.0.0",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
    "Accept-Language": "en-US,en;q=0.9,zh-CN;q=0.8,zh;q=0.7",
    "Accept-Encoding": "gzip, deflate, br",
    "Connection": "keep-alive",
    "Upgrade-Insecure-Requests": "1",
    "Cache-Control": "max-age=0",
    "Sec-Fetch-Dest": "document",
    "Sec-Fetch-Mode": "navigate",
    "Sec-Fetch-Site": "none",
    "Sec-Fetch-User": "?1",
    "Sec-Ch-Ua": "\"Not_A Brand\";v=\"8\", \"Chromium\";v=\"120\", \"Microsoft Edge\";v=\"120\"",
    "Sec-Ch-Ua-Mobile": "?0",
    "Sec-Ch-Ua-Platform": "\"Windows\"",
    "Referer": "https://www.google.com/",
    "Origin": "https://www.google.com",
    "DNT": "1",
    "TE": "Trailers",
}

def fetch_playlist():
    print(f"[{datetime.now().isoformat()}] Requesting playlist data...")
    try:
        response = requests.get(API_URL, headers=HEADERS, timeout=15)
        response.raise_for_status()
        data = response.json()
        print(f"Successfully fetched {len(data)} songs.")
        return data
    except requests.exceptions.Timeout:
        print("Error: Request timed out.")
        return None
    except requests.exceptions.HTTPError as e:
        print(f"HTTP error occurred: {e}")
        return None
    except requests.exceptions.RequestException as e:
        print(f"Request failed: {e}")
        return None
    except json.JSONDecodeError as e:
        print(f"Failed to parse JSON response: {e}")
        return None

def write_json_file(data):
    os.makedirs(os.path.dirname(TARGET_FILE), exist_ok=True)
    with open(TARGET_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"Data successfully written to {TARGET_FILE}")

def main():
    print("=== Starting music.json update process ===")
    new_data = fetch_playlist()
    if new_data is None:
        print("Unable to retrieve data from API, exiting.")
        sys.exit(1)

    if os.path.exists(TARGET_FILE):
        try:
            with open(TARGET_FILE, 'r', encoding='utf-8') as f:
                old_data = json.load(f)
            if old_data == new_data:
                print("No changes detected; music.json is already up-to-date.")
                return
        except (json.JSONDecodeError, IOError) as e:
            print(f"Existing file could not be read or parsed ({e}). Will overwrite.")

    write_json_file(new_data)
    print("Update completed successfully.")

if __name__ == "__main__":
    main()