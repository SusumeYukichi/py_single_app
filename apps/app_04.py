import sys
import webbrowser
from datetime import date

# 型ヒントの宣言
from typing import Final

# 区切線
BORDER_LINE: Final[str] = "***{0}***"


# ======================================
# クラス定義
class Date:
    @staticmethod
    def info():
        TODAY = date.today()
        print(f"(当日):{TODAY.strftime('%Y/%m/%d')}")


# ======================================
# クラス定義
class Article:
    # 初期化
    def __init__(self, year="2026"):
        self.year = year
        self.new_list = []

    # 投稿日の入力
    def get_head_obj(self):
        try:
            while True:
                print(BORDER_LINE.format("投稿日を入力してください. |  例:0101  | "))
                print(BORDER_LINE.format("終了する場合はEnter入力してください."))
                self.input_obj = input(">")
                if self.input_obj == "":
                    sys.exit("プログラムを終了します")
                elif len(self.input_obj) != 4 or not self.input_obj.isdecimal():
                    print("4桁の数値を入力してください")
                    continue
                else:
                    print("入力成功!")
                    self.head_obj = self.year + self.input_obj
                    # 文字数検証　"YYYYMMDD"
                    assert len(self.head_obj) == 8
                    break

        # 例外処理
        except KeyboardInterrupt:
            sys.exit("入力をやり直してください. プログラムを終了します")

        for obj in [self.head_obj, "Python3", "アプリ-Number"]:
            head_obj = f"[{obj}]"
            self.new_list.append(head_obj)

        self.head_obj = " ".join(self.new_list)

        # 空白文字検証 [西暦]
        assert self.head_obj[10] == " "

        print(BORDER_LINE.format("<記事見出し>"))
        print(self.head_obj)

    # テンプレートの本文取得 (辞書型)
    @staticmethod
    def get_tmp_content(**kwargs):
        print(BORDER_LINE.format("<本文>"))
        for key, value in kwargs.items():
            print(f"<{key}>:\n{value}")

    # 該当URL起動確認
    @staticmethod
    def get_my_url(**kwargs):
        print(BORDER_LINE.format("<URL>"))
        for key, value in kwargs.items():
            if len(kwargs) >= 1:
                webbrowser.open(value, new=0, autoraise=True)
                print(BORDER_LINE.format("<起動チェック完了>"))
                print(f"{key}:\n{value}")
            else:
                print("該当のURLがありません.")

    # #タグ形式として取得
    @staticmethod
    def get_tag_list(*args):
        print(BORDER_LINE.format("<#タグ>"))
        for tag in args:
            tag = f"#{tag}"
            print(tag)


# ========================================
# 機能の集約
def main():
    # 実行日の表示
    Date.info()

    a1 = Article(year="2026")
    a1.get_head_obj()

    Article.get_tmp_content(
        結論="[Python3]の[コード整理]を行いました.",
        実施="詳細:クラス再定義 | オブジェクト名称整理",
        内容="もし良ければ見ていただけると幸いです.",
        URL="[検証済のURLを記事に埋め込む]",
        今後="効率化や自動化に繋がるアプリが完了出来次第\n順次公開を続けていきます.",
    )

    Article.get_my_url(
        Py_app="https://github.com/SusumeYukichi/py_single_app",
    )

    Article.get_tag_list(
        "python3",
        "プログラミング学習記録",
        "Github",
        "自動化ツール",
        "リファクタリング",
    )

    print(BORDER_LINE.format("すべて取得完了 <記事見出し・本文・URL・#タグ>"))


# ========================================
# プログラム実行
main()
