from pydantic import BaseModel
from typing import List, Dict, Any, Optional
from datetime import datetime

class VideoMetadata(BaseModel):
    duration: float
    width: int
    height: int
    fps: float
    codec: str
    size_bytes: int

class TranscriptionSegment(BaseModel):
    text: str
    start_time: float
    end_time: float
    confidence: float

class DetectedObject(BaseModel):
    class_name: str
    confidence: float
    bbox: List[float]  # [x1, y1, x2, y2]
    timestamp: float

class SceneInfo(BaseModel):
    scene_id: int
    start_time: float
    end_time: float
    description: Optional[str] = None

class SentimentInfo(BaseModel):
    text: str
    sentiment: str  # positive, negative, neutral
    confidence: float
    timestamp: float

class PreprocessingResult(BaseModel):
    video_metadata: VideoMetadata
    transcription: List[TranscriptionSegment]
    detected_objects: List[DetectedObject]
    scenes: List[SceneInfo]
    sentiments: List[SentimentInfo]
    processing_timestamp: datetime
    language: str = "fa"  # Default to Persian

class CaptionEffect(BaseModel):
    name: str
    parameters: Dict[str, Any]

class Caption(BaseModel):
    id: str
    text: str
    start_time: float
    end_time: float
    effect: CaptionEffect
    language: str = "fa"  # Default to Persian

class CaptionScript(BaseModel):
    video_metadata: VideoMetadata
    captions: List[Caption]
    style_preferences: Optional[Dict[str, Any]] = None
    language: str = "fa"  # Default to Persian

