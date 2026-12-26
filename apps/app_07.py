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
# 空のクラス定義
class Empty:
    pass


# 空のインスタンス生成
calc = Empty()
# 無名関数　前日差分　絶対値表示
calc.subtract = lambda a, b: abs(a - b)
# 無名関数　前日比 小数第2位表示
calc.ratio = lambda a, b: round(a / b, 2)


# ======================================
# クラス定義
class DATE:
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


# ========================================
# 1秒待つ
time.sleep(1)
# 実行日・昨日の表示
DATE.info()

# ========================================
# インスタンス生成
index_01 = Index(IMPRESSION)
index_02 = Index(IMPRESSION)

print(BORDER_LINE.format("<差分値 当日-前日> 集計"))
print(f"|当日値|の{index_01.get_name()}を整数入力してください")
index_01.set_index()
print(f"|昨日値|の{index_02.get_name()}を整数入力してください")
index_02.set_index()
# 型ヒント
subtract: int = calc.subtract(index_01.get_index(), index_02.get_index())
# スペースで5文字中央寄せ
print(f"差分値: {subtract:^5} 回")

# ========================================
print(BORDER_LINE.format("<前日比 当日/前日> 集計"))
index_03 = Index(IMPRESSION)
index_04 = Index(IMPRESSION)
print(f"|当日値|の{index_03.get_name()}を整数入力してください")
index_03.set_index()
print(f"|昨日値|の{index_04.get_name()}を整数入力してください")
index_04.set_index()

try:
    ratio_result: float = calc.ratio(index_03.get_index(), index_04.get_index())
    # スペースで5文字中央寄せ
    print(f"前日比: {ratio_result:^5} 倍")


# 例外処理 <ゼロ除算>
except ZeroDivisionError:
    sys.exit("0で割ることは出来ません. プログラムを終了します")

# 3秒待つ
time.sleep(3)


print(BORDER_LINE.format("<指標集計完了>"))


# ========================================
# 指標結果の分析に関するコード
# ========================================
# 分析用語入力
def get_analysis(sample):
    try:
        print("要因について記載できます\n記載例:\n", sample)
        result = input(">")
        print(f"<主な要因>\n{result}")

    # 例外処理
    except KeyboardInterrupt:
        sys.exit("入力をやり直してください.プログラムを終了します")


# 分析用語
def get_my_dict(**kwargs):
    for key, value in kwargs.items():
        print(BORDER_LINE.format(key))
        print(value)


# 関数オブジェクト呼び出し
def get_lib_info(func):
    print(BORDER_LINE.format("<分析用語>"))

    return func(
        プラス="倍増・増加・微増",
        変化なし="同値・横ばい",
        マイナス="減少・半減・急落",
        記事要素="見出し・サムネイル・#タグ・人気・急上昇などの集計アルゴリズム",
        投稿タイミング="投稿日・投稿時間・投稿頻度",
    )


# 機能の集約
def main():

    # 3秒待つ
    time.sleep(3)
    get_lib_info(get_my_dict)

    get_analysis(
        sample="倍増したのは人気・急上昇などの集計アルゴリズムが考えられる.",
    )

    # 3秒待つ
    time.sleep(3)
    print(BORDER_LINE.format("<集計・分析 すべて完了>"))


# ========================================
# プログラム実行
main()
