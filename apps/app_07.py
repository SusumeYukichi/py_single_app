import datetime
import sys
import time
from datetime import date

# 型ヒントの宣言
from typing import Final

# 投稿記事表示回数を想定
IMPRESSION: Final[str] = "<インプレッション>"
# 投稿記事クリック数を想定
PAGE_VIEW: Final[str] = "<ページビュー>"
# 区切線
BORDER_LINE: Final[str] = "***{0}***"


# ======================================
# クラス定義
class Date:
    @staticmethod
    def info():
        TODAY = date.today()
        PREVIOUS = datetime.datetime.now() - datetime.timedelta(days=1)
        print(f"(当日):{TODAY.strftime('%Y/%m/%d')}")
        print(f"(昨日):{PREVIOUS.strftime('%Y/%m/%d')}")


# ======================================
# クラス定義
class Index:
    # 初期化
    def __init__(self, name):
        self.name = name

    # 名前を取得するメソッド
    def get_name(self):
        return self.name

    def set_index(self):
        while True:
            try:
                input_obj = input(">")
            # 例外処理
            except KeyboardInterrupt:
                sys.exit("プログラムを終了します")

            if input_obj.isdecimal():
                self.input_obj = int(input_obj)
                break
            else:
                print("再入力してください. 整数以外が入力されました.")
            continue

    def get_index(self):
        return self.input_obj


# インスタンス生成
index_01 = Index(IMPRESSION)
index_02 = Index(IMPRESSION)


# 実行日・昨日の表示
Date.info()
print(f"|当日値|の{index_01.get_name()}を整数入力してください")
index_01.set_index()
print(f"|昨日値|の{index_02.get_name()}を整数入力してください")
# 3秒待つ
time.sleep(3)
index_02.set_index()


# ======================================
# クラス定義
class Subtract:
    # 初期化
    def __init__(self, x):
        self.x = x

    # 引き算
    def __sub__(self, other):

        obj = self.x - other.x

        return Subtract(obj)

    # 文字列調整
    def __str__(self):
        return f"{self.x}"


# インスタンス生成
x1 = Subtract(index_01.get_index())
x2 = Subtract(index_02.get_index())

# 当日-前日
print(BORDER_LINE.format("<差分値 当日-前日> 集計"))
subtract = x1 - x2
print(f"差分値: {subtract} 回")


# ======================================
# クラス定義
class Ratio:
    # 初期化
    def __init__(self, x):
        self.x = x

    # 実数を返す
    def __truediv__(self, other):

        obj = self.x / other.x

        return Ratio(obj)

    # 文字列調整
    def __str__(self):
        return f"{self.x}"


# インスタンス生成
x1 = Ratio(index_01.get_index())
x2 = Ratio(index_02.get_index())


try:
    # 当日/前日
    print(BORDER_LINE.format("<前日比 当日/前日> 集計"))

    ratio_obj = x1 / x2
    print(f"前日比: {ratio_obj} 倍")

# 例外処理 <ゼロ除算>
except ZeroDivisionError:
    pass

print(BORDER_LINE.format("<指標集計完了>"))


# ========================================
# 指標結果の分析に関するコード
# ========================================
# クラス定義
class Analysis:
    word = [
        "プラス:倍増・増加・微増",
        "変化なし:同値・横ばい",
        "マイナス: 減少・半減・急落",
        "記事要素:見出し・サムネイル・#タグ・人気・急上昇などの集計アルゴリズム",
        "投稿タイミング:投稿日・投稿時間・投稿頻度",
        "倍増したのは人気・急上昇などの集計アルゴリズムが考えられる.",
    ]

    def __getitem__(self, key):
        w = int(key)
        return self.word[w]

    def set_analysis(self, msg):
        try:
            print(f"{msg}\n記載例:{Analysis.word[-1]}")
            self.result = input(">")

        # 例外処理
        except KeyboardInterrupt:
            sys.exit("入力をやり直してください.プログラムを終了します")

    def get_analysis(self):
        print(BORDER_LINE.format("<主な要因>"))
        print(self.result)


# ======================================
# 用語分析機能
def index_analysis():
    # インスタンス生成
    a = Analysis()
    # 用語リスト取得
    print(f"***<用語リスト>***\n{a[0]}\n{a[1]}\n{a[2]}\n{a[3]}\n{a[4]}\n")
    a.set_analysis(msg="要因について記載できます")
    a.get_analysis()


# 機能の集約
def main():
    index_analysis()
    time.sleep(3)
    print(BORDER_LINE.format("<集計・分析 すべて完了>"))


# ========================================
# プログラム実行
main()
