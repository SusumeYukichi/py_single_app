from pathlib import Path

# 型ヒントの宣言
from typing import Final

# ======================================
# 区切線
BORDER_LINE: Final[str] = "***{0}***"

# ファイルパス
FILE_PATH = Path(__file__).parent / "sample.txt"

# 出力先のフォルダ作成
OUT_FOLDER = Path(__file__).parent / "output"


# ======================================
# クラス定義
class File:
    # ファイル情報取得 ファイル情報 行数・1行あたりの文字数
    @staticmethod
    def info():
        try:
            with open(FILE_PATH, mode="r", encoding="utf-8") as f:
                for i, line in enumerate(f):
                    # 末尾に改行がある場合,削除
                    if line.endswith("\n"):
                        line = line.rstrip("\n")
                        print(BORDER_LINE.format("<最終行が空行のため除外実施.>"))
                    print(f"{i + 1}.{line}\n文字数={len(line)}")

        # 例外処理 読込ファイル検証
        except FileNotFoundError:
            print("ファイルが存在しません プログラムを終了します.")

    # ファイル取得
    def read_file(self):
        try:
            with open(FILE_PATH, mode="r", encoding="utf-8") as f:
                self.read_obj = f.read()
                print(BORDER_LINE.format("<ファイル取得完了>"))

        # 例外処理 読込ファイル検証
        except FileNotFoundError:
            print("ファイルが存在しません プログラムを終了します.")

        return self.read_obj


# ======================================
# クラス定義
class Text:
    def __init__(self):
        self.new_list = []

    # list型生成
    def get_list_obj(self, read_obj):
        self.list_obj = read_obj.split("\n")

    # 記号追加処理
    def get_new_list(self, name="<整形処理>"):
        for i, obj in enumerate(self.list_obj):
            lines = obj.replace("：", ":").replace("。", ".")
            self.new_list.append(lines)
            print(f"{i + 1}. {name} 完了")

        self.save_obj = "\n".join(self.new_list)

        # 末尾に改行がある場合,削除
        if self.save_obj.endswith("\n"):
            self.save_obj = self.save_obj.rstrip("\n")
            print(BORDER_LINE.format("<最終行が空行のため除外実施.>"))

    # ファイル出力
    def write_file(self):
        with open(
            OUT_FOLDER.joinpath("output.txt"),
            mode="w",
            encoding="utf-8",
        ) as file:
            file.write(self.save_obj)


# ========================================
# プログラム実行結果
def get_save_obj():
    print(BORDER_LINE.format("<フォルダ作成実施>"))
    OUT_FOLDER.mkdir(exist_ok=True)
    print(BORDER_LINE.format("<行数・1行あたりの文字数 表示開始>"))
    File.info()

    # インスタンス生成
    f1 = File()
    read_obj = f1.read_file()
    t1 = Text()
    t1.get_list_obj(read_obj)
    t1.get_new_list(name="<整形処理>")
    t1.write_file()
    print(BORDER_LINE.format("<ファイル出力処理完了>"))


# ========================================
# 機能の集約
def main():
    get_save_obj()


# ========================================
# プログラム実行
main()
