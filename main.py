import socket

# 사용자로부터 웹사이트 입력받기
website = input("웹사이트 주소를 입력하세요 (예: www.naver.com): ").strip()

try:
    # 도메인을 IP로 변환 시도 (존재하지 않으면 socket.gaierror 발생)
    ip = socket.gethostbyname(website)
    print(1)  # 존재하는 도메인
except socket.gaierror:
    print(0)  # 존재하지 않는 도메인
