from .base_effect import BaseEffect
from typing import Dict, Any

class FadeInOutEffect(BaseEffect):
    """Fade in/out effect for captions."""
    
    def apply(self, text: str, start_time: float, end_time: float, 
              video_width: int, video_height: int, language: str) -> str:
        """Applies fade in/out effect and returns FFmpeg filter string."""
        
        # Get parameters with defaults
        font = self.parameters.get("font", "Arial")
        font_size = self.parameters.get("font_size", 48)
        color = self.parameters.get("color", "#FFFFFF")
        position = self.parameters.get("position", "bottom_center")
        animation_duration = self.parameters.get("animation_duration", 0.5)
        
        # Get font path based on language
        font_path = self._get_font_path(font, language)
        
        # Get position coordinates
        pos_coords = self._get_position_coords(position, "text_w", "text_h", video_width, video_height)
        
        # Create alpha expression for fade in/out
        # Fade in for first animation_duration seconds, fade out for last animation_duration seconds
        alpha_expr = (
            f"if(lt(t,{start_time}+{animation_duration}),"
            f"(t-{start_time})/{animation_duration},"
            f"if(gt(t,{end_time}-{animation_duration}),"
            f"({end_time}-t)/{animation_duration},1))"
        )
        
        # Escape text for FFmpeg
        escaped_text = text.replace("'", "\\'").replace(":", "\\:")
        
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

