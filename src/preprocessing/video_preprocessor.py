from .video_analyzer import VideoAnalyzer
from .audio_transcriber import AudioTranscriber
from .scene_detector import SceneDetector
from .sentiment_analyzer import SentimentAnalyzer
from ..models.data_models import PreprocessingResult
from datetime import datetime
import tempfile
import os

class VideoPreprocessor:
    def __init__(self):
        self.video_analyzer = VideoAnalyzer()
        self.audio_transcriber = AudioTranscriber()
        self.scene_detector = SceneDetector()
        self.sentiment_analyzer = SentimentAnalyzer()
    
    def process_video(self, video_path: str, language: str = "fa") -> PreprocessingResult:
        """پردازش کامل ویدئو"""
        print("شروع پیش‌پردازش ویدئو...")
        
        # استخراج فراداده
        print("استخراج فراداده...")
        video_metadata = self.video_analyzer.extract_metadata(video_path)
        
        # رونویسی صوتی
        print("رونویسی صوتی...")
        transcription = self.audio_transcriber.transcribe_video(video_path, language)
        
        # تشخیص صحنه
        print("تشخیص صحنه‌ها...")
        scenes = self.scene_detector.detect_scenes(video_path)
        
        # تحلیل احساسات
        print("تحلیل احساسات...")
        sentiments = self.sentiment_analyzer.analyze_transcription_sentiment(transcription)
        
        # TODO: اضافه کردن تشخیص اشیاء
        detected_objects = []  # فعلاً خالی
        
        result = PreprocessingResult(
            video_metadata=video_metadata,
            transcription=transcription,
            detected_objects=detected_objects,
            scenes=scenes,
            sentiments=sentiments,
            processing_timestamp=datetime.now(),
            language=language
        )
        
        print("پیش‌پردازش کامل شد.")
        return result

