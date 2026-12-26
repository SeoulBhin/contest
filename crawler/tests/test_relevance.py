import unittest

from crawler.utils.date_parser import fix_year
from crawler.utils.relevance import categorize, extract_tags, fix_keyboard, is_dev_contest


def ok(title, source="wevity"):
    return is_dev_contest({"title": title, "source": source})


class Relevance(unittest.TestCase):
    def test_dev_contests_stay(self):
        for t in ["NEXT PRODUCT : 피지컬 AI 메이커톤", "AI 온이음 DREAM 챌린지 - AI 경진대회",
                  "제3회 컴투스 글로벌 게임개발 공모전", "한국인공지능올림피아드 (KOAI) 2027",
                  "공공데이터 활용 아이디어 공모전", "제10회 SW 개발보안 경진대회", "AI 영상 분석 모델 개발 경진대회"]:
            self.assertTrue(ok(t), t)

    def test_others_go(self):
        for t in ["2026년 12월 KESEL 다 함께 Christmas 영어 말하기 대회 with Compass Publishing",
                  "학산문화사 제4회 장르불문 웹툰 공모전", "GoodNovel 시리즈 웹소설 공모전",
                  "나는 이렇게 공부했다! 회계·세법 비밀 노트 공모전", "감성사운드 AI 작곡 콘테스트",
                  "대성 AI영상광고 공모전", "7th Da-Ho Award Asian International Short Film Competition"]:
            self.assertFalse(ok(t), t)

    def test_dacon_always_stays(self):
        self.assertTrue(ok("월간 데이콘", "dacon"))

    def test_category_and_tags(self):
        self.assertEqual(categorize("제3회 컴투스 글로벌 게임개발 공모전"), "game")
        self.assertEqual(categorize("AI 온이음 DREAM 챌린지"), "ai_ml")
        self.assertEqual(categorize("장르불문 웹툰 공모전"), "other")
        self.assertEqual(extract_tags("대회 with friends"), [])

    def test_year(self):
        t = "2026-12-27"
        self.assertEqual(fix_year("2026-12-11", "2026-01-07", True, t), ("2026-12-11", "2027-01-07"))
        self.assertEqual(fix_year("2026-01-01", "2026-08-14", True, t), ("2027-01-01", "2027-08-14"))
        self.assertEqual(fix_year("2026-11-24", "2026-12-31", True, t), ("2026-11-24", "2026-12-31"))
        self.assertEqual(fix_year("2026-12-01", "2026-12-24", False, t), ("2026-12-01", "2026-12-24"))

    def test_keyboard(self):
        self.assertEqual(fix_keyboard("rydbrqn. qntksrhkddurtl, gksrnrdusrnwoeks dhl"), "교육부. 부산광역시, 한국연구재단 외")
        for same in ["Da-Ho Construction Co., Ltd.", "google", "NAVER", "교육부, 한국장학재단", "", "GIA"]:
            self.assertEqual(fix_keyboard(same), same)


if __name__ == "__main__":
    unittest.main()
