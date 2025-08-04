#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
سیستم اتوکپشنینگ خلاقانه - فایل اصلی
Auto-Captioning System - Main File

استفاده:
python main.py --input video.mp4 --output output.mp4 --language fa
"""

import argparse
import os
import sys
import tempfile
import json
from datetime import datetime

# اضافه کردن مسیر src به Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.preprocessing.video_preprocessor import VideoPreprocessor
from src.llm.creative_captioner import CreativeCaptioner
from src.renderer.video_renderer import VideoRenderer
from src.quality.quality_assurance import QualityAssurance
from src.quality.feedback_loop import FeedbackLoop

class AutoCaptionSystem:
    def __init__(self):
        self.preprocessor = VideoPreprocessor()
        self.captioner = CreativeCaptioner()
        self.renderer = VideoRenderer()
        self.quality_assurance = QualityAssurance()
        self.feedback_loop = FeedbackLoop()
        self.temp_dir = tempfile.mkdtemp()
        
        print(f"🎬 سیستم اتوکپشنینگ خلاقانه آماده است")
        print(f"📁 دایرکتوری موقت: {self.temp_dir}")

    def process_video(self, input_path: str, output_path: str, 
                     language: str = "fa", style_preferences: dict = None) -> bool:
        """پردازش کامل ویدئو"""
        
        try:
            print("\n" + "="*60)
            print("🚀 شروع پردازش ویدئو")
            print("="*60)
            
            # مرحله 1: پیش‌پردازش
            print("\n📊 مرحله 1: پیش‌پردازش ویدئو...")
            preprocessing_result = self.preprocessor.process_video(input_path, language)
            
            if not preprocessing_result.transcription:
                print("❌ خطا: رونویسی صوتی ناموفق بود")
                return False
            
            print(f"✅ پیش‌پردازش کامل شد:")
            print(f"   - مدت زمان: {preprocessing_result.video_metadata.duration:.1f} ثانیه")
            print(f"   - تعداد بخش‌های رونویسی: {len(preprocessing_result.transcription)}")
            print(f"   - تعداد صحنه‌ها: {len(preprocessing_result.scenes)}")
            
            # مرحله 2: تولید کپشن‌های خلاقانه
            print("\n✨ مرحله 2: تولید کپشن‌های خلاقانه...")
            caption_script = self.captioner.generate_caption_script(
                preprocessing_result, style_preferences
            )
            
            print(f"✅ تولید کپشن کامل شد:")
            print(f"   - تعداد کپشن‌ها: {len(caption_script.captions)}")
            
            # ذخیره اسکریپت کپشن
            script_path = output_path.replace('.mp4', '_script.json')
            with open(script_path, 'w', encoding='utf-8') as f:
                json.dump(caption_script.dict(), f, ensure_ascii=False, indent=2)
            print(f"   - اسکریپت ذخیره شد: {script_path}")
            
            # مرحله 3: ارزیابی کیفیت
            print("\n🔍 مرحله 3: ارزیابی کیفیت...")
            quality_report = self.quality_assurance.overall_quality_report(
                caption_script, preprocessing_result
            )
            
            print(f"✅ ارزیابی کیفیت:")
            print(f"   - امتیاز کلی: {quality_report['overall_score']:.2f}/1.0")
            print(f"   - همگام‌سازی: {quality_report['sync_report']['score']:.2f}")
            print(f"   - خوانایی: {quality_report['readability_report']['score']:.2f}")
            print(f"   - خلاقیت: {quality_report['creativity_report']['score']:.2f}")
            
            # ذخیره گزارش کیفیت
            quality_path = output_path.replace('.mp4', '_quality.json')
            with open(quality_path, 'w', encoding='utf-8') as f:
                json.dump(quality_report, f, ensure_ascii=False, indent=2)
            print(f"   - گزارش کیفیت ذخیره شد: {quality_path}")
            
            # مرحله 4: رندر ویدئو
            print("\n🎨 مرحله 4: رندر ویدئو با کپشن‌ها...")
            render_success = self.renderer.render_video_with_captions(
                input_path, caption_script, output_path
            )
            
            if render_success:
                print(f"✅ رندر کامل شد: {output_path}")
                
                # نمایش خلاصه نهایی
                print("\n" + "="*60)
                print("🎉 پردازش با موفقیت کامل شد!")
                print("="*60)
                print(f"📹 ویدئوی خروجی: {output_path}")
                print(f"📄 اسکریپت کپشن: {script_path}")
                print(f"📊 گزارش کیفیت: {quality_path}")
                print(f"⭐ امتیاز کیفیت: {quality_report['overall_score']:.2f}/1.0")
                
                return True
            else:
                print("❌ خطا در رندر ویدئو")
                return False
                
        except Exception as e:
            print(f"💥 خطای غیرمنتظره: {str(e)}")
            import traceback
            traceback.print_exc()
            return False

    def collect_feedback(self, video_id: str, caption_script_path: str):
        """جمع‌آوری بازخورد کاربر"""
        print("\n📝 جمع‌آوری بازخورد کاربر")
        print("-" * 40)
        
        try:
            # بارگذاری اسکریپت کپشن
            with open(caption_script_path, 'r', encoding='utf-8') as f:
                script_data = json.load(f)
            
            # دریافت امتیاز از کاربر
            while True:
                try:
                    rating = float(input("امتیاز شما (1-5): "))
                    if 1 <= rating <= 5:
                        break
                    else:
                        print("لطفاً عددی بین 1 تا 5 وارد کنید")
                except ValueError:
                    print("لطفاً یک عدد معتبر وارد کنید")
            
            # دریافت نظرات
            comments = input("نظرات شما (اختیاری): ").strip()
            if not comments:
                comments = None
            
            # ذخیره بازخورد
            from src.models.data_models import CaptionScript
            caption_script = CaptionScript.parse_obj(script_data)
            
            success = self.feedback_loop.collect_user_feedback(
                video_id, caption_script, rating, comments
            )
            
            if success:
                print("✅ بازخورد شما ثبت شد. متشکریم!")
                
                # نمایش پیشنهادات بهبود
                suggestions = self.feedback_loop.get_improvement_suggestions()
                if suggestions:
                    print("\n💡 پیشنهادات بهبود:")
                    for i, suggestion in enumerate(suggestions, 1):
                        print(f"   {i}. {suggestion}")
            else:
                print("❌ خطا در ثبت بازخورد")
                
        except Exception as e:
            print(f"خطا در جمع‌آوری بازخورد: {str(e)}")

    def cleanup(self):
        """پاکسازی فایل‌های موقت"""
        import shutil
        try:
            shutil.rmtree(self.temp_dir)
            print(f"🧹 فایل‌های موقت پاک شدند")
        except Exception as e:
            print(f"خطا در پاکسازی: {str(e)}")

def main():
    parser = argparse.ArgumentParser(
        description="سیستم اتوکپشنینگ خلاقانه",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
مثال‌های استفاده:
  python main.py --input video.mp4 --output output.mp4 --language fa
  python main.py --input video.mp4 --output output.mp4 --language en --feedback
        """
    )
    
    parser.add_argument("--input", "-i", required=True,
                       help="مسیر ویدئوی ورودی")
    parser.add_argument("--output", "-o", required=True,
                       help="مسیر ویدئوی خروجی")
    parser.add_argument("--language", "-l", default="fa", choices=["fa", "en"],
                       help="زبان ویدئو (fa=فارسی, en=انگلیسی)")
    parser.add_argument("--feedback", "-f", action="store_true",
                       help="جمع‌آوری بازخورد پس از پردازش")
    parser.add_argument("--style", "-s", 
                       help="فایل JSON تنظیمات سبک (اختیاری)")
    
    args = parser.parse_args()
    
    # بررسی وجود فایل ورودی
    if not os.path.exists(args.input):
        print(f"❌ فایل ورودی یافت نشد: {args.input}")
        return 1
    
    # بارگذاری تنظیمات سبک
    style_preferences = None
    if args.style and os.path.exists(args.style):
        try:
            with open(args.style, 'r', encoding='utf-8') as f:
                style_preferences = json.load(f)
            print(f"📋 تنظیمات سبک بارگذاری شد: {args.style}")
        except Exception as e:
            print(f"⚠️ خطا در بارگذاری تنظیمات سبک: {str(e)}")
    
    # ایجاد سیستم
    system = AutoCaptionSystem()
    
    try:
        # پردازش ویدئو
        success = system.process_video(
            args.input, args.output, args.language, style_preferences
        )
        
        if success and args.feedback:
            # جمع‌آوری بازخورد
            video_id = os.path.basename(args.input)
            script_path = args.output.replace('.mp4', '_script.json')
            system.collect_feedback(video_id, script_path)
        
        return 0 if success else 1
        
    except KeyboardInterrupt:
        print("\n⏹️ پردازش توسط کاربر متوقف شد")
        return 1
    except Exception as e:
        print(f"\n💥 خطای غیرمنتظره: {str(e)}")
        return 1
    finally:
        system.cleanup()

if __name__ == "__main__":
    exit(main())

