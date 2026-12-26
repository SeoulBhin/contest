"""개발자용 공모전만 남기고, 카테고리와 태그를 다시 정한다."""

import re

# 영문 약어는 앞뒤에 다른 영문자가 없을 때만 센다("with" 안의 "it" 방지)
_AI = r"(?<![a-z])(?:ai|llm|gpt)(?![a-z])|인공지능|머신러닝|딥러닝|machine learning"
_WEB = r"웹\s?(?:서비스|사이트|앱|개발|프로그래밍|접근성|표준)|(?<![가-힣])앱(?![가-힣]*범)|모바일|프론트엔드|백엔드|(?<![a-z])(?:web|app)s?(?![a-z])"

# 위에서부터 먼저 맞는 것을 쓴다
CATEGORY_RULES = [
    ("algorithm", r"알고리즘|코딩\s?테스트|코딩|프로그래밍|정보올림피아드"),
    ("hackathon", r"해커톤|hackathon|메이커톤|makeathon"),
    ("security", r"보안|해킹|(?<![a-z])(?:ctf|security)(?![a-z])"),
    ("game", r"게임\s?(?:개발|제작|잼|프로그래밍)|유니티|언리얼|game\s?(?:jam|dev)"),
    ("data", r"데이터|(?<![a-z])data(?![a-z])"),
    ("iot", r"사물인터넷|임베디드|로봇|드론|자율주행|(?<![a-z])iot(?![a-z])"),
    ("ai_ml", _AI),
    ("web_mobile", _WEB),
    ("sw_general", r"소프트웨어|(?<!지역)(?<!도시)(?<!경제)개발(?!도상|협력|제한|구역)|오픈소스|클라우드|블록체인|메타버스|개발자|(?<![a-z])(?:sw|ict|it)(?![a-z])"),
]

# 이 말이 있으면 창작·홍보 공모전 문구가 섞여 있어도 개발 공모전으로 본다
STRONG = re.compile(
    r"해커톤|hackathon|메이커톤|코딩|프로그래밍|알고리즘|소프트웨어|개발|오픈소스|모델|데이터\s?분석|(?<![a-z])(?:sw|ctf)(?![a-z])"
)

# 결과물이 영상·글·디자인이거나 개발과 상관없는 것
NOT_DEV = re.compile(
    r"창작|등단|영상|영화|숏폼|쇼츠|광고|사진|웹툰|웹소설|소설|시나리오|수필|에세이|독후감|글짓기|작곡|음악|노래|가요|"
    r"그림|미술|일러스트|디자인|포스터|캐릭터|슬로건|네이밍|말하기|스피치|모의재판|수기|체험단|서포터즈|기자단|"
    r"홍보대사|크리에이터|입주기업|자격증|교육생|수강생"
)

TAG_RULES = [
    ("AI", _AI), ("데이터", r"데이터"), ("보안", r"보안|해킹"), ("해커톤", r"해커톤|hackathon"),
    ("알고리즘", r"알고리즘"), ("코딩", r"코딩|프로그래밍"), ("게임", r"게임"), ("로봇", r"로봇"),
    ("오픈소스", r"오픈소스"), ("클라우드", r"클라우드"), ("블록체인", r"블록체인"),
    ("SW", r"소프트웨어|(?<![a-z])sw(?![a-z])"), ("IoT", r"사물인터넷|(?<![a-z])iot(?![a-z])"),
]


def categorize(title: str) -> str:
    text = title.lower()
    for category, pattern in CATEGORY_RULES:
        if re.search(pattern, text):
            return category
    return "other"


def extract_tags(title: str) -> list[str]:
    text = title.lower()
    return [tag for tag, pattern in TAG_RULES if re.search(pattern, text)][:5]


