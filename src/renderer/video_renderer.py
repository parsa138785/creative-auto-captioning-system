import ffmpeg
import os
from typing import List, Dict, Any
from ..models.data_models import CaptionScript, Caption
from ..effects.base_effect import BaseEffect
from ..effects.fade_effects import FadeInOutEffect
from ..effects.typewriter_effects import TypewriterEffect
from ..effects.bounce_effect import BounceEffect
from ..effects.highlight_effect import HighlightEffect
from ..effects.slide_effect import SlideInEffect

class VideoRenderer:
    def __init__(self):
        self.effect_map = {
            "fade_in_out": FadeInOutEffect,
            "typewriter_effect": TypewriterEffect,
            "bounce_effect": BounceEffect,
            "highlight_effect": HighlightEffect,
            "slide_in": SlideInEffect,
        }

    def render_video_with_captions(self, 
                                 input_video_path: str,
                                 caption_script: CaptionScript,
                                 output_path: str) -> bool:
        """رندر ویدئو با کپشن‌ها"""
        try:
            filter_complex_parts = []
            
            video_metadata = caption_script.video_metadata

            for i, caption in enumerate(caption_script.captions):
                effect_name = caption.effect.name
                effect_params = caption.effect.parameters
                
                if effect_name in self.effect_map:
                    effect_instance: BaseEffect = self.effect_map[effect_name](effect_params)
                    filter_part = effect_instance.apply(
                        caption.text,
                        caption.start_time,
                        caption.end_time,
                        video_metadata.width,
                        video_metadata.height,
                        caption.language
                    )
                    filter_complex_parts.append(filter_part)
                else:
                    print(f"Warning: Unknown effect \'{effect_name}\'. Skipping caption {caption.id}.")
            
            if not filter_complex_parts:
                print("No captions with recognized effects to render. Copying video without captions.")
                # If no captions, just copy the video
                (ffmpeg
                 .input(input_video_path)
                 .output(output_path, acodec='copy', vcodec='copy')
                 .overwrite_output()
                 .run(capture_stdout=True, capture_stderr=True))
                return True

            filter_complex = ";".join(filter_complex_parts)
            
            # Execute FFmpeg command
            (ffmpeg
             .input(input_video_path)
             .output(
                 output_path,
                 vf=filter_complex,
                 acodec='copy'
             )
             .overwrite_output()
             .run(capture_stdout=True, capture_stderr=True))
            
            print(f"Video with captions saved to {output_path}")
            return True
                
        except ffmpeg.Error as e:
            print(f"FFmpeg error during rendering: {e.stderr.decode()}")
            return False
        except Exception as e:
            print(f"Error in render_video_with_captions: {str(e)}")
            return False


