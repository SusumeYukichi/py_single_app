import datetime
import sys
from datetime import date


# ======================================
# クラス定義
class Info:
    @staticmethod
    def date_info():
        # プログラム実行日 YYYY/MM/DD
        today_date = date.today()
        print(f"当日:\n{today_date.strftime('%Y/%m/%d')}")
        # 昨日 YYYY/MM/DD
        previous_date = datetime.datetime.now() - datetime.timedelta(days=1)
        print(f"昨日:\n{previous_date.strftime('%Y/%m/%d')}")


# 静的メソッド
Info.date_info()


# ======================================
# クラス定義
class Index:
    # <指標> <インプレッション> (投稿記事表示回数を想定)
    imp = "<インプレッション>"
    # <指標> <ページビュー> (投稿記事クリック数を想定)
    pag = "<ページビュー>"


# ======================================
# インスタンス生成
# ======================================
index = Index()


# ======================================
# 無名関数
# ======================================

# 前日差分　絶対値表示
subtract = lambda a, b: abs(a - b)
# 前日比 小数第2位表示
ratio = lambda a, b: round(a / b, 2)

# ======================================
# 区切線
line_obj = "=" * 30


# ========================================
# 指標値の入力に関するコード
# ========================================


# 指標値の入力
def get_input_obj(msg="整数"):
    try:
        while True:
            print(f"{index.imp, index.pag} <当日値> {msg}を入力してください")
            today_obj = input(">")
            print(f"{index.imp, index.pag} <前日値> {msg}を入力してください")
            previous_obj = input(">")

            if today_obj.isdecimal and previous_obj.isdecimal():
                today_obj, previous_obj = int(today_obj), int(previous_obj)
                break
            else:
                info = f"再入力してください. {msg}以外が入力されました."
                print(info)
                continue

    # 例外処理
    except KeyboardInterrupt:
        info = "入力をやり直してください."
        sys.exit(f"{info}プログラムを終了します")

    return today_obj, previous_obj


def get_subtract(func):
    today_obj, previous_obj = func()
    result = subtract(today_obj, previous_obj)
    print(f"<前日差分値> {result} 回")


def get_ratio(func):
    try:
        today_obj, previous_obj = func()
        result = ratio(today_obj, previous_obj)
        print(f"<前日比> {result} 倍")

    # 例外処理 <ゼロ除算>
    except ZeroDivisionError:
        info = "0で割ることは出来ません."
        sys.exit(f"{info} プログラムを終了します")


# ========================================
# 指標結果の分析に関するコード
# ========================================


# 分析用語入力
def get_analysis(msg):
    try:
        print(f"{msg}について記載できます.")
        result = input(">")
        print(f"<主な要因>\n{result}")

    # 例外処理
    except KeyboardInterrupt:
        info = "入力をやり直してください."
        sys.exit(f"{info}プログラムを終了します")


# 分析用語
def get_my_dict(**kwargs):
    for key, value in kwargs.items():
        print(f"<{key}>\n{value}")


# 関数オブジェクト呼び出し
def get_lib_info(func):
    print("分析用語")

    return func(
        プラス="倍増・増加・微増",
        変化なし="同値・横ばい",
        マイナス="減少・半減・急落",
        記事要素="見出し・サムネイル・#タグ・人気・急上昇などの集計アルゴリズム",
        投稿タイミング="投稿日・投稿時間・投稿頻度",
    )


# ========================================
# 指標集計の関数集約
def get_index():
    print("<前日差分値> 集計")
    get_subtract(get_input_obj)
    print("<前日比> 集計")
    get_ratio(get_input_obj)


# 機能の集約
def main():
    get_index()
    print(f"{line_obj}\n<指標集計完了>\n{line_obj}")
    get_lib_info(get_my_dict)
    get_analysis(msg=f"{index.imp, index.pag}の要因")
    print(f"{line_obj}\n<集計・分析 すべて完了>\n{line_obj}")


# ========================================
# プログラム実行
main()

# ======================================
# テキストサンプル-1
# ======================================
"""
倍増したのは人気・急上昇などの集計アルゴリズムが考えられる.
急落したのは見出し・サムネイル・#タグのばらつきが考えられる.
"""
