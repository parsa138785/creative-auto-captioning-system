import json
import os
from datetime import datetime
from typing import Dict, Any, List, Optional
from ..models.data_models import CaptionScript, PreprocessingResult

class FeedbackLoop:
    def __init__(self, feedback_storage_path: str = "feedback_data.json"):
        self.feedback_storage_path = feedback_storage_path
        self.feedback_data = self._load_feedback_data()

    def _load_feedback_data(self) -> List[Dict[str, Any]]:
        """Load existing feedback data from storage."""
        if os.path.exists(self.feedback_storage_path):
            try:
                with open(self.feedback_storage_path, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except (json.JSONDecodeError, IOError):
                return []
        return []

    def _save_feedback_data(self):
        """Save feedback data to storage."""
        try:
            with open(self.feedback_storage_path, 'w', encoding='utf-8') as f:
                json.dump(self.feedback_data, f, ensure_ascii=False, indent=2)
        except IOError as e:
            print(f"Error saving feedback data: {e}")

    def collect_user_feedback(self, 
                              video_id: str,
                              caption_script: CaptionScript,
                              user_rating: float,  # 1-5 scale
                              user_comments: Optional[str] = None,
                              specific_caption_feedback: Optional[List[Dict[str, Any]]] = None) -> bool:
        """Collect feedback from user about generated captions."""
        
        feedback_entry = {
            "timestamp": datetime.now().isoformat(),
            "video_id": video_id,
            "user_rating": user_rating,
            "user_comments": user_comments,
            "specific_caption_feedback": specific_caption_feedback or [],
            "caption_script": caption_script.dict()
        }
        
        self.feedback_data.append(feedback_entry)
        self._save_feedback_data()
        
        print(f"Feedback collected for video {video_id} with rating {user_rating}")
        return True

    def analyze_feedback_trends(self) -> Dict[str, Any]:
        """Analyze feedback trends to identify improvement areas."""
        if not self.feedback_data:
            return {"message": "No feedback data available"}
        
        # Calculate average rating
        ratings = [entry["user_rating"] for entry in self.feedback_data]
        avg_rating = sum(ratings) / len(ratings)
        
        # Count common issues mentioned in comments
        common_issues = {}
        for entry in self.feedback_data:
            if entry.get("user_comments"):
                # Simple keyword analysis (in a real system, use NLP)
                comment = entry["user_comments"].lower()
                if "sync" in comment or "timing" in comment:
                    common_issues["synchronization"] = common_issues.get("synchronization", 0) + 1
                if "read" in comment or "fast" in comment or "slow" in comment:
                    common_issues["readability"] = common_issues.get("readability", 0) + 1
                if "creative" in comment or "boring" in comment:
                    common_issues["creativity"] = common_issues.get("creativity", 0) + 1
                if "font" in comment or "text" in comment:
                    common_issues["font_issues"] = common_issues.get("font_issues", 0) + 1
        
        return {
            "total_feedback_entries": len(self.feedback_data),
            "average_rating": avg_rating,
            "common_issues": common_issues,
            "latest_feedback": self.feedback_data[-5:] if len(self.feedback_data) >= 5 else self.feedback_data
        }

    def get_improvement_suggestions(self) -> List[str]:
        """Generate improvement suggestions based on feedback analysis."""
        trends = self.analyze_feedback_trends()
        suggestions = []
        
        if trends.get("average_rating", 5) < 3.0:
            suggestions.append("Overall user satisfaction is low. Consider reviewing the entire caption generation process.")
        
        common_issues = trends.get("common_issues", {})
        
        if common_issues.get("synchronization", 0) > 2:
            suggestions.append("Multiple users reported synchronization issues. Review the timing alignment algorithm.")
        
        if common_issues.get("readability", 0) > 2:
            suggestions.append("Multiple users reported readability issues. Adjust caption display duration and text length rules.")
        
        if common_issues.get("creativity", 0) > 2:
            suggestions.append("Multiple users reported creativity issues. Review and improve the LLM prompts for more engaging captions.")
        
        if common_issues.get("font_issues", 0) > 2:
            suggestions.append("Multiple users reported font issues. Check font rendering for different languages.")
        
        if not suggestions:
            suggestions.append("No major issues identified from user feedback. Continue monitoring.")
        
        return suggestions

    def apply_feedback_to_system(self, preprocessing_result: PreprocessingResult) -> Dict[str, Any]:
        """Apply learned feedback to improve system parameters."""
        # This is a placeholder for a more sophisticated feedback application system
        # In a real implementation, this might adjust LLM prompts, timing parameters, etc.
        
        trends = self.analyze_feedback_trends()
        adjustments = {}
        
        # Example adjustments based on feedback
        if trends.get("common_issues", {}).get("readability", 0) > 2:
            adjustments["min_display_duration"] = 1.5  # Increase minimum display time
            adjustments["max_chars_per_second"] = 15   # Reduce reading speed requirement
        
        if trends.get("common_issues", {}).get("synchronization", 0) > 2:
            adjustments["sync_tolerance"] = 0.2  # Tighter synchronization tolerance
        
        return adjustments

