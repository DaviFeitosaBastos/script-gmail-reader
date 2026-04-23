## Requirements

* Python 3.11+
* A Google Cloud project with the [Gmail API](https://console.cloud.google.com/) enabled
* OAuth 2.0 credentials (`credentials.json`) downloaded from Google Cloud Console

## Installation

```bash
# Clone the repository
git clone https://github.com/DaviFeitosaBastos/gmail-mark-as-read.git
cd gmail-mark-as-read

# Create and activate a virtual environment
python -m venv venv

# Linux
source venv/bin/activate
# Windows
venv\Scripts\Activate

# Install dependencies
pip install -r requirements.txt
```

## Usage

```bash
# Linux
python3 mark_as_read.py

# Windows
python mark_as_read.py
```

On the first run, a browser window will open asking you to authorize access to your Gmail account.
After authorizing, the script will start marking all unread emails as read automatically.
Subsequent runs will use the cached token and skip the browser step.

## Dependencies

| Package | Purpose |
|---|---|
| `google-auth` | Google authentication library |
| `google-auth-oauthlib` | OAuth 2.0 flow for installed apps |
| `google-auth-httplib2` | HTTP transport for Google auth |
| `google-api-python-client` | Gmail API client |

## Roadmap

* [ ] Add CLI flag to filter by label (e.g. only mark Inbox as read)
* [ ] Add dry-run mode to preview without making changes
* [ ] Support marking emails as unread

## Notes

* `credentials.json` and `token.pickle` are excluded from version control via `.gitignore` — never commit these files.
* The app runs in test mode. Add your Google account as a test user in the OAuth consent screen on Google Cloud Console.

## Author

[DaviFeitosaBastos](https://github.com/DaviFeitosaBastos)