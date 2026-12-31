import sys
import time
from typing import Final

# 区切線
BORDER_LINE: Final[str] = "***{0}***"

# 投稿記事表示回数を想定
IMPRESSION: Final[str] = "<インプレッション>"

# 投稿記事クリック数を想定
PAGE_VIEW: Final[str] = "<ページビュー>"


class Index:
    def __init__(self, name):
        self.name = name

    @property
    def get_index(self):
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

        return self.input_obj


class Subtract:
    def __init__(self, x):
        self.x = x

    def __sub__(self, other):

        obj = self.x - other.x

        return Subtract(obj)

    def __str__(self):
        return f"{self.x}"


class Ratio:
    def __init__(self, x):
        self.x = x

    def __truediv__(self, other):

        obj = self.x / other.x

        return Ratio(obj)

    def __str__(self):
        return f"{self.x}"


class Analysis:
    word = [
        "プラス:倍増・増加・微増",
        "変化なし:同値・横ばい",
        "マイナス: 減少・半減・急落",
        "記事要素:見出し・サムネイル・#タグ・人気・急上昇などの集計アルゴリズム",
        "投稿タイミング:投稿日・投稿時間・投稿頻度",
    ]

    def __getitem__(self, key):
        w = int(key)
        return self.word[w]

    def get_analysis(self, fmt):
        try:
            print(fmt.format("増加", "人気・急上昇タグの表示が続いたこと"))
            self.result = input(">")
            print(BORDER_LINE.format("<主な要因>"))
            print(self.result)

        # 例外処理
        except KeyboardInterrupt:
            sys.exit("入力をやり直してください.プログラムを終了します")


# インスタンス生成
i1 = Index(IMPRESSION)
i2 = Index(IMPRESSION)
a = Analysis()


# 差分値集計
def get_subtract():
    print(BORDER_LINE.format("<差分値 当日-前日> 集計"))
    print(f"{i1.name} |当日値| 整数入力してください")
    x1 = Subtract(i1.set_index)
    print(f"{i2.name} |昨日値| 整数入力してください")
    x2 = Subtract(i2.set_index)
    subtract = x1 - x2
    print(f"差分値: {subtract} 回")


# 当日/前日
def get_ratio():
    print(BORDER_LINE.format("<前日比 当日/前日> 集計"))
    print(f"{i1.name} |当日値| 整数入力してください")
    x1 = Ratio(i1.get_index)
    print(f"{i2.name} |昨日値| 整数入力してください")
    x2 = Ratio(i2.get_index)

    try:
        ratio_obj = x1 / x2
        print(f"前日比: {ratio_obj} 倍")

    # 例外処理 <ゼロ除算>
    except ZeroDivisionError:
        pass


def main():
    get_subtract()
    # 3秒待機
    time.sleep(3)
    get_ratio()
    # 3秒待機
    time.sleep(3)
    print(BORDER_LINE.format("<指標集計完了>"))
    print(f"***<用語リスト>***\n{a[0]}\n{a[1]}\n{a[2]}\n{a[3]}\n{a[4]}\n")
    a.get_analysis(fmt="主な {0} 要因 記載例:\n{1}などが考えられる.")
    # 3秒待機
    time.sleep(3)
    print(BORDER_LINE.format("<集計・分析 すべて完了>"))


# プログラム実行
main()
