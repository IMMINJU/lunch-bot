"""
점심 메뉴 봇 설정
"""

import os
from dotenv import load_dotenv

load_dotenv()

# 네이버 지도 URL
NAVER_PLACE_URL = "https://map.naver.com/p/entry/place/1125744770?placePath=/feed"

# Google Chat 웹훅
GCHAT_WEBHOOK_URL = os.environ.get("GCHAT_WEBHOOK_URL", "")

# ImgBB API
IMGBB_API_KEY = os.environ.get("IMGBB_API_KEY", "")

# 메뉴 JSON 저장 경로
MENU_JSON_PATH = os.path.join(os.path.dirname(__file__), "menu.json")

# 2027년 평일 공휴일 (YYYY-MM-DD 형식)
HOLIDAYS = [
    "2027-01-01",  # 신정
    "2027-02-08",  # 설날 연휴
    "2027-02-09",  # 대체공휴일 (설날)
    "2027-03-01",  # 삼일절
    "2027-05-03",  # 대체공휴일 (노동절)
    "2027-05-05",  # 어린이날
    "2027-05-13",  # 부처님오신날
    "2027-07-19",  # 대체공휴일 (제헌절)
    "2027-08-16",  # 대체공휴일 (광복절)
    "2027-09-14",  # 추석 연휴
    "2027-09-15",  # 추석
    "2027-09-16",  # 추석 연휴
    "2027-10-04",  # 대체공휴일 (개천절)
    "2027-10-11",  # 대체공휴일 (한글날)
    "2027-12-27",  # 대체공휴일 (크리스마스)
]
