import sys
from pathlib import Path

# 型ヒントの宣言
from typing import Final

# ======================================

"""
<実行コマンド>
python3 app_02.py sample.txt
<詳細>
引数-2:読込先
"""

# 区切線
BORDER_LINE: Final[str] = "=" * 30


# ======================================
# クラス定義
class Info:
    # ファイルパス 取得
    @staticmethod
    def file_path(info="コマンドライン引数を設定してください."):
        if sys.argv[1] == "sample.txt":
            file_path = Path(__file__).parent / sys.argv[1]
        else:
            sys.exit(f"{info} プログラムを終了します")

        return file_path

    # ファイル情報取得 ファイル情報 行数・1行あたりの文字数
    @staticmethod
    def file_info(info="行数・1行あたりの文字数"):
        with open(Info.file_path(), mode="r", encoding="utf-8") as file:
            for i, line in enumerate(file):
                line = line.rstrip("\n")
                print(f"{i + 1}.({len(line)}文字)\n{line}")
        print(f"{BORDER_LINE}\n{info} <表示完了>\n{BORDER_LINE}")


# ======================================
# クラス定義
class Text:
    def __init__(self):
        self.new_list = []

    # ファイル取得
    def read_file(info="<ファイルが存在しません>"):
        try:
            # 静的メソッド
            with open(Info.file_path(), mode="r", encoding="utf-8") as file:
                read_obj = file.read()

                # 空行削除
                if read_obj.endswith("\n"):
                    read_obj = read_obj.rstrip("\n")

        # 例外処理 読込ファイル検証
        except FileNotFoundError:
            sys.exit(f"{info}プログラムを終了します.")

        return read_obj

    # 記号追加処理
    def get_new_list(self, list_obj, name="<整形処理>"):
        for i, obj in enumerate(list_obj):
            lines = obj.replace("：", ":").replace("。", ".")
            self.new_list.append(lines)
            print(f"{i + 1}. {name} 完了")

        save_obj = "\n".join(self.new_list)

        return save_obj


# オブジェクトのlist型変換
def get_list_obj(read_obj):
    list_obj = read_obj.split("\n")

    return list_obj


# ファイル出力
def write_file(new_dir, save_obj, info="<ファイル出力処理>"):
    with open(new_dir / "output.txt", mode="w", encoding="utf-8") as file:
        file.write(save_obj)
        print(f"{info} <完了>")


# ========================================
# プログラム実行結果
def get_save_obj():
    text_01 = Text()
    list_obj = get_list_obj(text_01.read_file())
    save_obj = text_01.get_new_list(list_obj)

    return save_obj


# ========================================
# 機能の集約
def main():
    # ファイル情報 行数・1行あたりの文字数
    Info.file_info()

    # 出力先のディレクトリ作成
    new_dir = Info.file_path().parent / "output"
    new_dir.mkdir(exist_ok=True)

    write_file(
        new_dir,
        save_obj=get_save_obj(),
    )


# ========================================
# プログラム実行
main()
