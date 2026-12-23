import sqlite3
import sys
from datetime import date
from pathlib import Path

# 型ヒントの宣言
from typing import Final

# 区切線
BORDER_LINE: Final[str] = "=" * 30

# ======================================
# パス定義
db_path = Path.cwd() / "db.sqlite"
conn = sqlite3.connect(db_path, isolation_level=None)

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


# ======================================
# クラス定義
class Today:
    today_obj = date.today()
    # プログラム実行日 YYYY/MM/DD
    date_01 = today_obj.strftime("%Y/%m/%d")

    @staticmethod
    def today_info():
        print(f"用語検索日:{Today.date_01}")


# ========================================
# クラス定義
class AddList:
    def __init__(self):
        self.new_list = []

    # 用語の検索とリスト生成
    def get_search_list(self):
        self.new_list.append(f"用語検索日:{Today.date_01}")
        self.new_list.append("検索リスト:Google/Youtube")
        self.new_list.append(BORDER_LINE)

        for row in conn.execute("SELECT * FROM my_words"):
            self.new_list.append(f'"{row[1]}" "{row[2]}"')
            self.new_list.append(f"{row[2]} filetype:pdf")
            self.new_list.append(BORDER_LINE)
            self.new_list.append(f"【初心者向け】{row[2]}")
            self.new_list.append(f"【要約】{row[2]}")
            self.new_list.append(BORDER_LINE)

        self.new_list.append("情報整理・補足事項:")
        self.new_list.append("URL:")

        return self.new_list


# ========================================
# 用語登録
def db_insert(word_list):
    try:
        i = 0
        for i, word in enumerate(word_list):
            conn.execute("INSERT INTO my_words VALUES (?,?,?,?)", word)
            print(f"{i + 1}. 用語登録完了")

        # 例外処理
    except sqlite3.IntegrityError:
        pass


# ========================================
def get_save_obj():
    # インスタンス生成
    list_01 = AddList()

    search_list = list_01.get_search_list()

    save_obj = "\n".join(search_list)

    return save_obj


# ========================================
# 保存処理
def write_file(save_obj, new_dir):
    with open(new_dir / "search.txt", "w", encoding="utf-8") as file:
        file.write(save_obj)


# ========================================
# 機能の集約
def main():
    # 静的メソッド
    Today.today_info()

    # 用語登録
    db_insert(
        word_list=[
            ("2026-11-29", "artificial intelligence", "人工知能", "インターネット"),
            ("2026-11-29", "mindfulness", "マインドフルネス", "ビジネス書"),
            ("2026-11-29", "-", "ペンフィールド情調オルガン", "小説"),
        ]
    )

    # リスト生成
    save_obj = get_save_obj()

    # 出力先のディレクトリ作成
    new_dir = Path(__file__).parent / "search_file"
    new_dir.mkdir(exist_ok=True)
    write_file(save_obj, new_dir)

    for row in conn.execute("SELECT * FROM my_words"):
        print(f"用語:{row[1]} | {row[2]}")

    conn.close()
    sys.exit(f"{BORDER_LINE}\nデータベース接続終了\n{BORDER_LINE}")


# ========================================
# プログラム実行
main()

# ========================================
# データベース実装目的
"""
1.ブラウザや動画サイトから正確な検索結果を得たい.
2.用語を参照しながら文脈に合った正確な文章を書きたい.
3.関心のある書籍・解説動画の用語も整理したい.
"""
