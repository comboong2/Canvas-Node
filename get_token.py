import os.path
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

# 드라이브에 파일을 생성하고 수정할 수 있는 권한 범위
SCOPES = ['https://www.googleapis.com/auth/drive.file']

def main():
    creds = None
    # 이미 생성된 token.json이 있는지 확인합니다.
    if os.path.exists('token.json'):
        creds = Credentials.from_authorized_user_file('token.json', SCOPES)
    
    # 인증 정보가 없거나 유효하지 않으면 로그인을 진행합니다.
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            # 아까 다운로드한 client_secret.json 파일을 읽어옵니다.
            flow = InstalledAppFlow.from_client_secrets_file(
                'client_secret.json', SCOPES)
            # 브라우저를 띄워 로그인을 진행합니다.
            creds = flow.run_local_server(port=0)
        
        # 생성된 인증 정보(열쇠)를 token.json 파일로 저장합니다.
        with open('token.json', 'w') as token:
            token.write(creds.to_json())
            
    print("✅ 인증 성공! 'token.json' 파일이 생성되었습니다.")

if __name__ == '__main__':
    main()