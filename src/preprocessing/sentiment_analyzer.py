from transformers import pipeline
from typing import List
from ..models.data_models import SentimentInfo, TranscriptionSegment

class SentimentAnalyzer:
    def __init__(self):
        # استفاده از مدل فارسی برای تحلیل احساسات
        try:
            self.sentiment_pipeline = pipeline(
                "sentiment-analysis",
                model="HooshvareLab/bert-fa-base-uncased-sentiment-digikala",
                tokenizer="HooshvareLab/bert-fa-base-uncased-sentiment-digikala"
            )
        except:
            # در صورت عدم دسترسی به مدل فارسی، از مدل انگلیسی استفاده کنید
            self.sentiment_pipeline = pipeline("sentiment-analysis")
    
    def analyze_transcription_sentiment(self, 
                                      transcription: List[TranscriptionSegment]) -> List[SentimentInfo]:
        """تحلیل احساسات متن رونویسی شده"""
        sentiments = []
        
        for segment in transcription:
            try:
                result = self.sentiment_pipeline(segment.text)
                
                # تبدیل نتیجه به فرمت استاندارد
                sentiment_label = result[0]["label"].lower()
                if sentiment_label in ["positive", "pos"]:
                    sentiment = "positive"
                elif sentiment_label in ["negative", "neg"]:
                    sentiment = "negative"
                else:
                    sentiment = "neutral"
                
                sentiments.append(SentimentInfo(
                    text=segment.text,
                    sentiment=sentiment,
                    confidence=result[0]["score"],
                    timestamp=(segment.start_time + segment.end_time) / 2
                ))
                
            except Exception as e:
                print(f"Error analyzing sentiment for segment: {str(e)}")
                # در صورت خطا، احساس خنثی در نظر بگیرید
                sentiments.append(SentimentInfo(
                    text=segment.text,
                    sentiment="neutral",
                    confidence=0.5,
                    timestamp=(segment.start_time + segment.end_time) / 2
                ))
        
        return sentiments

