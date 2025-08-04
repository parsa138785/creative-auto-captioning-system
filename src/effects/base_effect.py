from abc import ABC, abstractmethod
from typing import Dict, Any
from config.settings import DEFAULT_FONT_FA, DEFAULT_FONT_EN

class BaseEffect(ABC):
    """Base abstract class for all caption effects."""
    
    def __init__(self, parameters: Dict[str, Any]):
        self.parameters = parameters
    
    @abstractmethod
    def apply(self, text: str, start_time: float, end_time: float, 
              video_width: int, video_height: int, language: str) -> str:
        """Applies the effect and returns the FFmpeg filter string."""
        pass

    def _get_font_path(self, font_name: str, language: str) -> str:
        """
        Helper to get font path based on language and font name.
        This function should be updated to point to actual font files on the system.
        For Persian, ensure a font like Vazirmatn or Noto Sans Arabic is installed.
        For English, Arial or a similar common font is usually available.
        
        Example (you might need to adjust paths based on your system):
        """
        if language == "fa":
            # Assuming Vazirmatn is installed in a standard system font directory
            # You might need to provide the full path to the .ttf or .otf file
            # For example: /usr/share/fonts/truetype/vazirmatn/Vazirmatn-Regular.ttf
            # Or, if using a font installed via fontconfig, just the font name might work.
            return DEFAULT_FONT_FA # Use the font name from settings
        else:
            return DEFAULT_FONT_EN # Use the font name from settings

    def _get_position_coords(self, position: str, text_width_var: str, text_height_var: str,
                              video_width: int, video_height: int) -> Dict[str, str]:
        """
        Calculates x and y coordinates based on position string.
        FFmpeg drawtext filter uses expressions for x and y.
        """
        x_pos = "(w-text_w)/2"
        y_pos = "(h-text_h)/2"

        if position == "bottom_center":
            x_pos = "(w-text_w)/2"
            y_pos = "h-th-50"
        elif position == "center":
            x_pos = "(w-text_w)/2"
            y_pos = "(h-text_h)/2"
        elif position == "top_center":
            x_pos = "(w-text_w)/2"
            y_pos = "50"
        elif position == "top_left":
            x_pos = "10"
            y_pos = "10"
        elif position == "bottom_left":
            x_pos = "10"
            y_pos = "h-th-10"
        elif position == "top_right":
            x_pos = "w-tw-10"
            y_pos = "10"
        elif position == "bottom_right":
            x_pos = "w-tw-10"
            y_pos = "h-th-10"
        
        return {"x": x_pos, "y": y_pos}


