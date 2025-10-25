from google.oauth2 import service_account
from googleapiclient.discovery import build
import os

CRED_PATH = os.environ.get('GOOGLE_APPLICATION_CREDENTIALS','service-account.json')
creds = service_account.Credentials.from_service_account_file(CRED_PATH,
                                                            scopes=['https://www.googleapis.com/auth/spreadsheets'])
sheets_service = build('sheets', 'v4', credentials=creds)

SPREADSHEET_ID = os.environ.get('SPREADSHEET_ID', 'YOUR_SPREADSHEET_ID')

def append_attendance_rows(site_name, rows):
    range_name = f"{site_name}!A1"
    body = {'values': rows}
    sheets_service.spreadsheets().values().append(
        spreadsheetId=SPREADSHEET_ID,
        range=range_name,
        valueInputOption='RAW',
        insertDataOption='INSERT_ROWS',
        body=body
    ).execute()
