# Integration Notes

- **Browser Automation:** Uses `undetected_chromedriver` to bypass JS-challenges. User-data-dirs are preserved to maintain session cookies.
- **Identity Management:** `imap_receiver.py` connects to mailboxes via IMAP to extract verification links/codes, enabling fully autonomous account warm-up.
- **Database:** `pymysql` handles connections to the central queue.