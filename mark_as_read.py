import pickle
import os
from google.auth.transport.requests import Request
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

SCOPES = ['https://mail.google.com/']

def authenticate():
    creds = None
    if os.path.exists('token.pickle'):
        with open('token.pickle', 'rb') as token:
            creds = pickle.load(token)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file('credentials.json', SCOPES)
            creds = flow.run_local_server(port=0)
        with open('token.pickle', 'wb') as token:
            pickle.dump(creds, token)
    return build('gmail', 'v1', credentials=creds)

def mark_all_as_read(service):
    print("Fetching unread emails...")
    total = 0

    while True:
        result = service.users().messages().list(
            userId='me',
            q='is:unread',
            maxResults=500
        ).execute()

        messages = result.get('messages', [])
        if not messages:
            break

        ids = [m['id'] for m in messages]

        service.users().messages().batchModify(
            userId='me',
            body={
                'ids': ids,
                'removeLabelIds': ['UNREAD']
            }
        ).execute()

        total += len(ids)
        print(f"{total} emails marked as read...")

    print(f"\n✅ Done! {total} emails marked as read.")

if __name__ == '__main__':
    service = authenticate()
    mark_all_as_read(service)