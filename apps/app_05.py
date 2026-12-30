import datetime
import sqlite3
import sys
from pathlib import Path

# 型ヒントの宣言
from typing import Final

# ======================================
# 区切線
BORDER_LINE: Final[str] = "***{0}***"

# 当日
TODAY: Final[str] = datetime.datetime.now().strftime("%Y/%m/%d")

# ファイルパス
FILE_PATH = Path(__file__).parent / "db.sqlite"

# 出力先パス
OUT_FOLDER = Path(__file__).parent / "search_file"

# 'sqlite3.Connection' 取得
conn = sqlite3.connect(FILE_PATH, isolation_level=None)

# テーブル定義
conn.execute(
    """
    CREATE TABLE IF NOT EXISTS my_words (
        date TEXT,
        name TEXT NOT NULL UNIQUE,
        jp TEXT,
        info TEXT
    ) STRICT;
    """
)

# 追加したい用語リスト
word_list = [
    ("2026-11-29", "artificial intelligence", "人工知能", "インターネット"),
    ("2026-11-29", "mindfulness", "マインドフルネス", "ビジネス書"),
    ("2026-11-29", "-", "ペンフィールド情調オルガン", "小説"),
]


# ======================================
# クラス定義
class Search_File:
    # 初期化
    def __init__(self):
        OUT_FOLDER.mkdir(exist_ok=True)
        print(BORDER_LINE.format("<フォルダ作成完了>"))
        self.new_list = []

    # 用語検索リスト生成
    @property
    def get_search_list(self):
        self.new_list.append(f"検索日 {TODAY}  検索参照リスト")
        for row in conn.execute("SELECT * FROM my_words"):
            self.new_list.append(f'"{row[1]}" "{row[2]}"')
            self.new_list.append(f"{row[2]} filetype:pdf")
            self.new_list.append("===============")
            self.new_list.append(f"【初心者向け】{row[2]}")
            self.new_list.append(f"【要約】{row[2]}")
            self.new_list.append("===============")
        self.new_list.append("***情報整理・補足事項(URL)***")

        return self.new_list


# ========================================
# 登録用語参照・検索リスト作成・保存処理
def get_save_obj():
    # インスタンス生成
    s1 = Search_File()

    with open(OUT_FOLDER.joinpath("search.txt"), "w", encoding="utf-8") as file:
        file.write("\n".join(s1.get_search_list))


# ========================================
# 機能の集約
def main():
    # 用語登録
    try:
        for word in word_list:
            conn.execute("INSERT INTO my_words VALUES (?,?,?,?)", word)

    # 例外処理
    except sqlite3.IntegrityError:
        pass

    print(BORDER_LINE.format("用語登録完了"))

    get_save_obj()
    conn.close()
    print(BORDER_LINE.format("データベース接続終了"))
    sys.exit()


# ========================================
# プログラム実行
main()