def is_dev_contest(contest: dict) -> bool:
    if contest.get("source") == "dacon":  # 데이터 분석 대회만 올라오는 곳
        return True
    text = contest.get("title", "").lower()
    if categorize(text) == "other":
        return False
    return bool(STRONG.search(text)) or not NOT_DEV.search(text)


def refine(contests: list[dict]) -> list[dict]:
    kept = []
    for c in contests:
        if not is_dev_contest(c):
            continue
        if c.get("source") != "dacon":
            c["category"] = categorize(c["title"])
            c["tags"] = extract_tags(c["title"])
        c["organizer"] = fix_keyboard(c.get("organizer") or "")
        kept.append(c)
    return kept


# 한글을 영문 자판 상태로 친 이름("rydbrqn" = 교육부)을 되돌린다
_KEYS = dict(zip("rRseEfaqQtTdwWczxvgkoiOjpuPhynbml", "ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎㅏㅐㅑㅒㅓㅔㅕㅖㅗㅛㅜㅠㅡㅣ"))
_CHO = "ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ"
_JUNG = "ㅏㅐㅑㅒㅓㅔㅕㅖㅗㅘㅙㅚㅛㅜㅝㅞㅟㅠㅡㅢㅣ"
_JONG = " ㄱㄲㄳㄴㄵㄶㄷㄹㄺㄻㄼㄽㄾㄿㅀㅁㅂㅄㅅㅆㅇㅈㅊㅋㅌㅍㅎ"
_VOWEL2 = {"ㅗㅏ": "ㅘ", "ㅗㅐ": "ㅙ", "ㅗㅣ": "ㅚ", "ㅜㅓ": "ㅝ", "ㅜㅔ": "ㅞ", "ㅜㅣ": "ㅟ", "ㅡㅣ": "ㅢ"}
_FINAL2 = {"ㄱㅅ": "ㄳ", "ㄴㅈ": "ㄵ", "ㄴㅎ": "ㄶ", "ㄹㄱ": "ㄺ", "ㄹㅁ": "ㄻ", "ㄹㅂ": "ㄼ", "ㄹㅅ": "ㄽ",
           "ㄹㅌ": "ㄾ", "ㄹㅍ": "ㄿ", "ㄹㅎ": "ㅀ", "ㅂㅅ": "ㅄ"}


def _to_hangul(word: str) -> str | None:
    """낱말 전체가 온전한 글자로 풀릴 때만 돌려준다."""
    jamo = [_KEYS.get(ch) for ch in word]
    if None in jamo:
        return None
    out, i, n = "", 0, len(jamo)
    while i < n:
        if jamo[i] not in _CHO or i + 1 >= n or jamo[i + 1] not in _JUNG:
            return None
        cho, jung = jamo[i], jamo[i + 1]
        i += 2
        if i < n and jung + jamo[i] in _VOWEL2:
            jung = _VOWEL2[jung + jamo[i]]
            i += 1
        finals = []
        while i < n and jamo[i] not in _JUNG and len(finals) < 3:
            finals.append(jamo[i])
            i += 1
        if i < n and jamo[i] in _JUNG:  # 마지막 자음은 다음 글자의 첫소리
            if not finals:
                return None
            finals.pop()
            i -= 1
        jong = "".join(finals)
        jong = _FINAL2.get(jong, jong) or " "
        if jong not in _JONG:
            return None
        out += chr(0xAC00 + (_CHO.index(cho) * 21 + _JUNG.index(jung)) * 28 + _JONG.index(jong))
    return out


def fix_keyboard(name: str) -> str:
    words = re.findall(r"[A-Za-z]+", name)
    if not words or re.search(r"[가-힣]", name):
        return name
    fixed = {w: _to_hangul(w) for w in words}
    # 진짜 영문 이름을 건드리지 않게, 모든 낱말이 풀리고 4글자 이상일 때만
    if None in fixed.values() or sum(map(len, fixed.values())) < 4:
        return name
    return re.sub(r"[A-Za-z]+", lambda m: fixed[m.group()], name)
