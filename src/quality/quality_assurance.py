from typing import List, Dict, Any
from ..models.data_models import CaptionScript, PreprocessingResult, TranscriptionSegment

class QualityAssurance:
    def __init__(self):
        pass

    def evaluate_sync(self, caption_script: CaptionScript, 
                      transcription: List[TranscriptionSegment]) -> Dict[str, Any]:
        """Evaluates synchronization of captions with transcription."""
        sync_issues = []
        # Simplified check: ensure caption times are within transcription segment times
        # A more robust check would involve comparing actual audio/video with caption display
        
        for caption in caption_script.captions:
            found_match = False
            for segment in transcription:
                if (caption.start_time >= segment.start_time and 
                    caption.end_time <= segment.end_time):
                    found_match = True
                    break
            if not found_match:
                sync_issues.append({
                    "caption_id": caption.id,
                    "text": caption.text,
                    "issue": "Synchronization mismatch",
                    "details": f"Caption time [{caption.start_time:.2f}-{caption.end_time:.2f}] does not align with any transcription segment."
                })
        
        return {"sync_issues": sync_issues, "score": 1.0 - (len(sync_issues) / len(caption_script.captions) if caption_script.captions else 0)}

    def evaluate_readability(self, caption_script: CaptionScript) -> Dict[str, Any]:
        """Evaluates readability of captions (e.g., length, display time)."""
        readability_issues = []
        
        for caption in caption_script.captions:
            text_length = len(caption.text)
            display_duration = caption.end_time - caption.start_time
            
            # Rule of thumb: 15-20 characters per second for good readability
            # Adjust these thresholds as needed
            if display_duration > 0 and (text_length / display_duration) > 25:
                readability_issues.append({
                    "caption_id": caption.id,
                    "text": caption.text,
                    "issue": "Too fast to read",
                    "details": f"Text length {text_length} chars, display duration {display_duration:.2f}s. ({(text_length / display_duration):.2f} chars/sec)"
                })
            elif display_duration < 1.0:
                 readability_issues.append({
                    "caption_id": caption.id,
                    "text": caption.text,
                    "issue": "Too short display time",
                    "details": f"Display duration {display_duration:.2f}s is too short."
                })
            
        return {"readability_issues": readability_issues, "score": 1.0 - (len(readability_issues) / len(caption_script.captions) if caption_script.captions else 0)}

    def evaluate_creativity(self, caption_script: CaptionScript, 
                            preprocessing_result: PreprocessingResult) -> Dict[str, Any]:
        """Evaluates creativity of captions (subjective, placeholder)."""
        # This is highly subjective and would require a more advanced LLM-based evaluation
        # or human feedback.
        
        # Placeholder: Check if captions are significantly different from raw transcription
        original_text = " ".join([seg.text for seg in preprocessing_result.transcription])
        caption_texts = " ".join([cap.text for cap in caption_script.captions])
        
        # Very basic check: if caption text is identical to transcription, creativity is low
        is_creative = (original_text.strip() != caption_texts.strip())
        
        return {"is_creative": is_creative, "score": 0.8 if is_creative else 0.2, "notes": "Creativity evaluation is a placeholder and needs advanced LLM or human feedback."}

    def overall_quality_report(self, caption_script: CaptionScript, 
                               preprocessing_result: PreprocessingResult) -> Dict[str, Any]:
        """Generates an overall quality report."""
        sync_report = self.evaluate_sync(caption_script, preprocessing_result.transcription)
        readability_report = self.evaluate_readability(caption_script)
        creativity_report = self.evaluate_creativity(caption_script, preprocessing_result)
        
        overall_score = (sync_report["score"] + readability_report["score"] + creativity_report["score"]) / 3.0
        
        return {
            "overall_score": overall_score,
            "sync_report": sync_report,
            "readability_report": readability_report,
            "creativity_report": creativity_report
        }


