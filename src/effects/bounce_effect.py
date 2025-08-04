from .base_effect import BaseEffect
from typing import Dict, Any

class BounceEffect(BaseEffect):
    """Bounce effect for captions."""
    
    def apply(self, text: str, start_time: float, end_time: float, 
              video_width: int, video_height: int, language: str) -> str:
        """Applies bounce effect and returns FFmpeg filter string."""
        
        # Get parameters with defaults
        font = self.parameters.get("font", "Arial")
        font_size = self.parameters.get("font_size", 48)
        color = self.parameters.get("color", "#FFFFFF")
        position = self.parameters.get("position", "bottom_center")
        bounce_height = self.parameters.get("bounce_height", 20) # Pixels
        bounce_speed = self.parameters.get("bounce_speed", 0.5) # Seconds per bounce cycle
        
        # Get font path based on language
        font_path = self._get_font_path(font, language)
        
        # Get base position coordinates
        base_pos_coords = self._get_position_coords(position, "text_w", "text_h", video_width, video_height)
        base_x = base_pos_coords["x"]
        base_y = base_pos_coords["y"]
        
        # Escape text for FFmpeg
        escaped_text = text.replace("\"", "\\\"").replace("\n", " ")
        
        # Create y-coordinate expression for bounce effect
        y_expr = f"{base_y} - ({bounce_height} * abs(sin(2*3.14159*(t-{start_time})/{bounce_speed})))"
        
        # Build drawtext filter
        filter_str = (
            f"drawtext=text=\\'{escaped_text}\\'"
            f":fontfile=\\'{font_path}\\'"
            f":fontsize={font_size}"
            f":fontcolor={color}"
            f":x={base_x}"
            f":y={y_expr}"
            f":enable=\'between(t,{start_time},{end_time})\'")
        
        return filter_str

