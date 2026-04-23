import pickle
import os
from google.auth.transport.requests import Request
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

# Full access to Gmail API
SCOPES = ['https://mail.google.com/']

def authenticate():
    creds = None

    # Check if a saved token already exists
    if os.path.exists('token.pickle'):
        with open('token.pickle', 'rb') as token:
            creds = pickle.load(token)

    # If there are no valid credentials, authenticate
    if not creds or not creds.valid:
        # If token is expired, refresh it automatically
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            # Otherwise, start OAuth login flow in browser
            flow = InstalledAppFlow.from_client_secrets_file(
                'credentials.json', SCOPES
            )
            creds = flow.run_local_server(port=0)

        # Save credentials for future use
        with open('token.pickle', 'wb') as token:
            pickle.dump(creds, token)

    # Return Gmail API service instance
    return build('gmail', 'v1', credentials=creds)

def mark_all_as_read(service):
    print("Fetching unread emails...")
    total = 0

    # Loop until there are no unread messages left
    while True:
        result = service.users().messages().list(
            userId='me',          # Refers to authenticated user
            q='is:unread',       # Search query for unread emails
            maxResults=500       # Max per request (API limit)
        ).execute()

        messages = result.get('messages', [])

        # Stop loop if no more unread emails
        if not messages:
            break

        # Extract message IDs
        ids = [m['id'] for m in messages]

        # Mark messages as read by removing 'UNREAD' label
        service.users().messages().batchModify(
            userId='me',
            body={
                'ids': ids,
                'removeLabelIds': ['UNREAD']
            }
        ).execute()

        total += len(ids)
        print(f"{total} emails marked as read...")

    print(f"\nDone! {total} emails marked as read.")

if __name__ == '__main__':
    # Authenticate and create service
    service = authenticate()

    # Execute main function
    mark_all_as_read(service)