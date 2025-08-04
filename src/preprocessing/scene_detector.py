from scenedetect import detect, ContentDetector
from typing import List
from ..models.data_models import SceneInfo

class SceneDetector:
    def __init__(self, threshold: float = 30.0):
        self.threshold = threshold
    
    def detect_scenes(self, video_path: str) -> List[SceneInfo]:
        """تشخیص صحنه‌های ویدئو"""
        try:
            # تشخیص صحنه‌ها
            scene_list = detect(video_path, ContentDetector(threshold=self.threshold))
            
            scenes = []
            for i, (start_time, end_time) in enumerate(scene_list):
                scenes.append(SceneInfo(
                    scene_id=i,
                    start_time=start_time.get_seconds(),
                    end_time=end_time.get_seconds(),
                    description=f"Scene {i+1}"
                ))
            
            return scenes
            
        except Exception as e:
            raise Exception(f"Error detecting scenes: {str(e)}")

