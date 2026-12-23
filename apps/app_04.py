import sys
import webbrowser
from datetime import date

# 型ヒントの宣言
from typing import Final

# 区切線
BORDER_LINE: Final[str] = "=" * 30


# ======================================
# クラス定義
class Info:
    today_date = date.today()
    date_obj = today_date.strftime("%Y/%m/%d")

    @staticmethod
    def date_info():
        # プログラム実行日 YYYY/MM/DD
        print(f"当日:\n{Info.date_obj}")


# 静的メソッド
Info.date_info()


# ======================================
# クラス定義
class Article:
    element = "<記事見出し・本文・URL・#タグ>"
    element_list = (
        "---<記事見出し>---",
        "---<本文>---",
        "---<URL>---",
        "---<#タグ>---",
    )

    msg_01 = "1.投稿日を入力してください. 例:0101"
    msg_02 = "2.終了する場合はEnter入力してください."
    year = "2026"


# ======================================
# インスタンス生成
my_article = Article()


# ========================================
# 記事見出し取得に関するコード
# ========================================
# 投稿日の入力
def get_input_obj():
    try:
        while True:
            print(f"{my_article.msg_01}\n{my_article.msg_02}")
            input_obj = input(">")
            if input_obj == "":
                sys.exit("プログラムを終了します")

            elif len(input_obj) != 4 or not input_obj.isdecimal():
                print("4桁の数値を入力してください")
                continue
            else:
                print("入力成功!")
                break
    # 例外処理
    except KeyboardInterrupt:
        info = "入力をやり直してください. プログラムを終了します"
        sys.exit(info)

    return input_obj


def get_head_obj():
    input_obj = get_input_obj()
    year_obj = my_article.year + input_obj

    # 文字数検証　"YYYYMMDD"
    assert len(year_obj) == 8

    return year_obj


# new_list取得
def get_new_list(*args):

    # リスト内表記
    new_list = [f"[{i}]" for i in args]

    new_obj = " ".join(new_list)

    # 文字検証 [西暦8桁]　半角スペース
    assert new_obj[10] == " "

    # 次の見出しの開始位置検証
    assert new_obj[11] == "["

    # 見出しの末尾検証
    assert new_obj[-1] == "]"

    print(f"{my_article.element_list[0]}\n{new_obj}")


# ========================================
# 本文取得に関するコード
# ========================================


# テンプレートの本文取得 (辞書型)
def get_tmp_content(**kwargs):
    for key, value in kwargs.items():
        print(f"<{key}>:\n{value}")


# ========================================
# 該当URL起動確認に関するコード
# ========================================


# 該当URL起動確認
def get_my_url(**kwargs):
    for key, value in kwargs.items():
        if len(kwargs) >= 1:
            webbrowser.open(value, new=0, autoraise=True)
            print(f"<起動チェック完了> {key}:\n{value}")
        else:
            print("該当のURLがありません.")


# ========================================
# #タグ形式として取得に関するコード
# ========================================


# #タグ形式として取得
def get_tag_list(*args):
    for tag in args:
        tag = f"#{tag}"
        print(tag)


# ========================================


# 機能の集約
def main():
    year_obj = get_head_obj()
    get_new_list(
        year_obj,
        "Python3",
        "アプリ-Number",
    )

    print(f"{my_article.element_list[1]}")

    get_tmp_content(
        結論="[Python3]の[-]を行いました.",
        実施="1.コード整理\n2.機能追加",
        内容="下記がアプリのリポジトリです.\nもし良ければ見ていただけると幸いです.",
        URL="[検証済のURLを記事に埋め込む]",
        今後="効率化や自動化に繋がるアプリが完了出来次第\n順次公開を続けていきます.",
    )

    print(f"{my_article.element_list[2]}")

    get_my_url(
        Py_app="https://github.com/SusumeYukichi/py_single_app",
    )

    print(f"{my_article.element_list[3]}")

    get_tag_list(
        "python3",
        "プログラミング学習記録",
        "Github",
        "自動化ツール",
        "リファクタリング",
    )

    print(f"{BORDER_LINE}\nすべて取得完了 {my_article.element}\n{BORDER_LINE}")


# ========================================
# プログラム実行
main()
