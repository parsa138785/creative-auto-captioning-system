from .base_effect import BaseEffect
from typing import Dict, Any

class HighlightEffect(BaseEffect):
    """Highlight effect for captions."""
    
    def apply(self, text: str, start_time: float, end_time: float, 
              video_width: int, video_height: int, language: str) -> str:
        """Applies highlight effect and returns FFmpeg filter string."""
        
        # Get parameters with defaults
        font = self.parameters.get("font", "Arial")
        font_size = self.parameters.get("font_size", 48)
        color = self.parameters.get("color", "#FFFFFF")
        position = self.parameters.get("position", "bottom_center")
        highlight_color = self.parameters.get("highlight_color", "#FFFF00")  # Yellow
        highlight_duration = self.parameters.get("highlight_duration", 0.3)  # Seconds
        
        # Get font path based on language
        font_path = self._get_font_path(font, language)
        
        # Get position coordinates
        pos_coords = self._get_position_coords(position, "text_w", "text_h", video_width, video_height)
        
        # Escape text for FFmpeg
        escaped_text = text.replace("'", "\\'").replace(":", "\\:")
        
        # Create color expression for highlight effect
        # We'll alternate between normal color and highlight color
        # This is a simplified approach - a more sophisticated version might use bordercolor
        
        # Calculate highlight intervals
        caption_duration = end_time - start_time
        highlight_interval = highlight_duration * 2  # On + Off duration
        
        # Create a conditional expression for color
        # If (t - start_time) mod highlight_interval < highlight_duration, use highlight color
        # Otherwise, use normal color
        
        # FFmpeg expression: if(lt(mod(t-start_time, interval), duration), highlight_color, normal_color)
        color_expr = f"if(lt(mod(t-{start_time},{highlight_interval}),{highlight_duration}),{highlight_color},{color})"
        
        # Build drawtext filter
        filter_str = (
            f"drawtext=text='{escaped_text}'"
            f":fontfile='{font_path}'"
            f":fontsize={font_size}"
            f":fontcolor={color_expr}"
            f":x={pos_coords['x']}"
            f":y={pos_coords['y']}"
            f":enable='between(t,{start_time},{end_time})'"
        )
        
        return filter_str

