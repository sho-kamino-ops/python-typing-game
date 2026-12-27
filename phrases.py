#  タイピングの単語を管理

#  単語リストの読み込みを行うモジュール
from pathlib import Path
import  csv 
import  random

#  data フォルダーのパスを取得
DATA_DIR  =  Path(__file__).parent  /  'data'

#  難易度ごとの  CSV  ファイル名の辞書
LEVEL_TO_FILE  =  {
    'easy':  'easy_phrases.csv',
    'normal':  'normal_phrases.csv',
    'hard':   'hard_phrases.csv' ,
}

def  load_phrases(level):

#  不正なLevelが渡された場合はnormalを使う 
    filename  =  LEVEL_TO_FILE.get(level, LEVEL_TO_FILE['normal'])
    path  =  DATA_DIR / filename

    phrases = []

    with path.open('r', encoding='utf-8',newline='') as f:
        reader = csv.reader(f)

        for row in reader:
            if not row:

                # 空行を飛ばす
                continue

            # 2 列目:表示用(漢字まじりの文章)
            display = row[1].strip() if len(row) > 1 else''

            # 3 列目:よみ(ひらがな)
            reading = row[2].strip() if len(row) > 2 else ''

            # どちらかが空ならスキップ
            if not display or not reading:
                continue

            phrases.append((display, reading))

    if not phrases:
        # データが1件も読み込めなかった場合はエラーにする
        raise ValueError(f'フレーズが読み込めませんでした:{path}')
    return phrases

def get_random_phrase(phrases):
    return random.choice(phrases)