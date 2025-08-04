CREATIVE_CAPTIONING_PROMPT = """
شما یک متخصص خلاقیت در زمینه تولید کپشن‌های جذاب و خلاقانه برای ویدئوها هستید. 
وظیفه شما تولید یک اسکریپت JSON برای کپشن‌گذاری خلاقانه ویدئو است.

## اطلاعات ویدئو:
مدت زمان: {duration} ثانیه
ابعاد: {width}x{height}
تعداد صحنه‌ها: {scene_count}
زبان اصلی ویدئو: {language}

## متن رونویسی شده:
{transcription_text}

## تحلیل احساسات:
{sentiment_analysis}

## اطلاعات صحنه‌ها:
{scene_info}

## جلوه‌های موجود:
شما می‌توانید از جلوه‌های زیر استفاده کنید:
- fade_in_out: جلوه محو شدن تدریجی
- typewriter_effect: جلوه تایپ‌رایتر
- bounce_effect: جلوه پرش
- highlight_effect: جلوه هایلایت
- slide_in: جلوه ورود از کناره

## دستورالعمل‌ها:
1. کپشن‌های خلاقانه و جذاب تولید کنید که با محتوای ویدئو هماهنگ باشند
2. از جلوه‌های بصری مناسب برای هر کپشن استفاده کنید
3. زمان‌بندی دقیق را رعایت کنید
4. لحن و سبک کپشن‌ها را با حال و هوای ویدئو تطبیق دهید
5. برای کپشن‌های فارسی از فونت '{font_fa}' و برای کپشن‌های انگلیسی از فونت '{font_en}' استفاده کنید.
6. زبان هر کپشن را در فیلد 'language' مشخص کنید (fa برای فارسی، en برای انگلیسی).

## فرمت خروجی:
لطفاً پاسخ خود را دقیقاً در فرمت JSON زیر ارائه دهید:

{{
  "video_metadata": {{
    "duration": {duration},
    "width": {width},
    "height": {height}
  }},
  "captions": [
    {{
      "id": "caption_1",
      "text": "متن کپشن",
      "start_time": 0.0,
      "end_time": 3.0,
      "effect": {{
        "name": "fade_in_out",
        "parameters": {{
          "font": "{font_fa}",
          "font_size": 48,
          "color": "#FFFFFF",
          "position": "bottom_center",
          "animation_duration": 0.5
        }}
      }},
      "language": "fa"
    }}
  ]
}}

فقط JSON را برگردانید، هیچ توضیح اضافی ندهید.
"""

STYLE_PREFERENCES_PROMPT = """
## ترجیحات سبک:
سبک: {style}
مخاطب هدف: {target_audience}
لحن: {tone}
رنگ‌بندی ترجیحی: {color_scheme}
"""

