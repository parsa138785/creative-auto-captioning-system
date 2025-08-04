import requests
import json
import re
from typing import Dict, Any, Optional
from ..models.data_models import PreprocessingResult, CaptionScript, VideoMetadata
from .prompt_templates import CREATIVE_CAPTIONING_PROMPT, STYLE_PREFERENCES_PROMPT
from config.settings import LLAMA_API_BASE, LLAMA_MODEL_NAME, DEFAULT_FONT_FA, DEFAULT_FONT_EN

class CreativeCaptioner:
    def __init__(self):
        """
        Initialize the Creative Captioner with local Llama LLM.
        Assumes Llama is running locally via Ollama or similar service.
        """
        self.api_base = LLAMA_API_BASE
        self.model_name = LLAMA_MODEL_NAME
        self.font_fa = DEFAULT_FONT_FA
        self.font_en = DEFAULT_FONT_EN
    
    def generate_caption_script(self, 
                              preprocessing_result: PreprocessingResult,
                              style_preferences: Optional[Dict[str, Any]] = None) -> CaptionScript:
        """تولید اسکریپت کپشن‌گذاری"""
        
        # آماده‌سازی داده‌ها برای پرامپت
        prompt_data = self._prepare_prompt_data(preprocessing_result, style_preferences)
        
        # تولید پرامپت
        prompt = self._build_prompt(prompt_data)
        
        # تولید پاسخ از LLM محلی
        response = self._generate_llm_response(prompt, preprocessing_result)
        
        # تجزیه JSON و تبدیل به CaptionScript
        caption_script = self._parse_response_to_script(response, preprocessing_result)
        
        return caption_script
    
    def _prepare_prompt_data(self, 
                           preprocessing_result: PreprocessingResult,
                           style_preferences: Optional[Dict[str, Any]]) -> Dict[str, Any]:
        """آماده‌سازی داده‌ها برای پرامپت"""
        
        # ترکیب متن رونویسی
        transcription_text = " ".join([seg.text for seg in preprocessing_result.transcription])
        
        # خلاصه تحلیل احساسات
        sentiment_summary = {}
        for sentiment in preprocessing_result.sentiments:
            if sentiment.sentiment not in sentiment_summary:
                sentiment_summary[sentiment.sentiment] = 0
            sentiment_summary[sentiment.sentiment] += 1
        
        # اطلاعات صحنه‌ها
        scene_info = []
        for scene in preprocessing_result.scenes:
            scene_info.append(f"صحنه {scene.scene_id}: {scene.start_time:.1f}s - {scene.end_time:.1f}s")
        
        return {
            "duration": preprocessing_result.video_metadata.duration,
            "width": preprocessing_result.video_metadata.width,
            "height": preprocessing_result.video_metadata.height,
            "scene_count": len(preprocessing_result.scenes),
            "language": preprocessing_result.language,
            "transcription_text": transcription_text,
            "sentiment_analysis": str(sentiment_summary),
            "scene_info": "\n".join(scene_info),
            "font_fa": self.font_fa,
            "font_en": self.font_en,
            "style_preferences": style_preferences or {}
        }
    
    def _build_prompt(self, prompt_data: Dict[str, Any]) -> str:
        """ساخت پرامپت نهایی"""
        base_prompt = CREATIVE_CAPTIONING_PROMPT.format(**prompt_data)
        
        if prompt_data["style_preferences"]:
            style_prompt = STYLE_PREFERENCES_PROMPT.format(**prompt_data["style_preferences"])
            base_prompt = base_prompt.replace("## دستورالعمل‌ها:", f"{style_prompt}\n\n## دستورالعمل‌ها:")
        
        return base_prompt
    
    def _generate_llm_response(self, prompt: str, preprocessing_result: PreprocessingResult) -> str:
        """تولید پاسخ از LLM محلی (Ollama)"""
        try:
            # Ollama API endpoint
            url = f"{self.api_base}/api/generate"
            
            payload = {
                "model": self.model_name,
                "prompt": prompt,
                "stream": False,
                "options": {
                    "temperature": 0.7,
                    "top_p": 0.9,
                    "max_tokens": 2048
                }
            }
            
            response = requests.post(url, json=payload, timeout=120)
            response.raise_for_status()
            
            result = response.json()
            return result.get("response", "")
            
        except requests.exceptions.RequestException as e:
            print(f"خطا در تولید پاسخ LLM: {str(e)}")
            return self._generate_fallback_response(preprocessing_result)
        except Exception as e:
            print(f"خطای غیرمنتظره در LLM: {str(e)}")
            return self._generate_fallback_response(preprocessing_result)
    
    def _generate_fallback_response(self, preprocessing_result: PreprocessingResult) -> str:
        """تولید پاسخ پیش‌فرض در صورت خطا"""
        video_metadata = preprocessing_result.video_metadata
        language = preprocessing_result.language
        
        # انتخاب فونت بر اساس زبان
        font = self.font_fa if language == "fa" else self.font_en
        
        fallback_json = {
            "video_metadata": {
                "duration": video_metadata.duration,
                "width": video_metadata.width,
                "height": video_metadata.height,
                "fps": video_metadata.fps,
                "codec": video_metadata.codec,
                "size_bytes": video_metadata.size_bytes
            },
            "captions": [
                {
                    "id": "caption_1",
                    "text": "خوش آمدید!" if language == "fa" else "Welcome!",
                    "start_time": 1.0,
                    "end_time": 4.0,
                    "effect": {
                        "name": "fade_in_out",
                        "parameters": {
                            "font": font,
                            "font_size": 48,
                            "color": "#FFFFFF",
                            "position": "bottom_center",
                            "animation_duration": 0.5
                        }
                    },
                    "language": language
                }
            ]
        }
        
        return json.dumps(fallback_json, ensure_ascii=False, indent=2)
    
    def _parse_response_to_script(self, response: str, 
                                preprocessing_result: PreprocessingResult) -> CaptionScript:
        """تجزیه پاسخ JSON و تبدیل به CaptionScript"""
        try:
            # استخراج JSON از پاسخ
            json_match = re.search(r'\{.*\}', response, re.DOTALL)
            if json_match:
                json_str = json_match.group()
            else:
                json_str = response
            
            # تجزیه JSON
            parsed_json = json.loads(json_str)
            
            # تبدیل به CaptionScript
            caption_script = CaptionScript.parse_obj(parsed_json)
            
            return caption_script
            
        except Exception as e:
            print(f"خطا در تجزیه JSON: {str(e)}")
            print(f"پاسخ دریافتی: {response}")
            
            # در صورت خطا، یک اسکریپت پیش‌فرض برگردانید
            fallback_response = self._generate_fallback_response(preprocessing_result)
            return CaptionScript.parse_obj(json.loads(fallback_response))

