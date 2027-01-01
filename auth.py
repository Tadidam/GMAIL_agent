import os, datetime

from google_auth_oauthlib.flow import InstalledAppFlow
from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
from google.auth.credentials import TokenState

PATH = "./credentials.json"
PERMISSIONS = ["https://www.googleapis.com/auth/gmail.readonly"]

def create_flow() -> InstalledAppFlow:
    return InstalledAppFlow.from_client_secrets_file(PATH, PERMISSIONS)    # type: ignore

def authenticate() -> Credentials:
    flow = create_flow()
    credentials = flow.run_local_server(port=0)
    return credentials

def save_credentials(credentials: Credentials) -> None:
    with open("./token.json", "w") as f:
        f.write(credentials.to_json())

def load_credentials() -> Credentials | None:
    if not os.path.exists("./token.json"):
        return None
    return Credentials.from_authorized_user_file("token.json")

def get_credentials() -> Credentials:
    credentials = load_credentials()

    if credentials and credentials.token_state == TokenState.FRESH:
        return credentials
    if credentials and credentials.refresh_token:
        credentials.refresh(Request())
    else:
        credentials = authenticate()

    save_credentials(credentials)
    return credentials
