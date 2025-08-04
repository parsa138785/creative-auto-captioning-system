import cv2
import ffmpeg
from typing import Dict, Any, List
from ..models.data_models import VideoMetadata

class VideoAnalyzer:
    def __init__(self):
        pass
    
    def extract_metadata(self, video_path: str) -> VideoMetadata:
        """استخراج فراداده از ویدئو"""
        try:
            probe = ffmpeg.probe(video_path)
            video_stream = next((stream for stream in probe["streams"] 
                               if stream["codec_type"] == "video"), None)
            
            if not video_stream:
                raise ValueError("No video stream found")
            
            # استخراج اطلاعات اساسی
            width = int(video_stream["width"])
            height = int(video_stream["height"])
            duration = float(video_stream["duration"])
            
            # محاسبه FPS
            fps_str = video_stream["r_frame_rate"]
            fps_parts = fps_str.split("/")
            fps = float(fps_parts[0]) / float(fps_parts[1])
            
            # اندازه فایل
            import os
            size_bytes = os.path.getsize(video_path)
            
            return VideoMetadata(
                duration=duration,
                width=width,
                height=height,
                fps=fps,
                codec=video_stream["codec_name"],
                size_bytes=size_bytes
            )
            
        except Exception as e:
            raise Exception(f"Error extracting video metadata: {str(e)}")
    
    def extract_frames(self, video_path: str, timestamps: List[float], 
                      output_dir: str) -> List[str]:
        """استخراج فریم‌ها در زمان‌های مشخص"""
        frame_paths = []
        
        for i, timestamp in enumerate(timestamps):
            output_path = f"{output_dir}/frame_{i:04d}_{timestamp:.2f}.jpg"
            
            try:
                (
                    ffmpeg
                    .input(video_path, ss=timestamp)
                    .output(output_path, vframes=1)
                    .overwrite_output()
                    .run(capture_stdout=True, capture_stderr=True)
                )
                frame_paths.append(output_path)
            except ffmpeg.Error as e:
                print(f"Error extracting frame at {timestamp}: {e}")
                
        return frame_paths


