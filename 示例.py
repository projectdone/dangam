from dangam import DanGam,DanGamConfig
# Initialize the DanGam
import os,re,json,math,random,numpy as np,pandas as pd
from glob import glob

c = {
                'ko_model_name': './models/klue-bert-base-sentiment',
                'ko_sub_model_name': './models/bert-base-cased-Korean-sentiment',
                'ko_word_senti_model_name': './models/bert-base-cased-Korean-sentiment',
                'en_model_name': './models/roberta-base-go_emotions',
                'en_sub_model_name': './models/twitter-roberta-base-sentiment-latest',
                'en_word_senti_model_name': './models/twitter-roberta-base-sentiment-latest',
                'truncation': True,
                'padding': True,
                'max_length': 512,
                'alignment_threshold': 0.4,
                'emotion_threshold' : 0.3,
                'emotion_weight_reach_threshold':0.5,
                'emotion_weight_not_reach_threshold': 0.75,
                'specific_weight_reach_threshold': 0.1,
                'specific_weight_not_reach_threshold': 0.23,
                'noun_threshold' : 0.3,
        }
dangam = DanGam(cfg=c)
# add configuration dictionary if needed.
# details explained after this code cell.

# Example text
text = "나는 방금 먹은 마라탕이 너무 좋다. 적당한 양념에 알싸한 마라향이 미쳤다. 그런데 고수는 진짜 싫다!"
original_emotion = "positive"
default_emotion = "good food"
normalized_specific_emotion = "satisfied"

# Analyze the emotion of the sentence
emotion, specified_emotion = dangam.get_emotion(text, original_emotion, default_emotion, normalized_specific_emotion, 'KOREAN')

print("Sentence Emotion:", emotion)
print("Specified Emotion:", specified_emotion)
#### Sentence Emotion: positive
#### Specified Emotion: satisfied

# Analyze the emotion of each word
file_path= r'C:\Users\x\Desktop\127text.xlsx'
df = pd.read_excel(file_path, sheet_name='Sheet2')


# 计算每行text列的情感得分总和
sentiment_scores = []

for idx, text in enumerate(df['text']):
    try:
        # 跳过空值
        if pd.isna(text) or text == '':
            sentiment_scores.append(0)
            print(f"行 {idx}: 空文本，得分为0")
            continue
        
        # 获取词级情感得分
        word_scores = dangam.word_emotions(sentence=str(text))
        
        # 计算所有词得分的总和
        total_score = sum([list(score_dict.values())[0] for score_dict in word_scores])
        
        sentiment_scores.append(total_score)
        # print(f"行 {idx}: 文本长度={len(str(text))}, 词数={len(word_scores)}, 总分={total_score:.4f}")
        
    except Exception as e:
        print(f"行 {idx} 处理出错: {e}")
        sentiment_scores.append(0)

# 添加得分列到DataFrame
df['sentiment_sum_score'] = sentiment_scores

# 保存到新的Excel文件
output_path = r'C:\Users\x\Desktop\127text_with_scores.xlsx'
df.to_excel(output_path, index=False)
