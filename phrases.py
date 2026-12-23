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
    filename  =  LEVEL_TO_FILE.get(level, LEVEL_TO_FILE['normal'])
    path  =  DATA_DIR / filename