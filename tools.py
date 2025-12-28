import requests
import json
from bs4 import BeautifulSoup
from dotenv import load_dotenv
import os

load_dotenv()
SERPER_API_KEY = os.getenv("SERPER_API_KEY")

def google_web_search(query: str) -> str:
    """Google Custom Search API를 사용하여 웹 검색을 수행하고 결과를 반환"""
    print(f"   - 웹 검색을 수행합니다: 키워드 : {query}")
    url = "https://serper.dev/search"
    payload = { "q": query , "gl": "kr", "hl": "ko" }
    headers = {
        "X-API-KEY": SERPER_API_KEY,
        "Content-Type": "application/json"
    }

    try:
        response = requests.post(url,headers=headers, data=payload, timeout=10)
        response.raise_for_status()
        results = response.json()

        if "organic" not in results or not results["organic"]:
            return "검색 결과가 없습니다."
        
        summary = []
        for i,item in enumerate(results["organic"][:4]):
            title = item.get("title", "제목 없음")
            link = item.get("link", "링크 없음")
            snippet = item.get("snippet", "내용 없음")
            summary.append(f"{i}. {title}\n{snippet}\n링크: {link}\n")

        return "\n".join(summary)
    except requests.exceptions.RequestException as e:
        print(f"웹 검색 중 오류 발생: {e}")
        return "검색 중 오류가 발생했습니다."

def read_weppage(url: str) -> str:
    """ URL을 입력받아 해당 웹 페이지 주요 텍스트 추출 """
    print(f" -> 도구 실행 : 웹페이지 읽기 (URL : {url[:50]}...)")
    try:
        response = requests.get(url,headers={"User-Agent": "Mozilla/5.0"}, timeout=45)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'lxml')

        for tag in soup(['script', 'style', 'header', 'footer', 'nav', 'aside', 'form']):
            tag.decompose()

        text = soup.get_text(serarator='\n',strip=True)
        if not text:
            return "웹페이지에서 추출한 텍스트가 없습니다."
        
        return text[:4000]  # LLM에게 전달 텍스트 최대 4000자까지만 반환
    except requests.exceptions.RequestException as e:
        return f"웹페이지를 읽는 중 오류가 발생했습니다 : {e}"
    


