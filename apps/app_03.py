import re
import sys

# 型ヒントの宣言
from typing import Final

import pyperclip

# ======================================
# 区切線
BORDER_LINE: Final[str] = "***{0}***"


# ======================================
# クラス定義
class Paste:
    # 初期化
    def __init__(self):
        self.paste_obj = pyperclip.paste()

    # オブジェクト取得
    def get_paste_obj(self):
        self.search_obj = pyperclip.paste()
        if self.search_obj == "":
            sys.exit("<テキスト選択が必要です プログラムを終了します")

    # オブジェクトの正規表現検索
    def get_match_obj(self):

        # 正規表現
        pattern_obj = re.compile(
            r"""
            [a-zA-Z]+ # 1文字以上の英文字
            """,
            re.VERBOSE,
        )

        self.match_obj = pattern_obj.findall(self.search_obj)
        if not self.match_obj:
            print("検索該当なし.")

    # 重複削除とソート実施
    def get_set_obj(self):
        self.set_obj = set(self.match_obj)
        # A-Z順にソート
        self.sort_obj = sorted(self.set_obj)

    # クリップボード貼付処理
    def get_copy_obj(self, name="<キーワード一覧>:"):
        # 文字型変換
        self.copy_obj_01 = name + "\n" + " / ".join(self.sort_obj)
        pyperclip.copy(self.copy_obj_01)
        print(BORDER_LINE.format("<IT用語 貼付可能 重複削除済>"))
        print(self.copy_obj_01)


# ========================================
# 機能の集約
def main():
    p1 = Paste()
    p1.get_paste_obj()
    p1.get_match_obj()
    p1.get_set_obj()
    p1.get_copy_obj(name="<キーワード一覧>:")


# ========================================
# プログラム実行
main()

# ======================================
# テキストサンプル-1
# ======================================

"""
･API：ソフトウェア同士が機能やデータをやり取りする仕組み。
･HTTP：Webブラウザとサーバー間で通信するためのプロトコル。
･HTTPS：HTTP通信をTLSによって暗号化する仕組み。
･DNS：ドメイン名をIPアドレスなどの情報に対応付ける仕組み。
･IPアドレス：ネットワーク上の機器を識別するためのアドレス。
･SQL：データベースのデータを検索・追加・更新・削除するための言語。
･DBMS：データベースを管理・操作するためのソフトウェア。
･Git：ソースコードなどの変更履歴を管理する分散型バージョン管理システム。
･Docker：アプリケーションをコンテナとして実行・管理するための技術。
･Flask：PythonでWebアプリケーションを構築するための軽量フレームワーク。
"""
