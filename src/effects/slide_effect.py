from .base_effect import BaseEffect
from typing import Dict, Any

class SlideInEffect(BaseEffect):
    """Slide in effect for captions."""
    
    def apply(self, text: str, start_time: float, end_time: float, 
              video_width: int, video_height: int, language: str) -> str:
        """Applies slide in effect and returns FFmpeg filter string."""
        
        # Get parameters with defaults
        font = self.parameters.get("font", "Arial")
        font_size = self.parameters.get("font_size", 48)
        color = self.parameters.get("color", "#FFFFFF")
        position = self.parameters.get("position", "bottom_center")
        slide_direction = self.parameters.get("slide_direction", "left")  # left, right, top, bottom
        slide_duration = self.parameters.get("slide_duration", 0.5)  # Seconds
        
        # Get font path based on language
        font_path = self._get_font_path(font, language)
        
        # Get final position coordinates
        final_pos_coords = self._get_position_coords(position, "text_w", "text_h", video_width, video_height)
        final_x = final_pos_coords["x"]
        final_y = final_pos_coords["y"]
        
        # Calculate starting position based on slide direction
        if slide_direction == "left":
            start_x = f"-text_w"  # Start from left edge (off-screen)
            start_y = final_y
        elif slide_direction == "right":
            start_x = f"w"  # Start from right edge (off-screen)
            start_y = final_y
        elif slide_direction == "top":
            start_x = final_x
            start_y = f"-text_h"  # Start from top edge (off-screen)
        elif slide_direction == "bottom":
            start_x = final_x
            start_y = f"h"  # Start from bottom edge (off-screen)
        else:
            # Default to left
            start_x = f"-text_w"
            start_y = final_y
        
        # Create position expressions for slide animation
        # During slide_duration, interpolate from start to final position
        # After slide_duration, stay at final position
        
        # X position expression
        if slide_direction in ["left", "right"]:
            # Linear interpolation for X
            x_expr = (
                f"if(lt(t-{start_time},{slide_duration}),"
                f"{start_x} + (({final_x}) - ({start_x})) * (t-{start_time})/{slide_duration},"
                f"{final_x})"
            )
        else:
            x_expr = final_x
        
        # Y position expression
        if slide_direction in ["top", "bottom"]:
            # Linear interpolation for Y
            y_expr = (
                f"if(lt(t-{start_time},{slide_duration}),"
                f"{start_y} + (({final_y}) - ({start_y})) * (t-{start_time})/{slide_duration},"
                f"{final_y})"
            )
        else:
            y_expr = final_y
        
        # Escape text for FFmpeg
        escaped_text = text.replace("'", "\\'").replace(":", "\\:")
        
        # Build drawtext filter
        filter_str = (
            f"drawtext=text='{escaped_text}'"
            f":fontfile='{font_path}'"
            f":fontsize={font_size}"
            f":fontcolor={color}"
            f":x={x_expr}"
            f":y={y_expr}"
            f":enable='between(t,{start_time},{end_time})'"
        )
        
        return filter_str

