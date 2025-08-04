from .base_effect import BaseEffect
from typing import Dict, Any

class TypewriterEffect(BaseEffect):
    """Typewriter effect for captions."""
    
    def apply(self, text: str, start_time: float, end_time: float, 
              video_width: int, video_height: int, language: str) -> str:
        """Applies typewriter effect and returns FFmpeg filter string."""
        
        # Get parameters with defaults
        font = self.parameters.get("font", "Arial")
        font_size = self.parameters.get("font_size", 48)
        color = self.parameters.get("color", "#FFFFFF")
        position = self.parameters.get("position", "bottom_center")
        typing_speed = self.parameters.get("typing_speed", 0.1)  # seconds per character
        
        # Get font path based on language
        font_path = self._get_font_path(font, language)
        
        # Get position coordinates
        pos_coords = self._get_position_coords(position, "text_w", "text_h", video_width, video_height)
        
        # Calculate total typing duration
        text_length = len(text)
        typing_duration = text_length * typing_speed
        
        # Ensure typing doesn't exceed caption duration
        caption_duration = end_time - start_time
        if typing_duration > caption_duration:
            typing_speed = caption_duration / text_length
            typing_duration = caption_duration
        
        # Create text expression for typewriter effect
        # This is a simplified version - FFmpeg's text expansion is limited
        # For a true typewriter effect, you might need multiple drawtext filters
        # or use a more complex approach with frame-by-frame rendering
        
        # For now, we'll use a fade-in effect that simulates typing
        # A more sophisticated implementation would require character-by-character rendering
        
        # Escape text for FFmpeg
        escaped_text = text.replace("'", "\\'").replace(":", "\\:")
        
        # Create a fade-in effect that simulates typing
        alpha_expr = f"if(lt(t,{start_time}+{typing_duration}),(t-{start_time})/{typing_duration},1)"
        
        # Build drawtext filter
        filter_str = (
            f"drawtext=text='{escaped_text}'"
            f":fontfile='{font_path}'"
            f":fontsize={font_size}"
            f":fontcolor={color}"
            f":x={pos_coords['x']}"
            f":y={pos_coords['y']}"
            f":enable='between(t,{start_time},{end_time})'"
            f":alpha='{alpha_expr}'"
        )
        
        return filter_str

