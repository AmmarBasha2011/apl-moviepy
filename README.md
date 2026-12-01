# مكتبة moviepy للغة APL

> **تحذير:** حزمة moviepy بتحدد نسخة pillow أقل من 12. تثبيت المكتبة دي ممكن ينزّل pillow لنسخة أقدم، وساعتها بعض كلمات مكتبة `apl-pillow` اللي اتضافت في نسخ pillow الأحدث ممكن ما تشتغلش. كلمات مكتبة moviepy نفسها شغالة.


تحرير الفيديو. كلمات عربية للغة APL تلف حزمة Python الحقيقية `moviepy`.

## التثبيت

```
عمار مكتبة تحميل moviepy
```

أو من داخل مشروعك:

```apl
استورد moviepy
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `moviepy`، فلازم تكون متسطبة:

```
pip install moviepy
```

## الكلمات اللي بتضيفها

**197 عنصراً عربياً** (الدوال: 182، الثوابت: 15).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `موفي_باي_إعداد_تري_كمد` | `moviepy.config.try_cmd` | دالة |
| `موفي_باي_إعداد_تشيك` | `moviepy.config.check` | دالة |
| `موفي_باي_اوديو_اوديو_كليب_اوديو_اري_كليب` | `moviepy.audio.AudioClip.AudioArrayClip` | دالة |
| `موفي_باي_اوديو_اوديو_كليب_اوديو_كليب` | `moviepy.audio.AudioClip.AudioClip` | دالة |
| `موفي_باي_اوديو_اوديو_كليب_اوديو_كليب_أقصى_فولوم` | `moviepy.audio.AudioClip.AudioClip.max_volume` | دالة |
| `موفي_باي_اوديو_اوديو_كليب_اوديو_كليب_إلى_ساونداري` | `moviepy.audio.AudioClip.AudioClip.to_soundarray` | دالة |
| `موفي_باي_اوديو_اوديو_كليب_اوديو_كليب_اكتب_اوديوفيل` | `moviepy.audio.AudioClip.AudioClip.write_audiofile` | دالة |
| `موفي_باي_اوديو_اوديو_كليب_اوديو_كليب_اوديوبريفيو` | `moviepy.audio.AudioClip.AudioClip.audiopreview` | دالة |
| `موفي_باي_اوديو_اوديو_كليب_اوديو_كليب_تكرار_تشونكس` | `moviepy.audio.AudioClip.AudioClip.iter_chunks` | دالة |
| `موفي_باي_اوديو_اوديو_كليب_اوديو_كليب_ديسبلي_ين_نوتيبوك` | `moviepy.audio.AudioClip.AudioClip.display_in_notebook` | دالة |
| `موفي_باي_اوديو_اوديو_كليب_كومبوسيت_اوديو_كليب` | `moviepy.audio.AudioClip.CompositeAudioClip` | دالة |
| `موفي_باي_اوديو_اوديو_كليب_كومبوسيت_اوديو_كليب_فرام_فونكتيون` | `moviepy.audio.AudioClip.CompositeAudioClip.frame_function` | دالة |
| `موفي_باي_اوديو_اوديو_كليب_كونكاتينات_اوديوكليبس` | `moviepy.audio.AudioClip.concatenate_audioclips` | دالة |
| `موفي_باي_اوديو_تولس_كوتس_جد_اوديو_بيريود` | `moviepy.audio.tools.cuts.find_audio_period` | دالة |
| `موفي_باي_اوديو_يو_اوديو_ملف_كليب_اوديو_ملف_كليب` | `moviepy.audio.io.AudioFileClip.AudioFileClip` | دالة |
| `موفي_باي_اوديو_يو_اوديو_ملف_كليب_اوديو_ملف_كليب_أغلق` | `moviepy.audio.io.AudioFileClip.AudioFileClip.close` | دالة |
| `موفي_باي_اوديو_يو_ريديرس_فمبيج_اوديو_ريدير` | `moviepy.audio.io.readers.FFMPEG_AudioReader` | دالة |
| `موفي_باي_اوديو_يو_ريديرس_فمبيج_اوديو_ريدير_أغلق` | `moviepy.audio.io.readers.FFMPEG_AudioReader.close` | دالة |
| `موفي_باي_اوديو_يو_ريديرس_فمبيج_اوديو_ريدير_ابحث` | `moviepy.audio.io.readers.FFMPEG_AudioReader.seek` | دالة |
| `موفي_باي_اوديو_يو_ريديرس_فمبيج_اوديو_ريدير_اقرأ_مقطع` | `moviepy.audio.io.readers.FFMPEG_AudioReader.read_chunk` | دالة |
| `موفي_باي_اوديو_يو_ريديرس_فمبيج_اوديو_ريدير_بوفير_اراوند` | `moviepy.audio.io.readers.FFMPEG_AudioReader.buffer_around` | دالة |
| `موفي_باي_اوديو_يو_ريديرس_فمبيج_اوديو_ريدير_جلب_فرام` | `moviepy.audio.io.readers.FFMPEG_AudioReader.get_frame` | دالة |
| `موفي_باي_اوديو_يو_ريديرس_فمبيج_اوديو_ريدير_سكيب_مقطع` | `moviepy.audio.io.readers.FFMPEG_AudioReader.skip_chunk` | دالة |
| `موفي_باي_اوديو_يو_ريديرس_فمبيج_اوديو_ريدير_ينيتياليز` | `moviepy.audio.io.readers.FFMPEG_AudioReader.initialize` | دالة |
| `موفي_باي_اوديو_يو_فبلي_اوديوبريفيوير_فبلي_اوديو_بريفيوير` | `moviepy.audio.io.ffplay_audiopreviewer.FFPLAY_AudioPreviewer` | دالة |
| `موفي_باي_اوديو_يو_فبلي_اوديوبريفيوير_فبلي_اوديو_بريفيوير_أغلق` | `moviepy.audio.io.ffplay_audiopreviewer.FFPLAY_AudioPreviewer.close` | دالة |
| `موفي_باي_اوديو_يو_فبلي_اوديوبريفيوير_فبلي_اوديو_بريفيوير_اكتب_فراميس` | `moviepy.audio.io.ffplay_audiopreviewer.FFPLAY_AudioPreviewer.write_frames` | دالة |
| `موفي_باي_اوديو_يو_فبلي_اوديوبريفيوير_فبلي_اوديوبريفيو` | `moviepy.audio.io.ffplay_audiopreviewer.ffplay_audiopreview` | دالة |
| `موفي_باي_اوديو_يو_فمبيج_اوديوريتير_فمبيج_اوديو_وريتير` | `moviepy.audio.io.ffmpeg_audiowriter.FFMPEG_AudioWriter` | دالة |
| `موفي_باي_اوديو_يو_فمبيج_اوديوريتير_فمبيج_اوديو_وريتير_أغلق` | `moviepy.audio.io.ffmpeg_audiowriter.FFMPEG_AudioWriter.close` | دالة |
| `موفي_باي_اوديو_يو_فمبيج_اوديوريتير_فمبيج_اوديو_وريتير_اكتب_فراميس` | `moviepy.audio.io.ffmpeg_audiowriter.FFMPEG_AudioWriter.write_frames` | دالة |
| `موفي_باي_اوديو_يو_فمبيج_اوديوريتير_فمبيج_اوديوريت` | `moviepy.audio.io.ffmpeg_audiowriter.ffmpeg_audiowrite` | دالة |
| `موفي_باي_تولس_أغلق_كل_كليبس` | `moviepy.tools.close_all_clips` | دالة |
| `موفي_باي_تولس_جد_يكستينسيون` | `moviepy.tools.find_extension` | دالة |
| `موفي_باي_تولس_ديبريكاتيد_فيرسيون_من` | `moviepy.tools.deprecated_version_of` | دالة |
| `موفي_باي_تولس_سوبروسيس_استدعاء` | `moviepy.tools.subprocess_call` | دالة |
| `موفي_باي_تولس_فمبيج_يسكاب_فيلينام` | `moviepy.tools.ffmpeg_escape_filename` | دالة |
| `موفي_باي_تولس_كروس_بلاتفورم_بوبين_بارامس` | `moviepy.tools.cross_platform_popen_params` | دالة |
| `موفي_باي_تولس_كومبوت_بوسيتيون` | `moviepy.tools.compute_position` | دالة |
| `موفي_باي_تولس_كونفيرت_إلى_ثوانٍ` | `moviepy.tools.convert_to_seconds` | دالة |
| `موفي_باي_تولس_نو_ديسبلي_افيلابل` | `moviepy.tools.no_display_available` | دالة |
| `موفي_باي_ديكوراتورس_بريبروسيس_ارجس` | `moviepy.decorators.preprocess_args` | دالة |
| `موفي_باي_ديكوراتورس_كونفيرت_باراميتير_إلى_ثوانٍ` | `moviepy.decorators.convert_parameter_to_seconds` | دالة |
| `موفي_باي_ديكوراتورس_كونفيرت_مسار_إلى_نص` | `moviepy.decorators.convert_path_to_string` | دالة |
| `موفي_باي_ديكوراتورس_وس_كليب_فبس_حسب_افتراضي` | `moviepy.decorators.use_clip_fps_by_default` | دالة |
| `موفي_باي_فيديو_تولس_دراوينج_سيركل` | `moviepy.video.tools.drawing.circle` | دالة |
| `موفي_باي_فيديو_تولس_دراوينج_كولور_جرادينت` | `moviepy.video.tools.drawing.color_gradient` | دالة |
| `موفي_باي_فيديو_تولس_دراوينج_كولور_قسّم` | `moviepy.video.tools.drawing.color_split` | دالة |
| `موفي_باي_فيديو_تولس_سوبتيتليس_سوبتيتليس_كليب` | `moviepy.video.tools.subtitles.SubtitlesClip` | دالة |
| `موفي_باي_فيديو_تولس_سوبتيتليس_سوبتيتليس_كليب_اكتب_سرت` | `moviepy.video.tools.subtitles.SubtitlesClip.write_srt` | دالة |
| `موفي_باي_فيديو_تولس_سوبتيتليس_سوبتيتليس_كليب_طابق_يكسبر` | `moviepy.video.tools.subtitles.SubtitlesClip.match_expr` | دالة |
| `موفي_باي_فيديو_تولس_سوبتيتليس_سوبتيتليس_كليب_ين_سوبكليب` | `moviepy.video.tools.subtitles.SubtitlesClip.in_subclip` | دالة |
| `موفي_باي_فيديو_تولس_سوبتيتليس_ملف_إلى_سوبتيتليس` | `moviepy.video.tools.subtitles.file_to_subtitles` | دالة |
| `موفي_باي_فيديو_تولس_كريديتس_كريديتس_كليب` | `moviepy.video.tools.credits.CreditsClip` | دالة |
| `موفي_باي_فيديو_تولس_كوتس_جد_فيديو_بيريود` | `moviepy.video.tools.cuts.find_video_period` | دالة |
| `موفي_باي_فيديو_تولس_كوتس_ديتيكت_سينيس` | `moviepy.video.tools.cuts.detect_scenes` | دالة |
| `موفي_باي_فيديو_تولس_كوتس_فراميس_طابق` | `moviepy.video.tools.cuts.FramesMatch` | دالة |
| `موفي_باي_فيديو_تولس_كوتس_فراميس_مطابقات` | `moviepy.video.tools.cuts.FramesMatches` | دالة |
| `موفي_باي_فيديو_تولس_كوتس_فراميس_مطابقات_اكتب_جيفس` | `moviepy.video.tools.cuts.FramesMatches.write_gifs` | دالة |
| `موفي_باي_فيديو_تولس_كوتس_فراميس_مطابقات_بيست` | `moviepy.video.tools.cuts.FramesMatches.best` | دالة |
| `موفي_باي_فيديو_تولس_كوتس_فراميس_مطابقات_حمّل` | `moviepy.video.tools.cuts.FramesMatches.load` | دالة |
| `موفي_باي_فيديو_تولس_كوتس_فراميس_مطابقات_ساف` | `moviepy.video.tools.cuts.FramesMatches.save` | دالة |
| `موفي_باي_فيديو_تولس_كوتس_فراميس_مطابقات_سيليكت_سينيس` | `moviepy.video.tools.cuts.FramesMatches.select_scenes` | دالة |
| `موفي_باي_فيديو_تولس_كوتس_فراميس_مطابقات_صفّي` | `moviepy.video.tools.cuts.FramesMatches.filter` | دالة |
| `موفي_باي_فيديو_تولس_كوتس_فراميس_مطابقات_فروم_كليب` | `moviepy.video.tools.cuts.FramesMatches.from_clip` | دالة |
| `موفي_باي_فيديو_تولس_ينتيربولاتورس_تراجيكتوري` | `moviepy.video.tools.interpolators.Trajectory` | دالة |
| `موفي_باي_فيديو_تولس_ينتيربولاتورس_تراجيكتوري_إلى_ملف` | `moviepy.video.tools.interpolators.Trajectory.to_file` | دالة |
| `موفي_باي_فيديو_تولس_ينتيربولاتورس_تراجيكتوري_ادكس` | `moviepy.video.tools.interpolators.Trajectory.addx` | دالة |
| `موفي_باي_فيديو_تولس_ينتيربولاتورس_تراجيكتوري_ادي` | `moviepy.video.tools.interpolators.Trajectory.addy` | دالة |
| `موفي_باي_فيديو_تولس_ينتيربولاتورس_تراجيكتوري_تكسي` | `moviepy.video.tools.interpolators.Trajectory.txy` | دالة |
| `موفي_باي_فيديو_تولس_ينتيربولاتورس_تراجيكتوري_حدّث_ينتيربولاتورس` | `moviepy.video.tools.interpolators.Trajectory.update_interpolators` | دالة |
| `موفي_باي_فيديو_تولس_ينتيربولاتورس_تراجيكتوري_حمّل_قائمة` | `moviepy.video.tools.interpolators.Trajectory.load_list` | دالة |
| `موفي_باي_فيديو_تولس_ينتيربولاتورس_تراجيكتوري_ساف_قائمة` | `moviepy.video.tools.interpolators.Trajectory.save_list` | دالة |
| `موفي_باي_فيديو_تولس_ينتيربولاتورس_تراجيكتوري_فروم_ملف` | `moviepy.video.tools.interpolators.Trajectory.from_file` | دالة |
| `موفي_باي_فيديو_تولس_ينتيربولاتورس_ينتيربولاتور` | `moviepy.video.tools.interpolators.Interpolator` | دالة |
| `موفي_باي_فيديو_فيديو_كليب_بيانات_فيديو_كليب` | `moviepy.video.VideoClip.DataVideoClip` | دالة |
| `موفي_باي_فيديو_فيديو_كليب_بيتماب_كليب` | `moviepy.video.VideoClip.BitmapClip` | دالة |
| `موفي_باي_فيديو_فيديو_كليب_بيتماب_كليب_إلى_بيتماب` | `moviepy.video.VideoClip.BitmapClip.to_bitmap` | دالة |
| `موفي_باي_فيديو_فيديو_كليب_فيديو_كليب` | `moviepy.video.VideoClip.VideoClip` | دالة |
| `موفي_باي_فيديو_فيديو_كليب_فيديو_كليب_إلى_RGB` | `moviepy.video.VideoClip.VideoClip.to_RGB` | دالة |
| `موفي_باي_فيديو_فيديو_كليب_فيديو_كليب_إلى_ماسك` | `moviepy.video.VideoClip.VideoClip.to_mask` | دالة |
| `موفي_باي_فيديو_فيديو_كليب_فيديو_كليب_إلى_يماج_كليب` | `moviepy.video.VideoClip.VideoClip.to_ImageClip` | دالة |
| `موفي_باي_فيديو_فيديو_كليب_فيديو_كليب_اكتب_جيف` | `moviepy.video.VideoClip.VideoClip.write_gif` | دالة |
| `موفي_باي_فيديو_فيديو_كليب_فيديو_كليب_اكتب_فيديوفيل` | `moviepy.video.VideoClip.VideoClip.write_videofile` | دالة |
| `موفي_باي_فيديو_فيديو_كليب_فيديو_كليب_اكتب_يماجيس_تسلسل` | `moviepy.video.VideoClip.VideoClip.write_images_sequence` | دالة |
| `موفي_باي_فيديو_فيديو_كليب_فيديو_كليب_انسخ` | `moviepy.video.VideoClip.VideoClip.copy` | دالة |
| `موفي_باي_فيديو_فيديو_كليب_فيديو_كليب_بريفيو` | `moviepy.video.VideoClip.VideoClip.preview` | دالة |
| `موفي_باي_فيديو_فيديو_كليب_فيديو_كليب_ديسبلي_ين_نوتيبوك` | `moviepy.video.VideoClip.VideoClip.display_in_notebook` | دالة |
| `موفي_باي_فيديو_فيديو_كليب_فيديو_كليب_روتاتيد` | `moviepy.video.VideoClip.VideoClip.rotated` | دالة |
| `موفي_باي_فيديو_فيديو_كليب_فيديو_كليب_ريسيزيد` | `moviepy.video.VideoClip.VideoClip.resized` | دالة |
| `موفي_باي_فيديو_فيديو_كليب_فيديو_كليب_ساف_فرام` | `moviepy.video.VideoClip.VideoClip.save_frame` | دالة |
| `موفي_باي_فيديو_فيديو_كليب_فيديو_كليب_شو` | `moviepy.video.VideoClip.VideoClip.show` | دالة |
| `موفي_باي_فيديو_فيديو_كليب_فيديو_كليب_فيل_اري` | `moviepy.video.VideoClip.VideoClip.fill_array` | دالة |
| `موفي_باي_فيديو_فيديو_كليب_فيديو_كليب_كروبيد` | `moviepy.video.VideoClip.VideoClip.cropped` | دالة |
| `موفي_باي_فيديو_فيديو_كليب_فيديو_كليب_كومبوس_عند` | `moviepy.video.VideoClip.VideoClip.compose_on` | دالة |
| `موفي_باي_فيديو_فيديو_كليب_فيديو_كليب_كومبوس_ماسك` | `moviepy.video.VideoClip.VideoClip.compose_mask` | دالة |
| `موفي_باي_فيديو_فيديو_كليب_فيديو_كليب_ويث_اوديو` | `moviepy.video.VideoClip.VideoClip.with_audio` | دالة |
| `موفي_باي_فيديو_فيديو_كليب_فيديو_كليب_ويث_باكجراوند_كولور` | `moviepy.video.VideoClip.VideoClip.with_background_color` | دالة |
| `موفي_باي_فيديو_فيديو_كليب_فيديو_كليب_ويث_بوسيتيون` | `moviepy.video.VideoClip.VideoClip.with_position` | دالة |
| `موفي_باي_فيديو_فيديو_كليب_فيديو_كليب_ويث_لير_فهرس` | `moviepy.video.VideoClip.VideoClip.with_layer_index` | دالة |
| `موفي_باي_فيديو_فيديو_كليب_فيديو_كليب_ويث_ماسك` | `moviepy.video.VideoClip.VideoClip.with_mask` | دالة |
| `موفي_باي_فيديو_فيديو_كليب_فيديو_كليب_ويث_وباسيتي` | `moviepy.video.VideoClip.VideoClip.with_opacity` | دالة |
| `موفي_باي_فيديو_فيديو_كليب_فيديو_كليب_ويث_وبداتيد_فرام_فونكتيون` | `moviepy.video.VideoClip.VideoClip.with_updated_frame_function` | دالة |
| `موفي_باي_فيديو_فيديو_كليب_فيديو_كليب_ويث_يفيكتس_عند_سوبكليب` | `moviepy.video.VideoClip.VideoClip.with_effects_on_subclip` | دالة |
| `موفي_باي_فيديو_فيديو_كليب_فيديو_كليب_ويثاوت_اوديو` | `moviepy.video.VideoClip.VideoClip.without_audio` | دالة |
| `موفي_باي_فيديو_فيديو_كليب_فيديو_كليب_ويثاوت_ماسك` | `moviepy.video.VideoClip.VideoClip.without_mask` | دالة |
| `موفي_باي_فيديو_فيديو_كليب_فيديو_كليب_يماج_ترانسفورم` | `moviepy.video.VideoClip.VideoClip.image_transform` | دالة |
| `موفي_باي_فيديو_فيديو_كليب_كولور_كليب` | `moviepy.video.VideoClip.ColorClip` | دالة |
| `موفي_باي_فيديو_فيديو_كليب_نص_كليب` | `moviepy.video.VideoClip.TextClip` | دالة |
| `موفي_باي_فيديو_فيديو_كليب_وبداتيد_فيديو_كليب` | `moviepy.video.VideoClip.UpdatedVideoClip` | دالة |
| `موفي_باي_فيديو_فيديو_كليب_يماج_كليب` | `moviepy.video.VideoClip.ImageClip` | دالة |
| `موفي_باي_فيديو_فيديو_كليب_يماج_كليب_ترانسفورم` | `moviepy.video.VideoClip.ImageClip.transform` | دالة |
| `موفي_باي_فيديو_فيديو_كليب_يماج_كليب_وقت_ترانسفورم` | `moviepy.video.VideoClip.ImageClip.time_transform` | دالة |
| `موفي_باي_فيديو_فيديو_كليب_يماج_كليب_يماج_ترانسفورم` | `moviepy.video.VideoClip.ImageClip.image_transform` | دالة |
| `موفي_باي_فيديو_كومبوسيتينج_كومبوسيت_فيديو_كليب_كليبس_اري` | `moviepy.video.compositing.CompositeVideoClip.clips_array` | دالة |
| `موفي_باي_فيديو_كومبوسيتينج_كومبوسيت_فيديو_كليب_كومبوسيت_فيديو_كليب` | `moviepy.video.compositing.CompositeVideoClip.CompositeVideoClip` | دالة |
| `موفي_باي_فيديو_كومبوسيتينج_كومبوسيت_فيديو_كليب_كومبوسيت_فيديو_كليب_أغلق` | `moviepy.video.compositing.CompositeVideoClip.CompositeVideoClip.close` | دالة |
| `موفي_باي_فيديو_كومبوسيتينج_كومبوسيت_فيديو_كليب_كومبوسيت_فيديو_كليب_بلينج_كليبس` | `moviepy.video.compositing.CompositeVideoClip.CompositeVideoClip.playing_clips` | دالة |
| `موفي_باي_فيديو_كومبوسيتينج_كومبوسيت_فيديو_كليب_كومبوسيت_فيديو_كليب_فرام_فونكتيون` | `moviepy.video.compositing.CompositeVideoClip.CompositeVideoClip.frame_function` | دالة |
| `موفي_باي_فيديو_كومبوسيتينج_كومبوسيت_فيديو_كليب_كونكاتينات_فيديوكليبس` | `moviepy.video.compositing.CompositeVideoClip.concatenate_videoclips` | دالة |
| `موفي_باي_فيديو_يو_جيف_وريتيرس_اكتب_جيف_ويث_يماجيو` | `moviepy.video.io.gif_writers.write_gif_with_imageio` | دالة |
| `موفي_باي_فيديو_يو_ديسبلي_ين_نوتيبوك_HTML2` | `moviepy.video.io.display_in_notebook.HTML2` | دالة |
| `موفي_باي_فيديو_يو_ديسبلي_ين_نوتيبوك_ديسبلي_ين_نوتيبوك` | `moviepy.video.io.display_in_notebook.display_in_notebook` | دالة |
| `موفي_باي_فيديو_يو_ديسبلي_ين_نوتيبوك_هتمل_يمبيد` | `moviepy.video.io.display_in_notebook.html_embed` | دالة |
| `موفي_باي_فيديو_يو_فبلي_بريفيوير_فبلي_بريفيو_فيديو` | `moviepy.video.io.ffplay_previewer.ffplay_preview_video` | دالة |
| `موفي_باي_فيديو_يو_فبلي_بريفيوير_فبلي_فيديو_بريفيوير` | `moviepy.video.io.ffplay_previewer.FFPLAY_VideoPreviewer` | دالة |
| `موفي_باي_فيديو_يو_فبلي_بريفيوير_فبلي_فيديو_بريفيوير_أغلق` | `moviepy.video.io.ffplay_previewer.FFPLAY_VideoPreviewer.close` | دالة |
| `موفي_باي_فيديو_يو_فبلي_بريفيوير_فبلي_فيديو_بريفيوير_شو_فرام` | `moviepy.video.io.ffplay_previewer.FFPLAY_VideoPreviewer.show_frame` | دالة |
| `موفي_باي_فيديو_يو_فمبيج_تولس_فبلي_فيرسيون` | `moviepy.video.io.ffmpeg_tools.ffplay_version` | دالة |
| `موفي_باي_فيديو_يو_فمبيج_تولس_فمبيج_ريسيز` | `moviepy.video.io.ffmpeg_tools.ffmpeg_resize` | دالة |
| `موفي_باي_فيديو_يو_فمبيج_تولس_فمبيج_ستابيليز_فيديو` | `moviepy.video.io.ffmpeg_tools.ffmpeg_stabilize_video` | دالة |
| `موفي_باي_فيديو_يو_فمبيج_تولس_فمبيج_فيرسيون` | `moviepy.video.io.ffmpeg_tools.ffmpeg_version` | دالة |
| `موفي_باي_فيديو_يو_فمبيج_تولس_فمبيج_ميرج_فيديو_اوديو` | `moviepy.video.io.ffmpeg_tools.ffmpeg_merge_video_audio` | دالة |
| `موفي_باي_فيديو_يو_فمبيج_تولس_فمبيج_يكستراكت_اوديو` | `moviepy.video.io.ffmpeg_tools.ffmpeg_extract_audio` | دالة |
| `موفي_باي_فيديو_يو_فمبيج_تولس_فمبيج_يكستراكت_سوبكليب` | `moviepy.video.io.ffmpeg_tools.ffmpeg_extract_subclip` | دالة |
| `موفي_باي_فيديو_يو_فمبيج_ريدير_F_فمبيج_ينفوس_بارسير` | `moviepy.video.io.ffmpeg_reader.FFmpegInfosParser` | دالة |
| `موفي_باي_فيديو_يو_فمبيج_ريدير_F_فمبيج_ينفوس_بارسير_بارس` | `moviepy.video.io.ffmpeg_reader.FFmpegInfosParser.parse` | دالة |
| `موفي_باي_فيديو_يو_فمبيج_ريدير_F_فمبيج_ينفوس_بارسير_بارس_اوديو_تدفق_بيانات` | `moviepy.video.io.ffmpeg_reader.FFmpegInfosParser.parse_audio_stream_data` | دالة |
| `موفي_باي_فيديو_يو_فمبيج_ريدير_F_فمبيج_ينفوس_بارسير_بارس_بيانات_حسب_تدفق_نوع` | `moviepy.video.io.ffmpeg_reader.FFmpegInfosParser.parse_data_by_stream_type` | دالة |
| `موفي_باي_فيديو_يو_فمبيج_ريدير_F_فمبيج_ينفوس_بارسير_بارس_تبر` | `moviepy.video.io.ffmpeg_reader.FFmpegInfosParser.parse_tbr` | دالة |
| `موفي_باي_فيديو_يو_فمبيج_ريدير_F_فمبيج_ينفوس_بارسير_بارس_دوراتيون` | `moviepy.video.io.ffmpeg_reader.FFmpegInfosParser.parse_duration` | دالة |
| `موفي_باي_فيديو_يو_فمبيج_ريدير_F_فمبيج_ينفوس_بارسير_بارس_فبس` | `moviepy.video.io.ffmpeg_reader.FFmpegInfosParser.parse_fps` | دالة |
| `موفي_باي_فيديو_يو_فمبيج_ريدير_F_فمبيج_ينفوس_بارسير_بارس_فيديو_تدفق_بيانات` | `moviepy.video.io.ffmpeg_reader.FFmpegInfosParser.parse_video_stream_data` | دالة |
| `موفي_باي_فيديو_يو_فمبيج_ريدير_F_فمبيج_ينفوس_بارسير_بارس_ميتاداتا_فيلد_قيمة` | `moviepy.video.io.ffmpeg_reader.FFmpegInfosParser.parse_metadata_field_value` | دالة |
| `موفي_باي_فيديو_يو_فمبيج_ريدير_F_فمبيج_ينفوس_بارسير_فيديو_ميتاداتا_نوع_كاستينج` | `moviepy.video.io.ffmpeg_reader.FFmpegInfosParser.video_metadata_type_casting` | دالة |
| `موفي_باي_فيديو_يو_فمبيج_ريدير_فمبيج_اقرأ_يماج` | `moviepy.video.io.ffmpeg_reader.ffmpeg_read_image` | دالة |
| `موفي_باي_فيديو_يو_فمبيج_ريدير_فمبيج_بارس_ينفوس` | `moviepy.video.io.ffmpeg_reader.ffmpeg_parse_infos` | دالة |
| `موفي_باي_فيديو_يو_فمبيج_ريدير_فمبيج_فيديو_ريدير` | `moviepy.video.io.ffmpeg_reader.FFMPEG_VideoReader` | دالة |
| `موفي_باي_فيديو_يو_فمبيج_ريدير_فمبيج_فيديو_ريدير_أغلق` | `moviepy.video.io.ffmpeg_reader.FFMPEG_VideoReader.close` | دالة |
| `موفي_باي_فيديو_يو_فمبيج_ريدير_فمبيج_فيديو_ريدير_اقرأ_فرام` | `moviepy.video.io.ffmpeg_reader.FFMPEG_VideoReader.read_frame` | دالة |
| `موفي_باي_فيديو_يو_فمبيج_ريدير_فمبيج_فيديو_ريدير_جلب_فرام` | `moviepy.video.io.ffmpeg_reader.FFMPEG_VideoReader.get_frame` | دالة |
| `موفي_باي_فيديو_يو_فمبيج_ريدير_فمبيج_فيديو_ريدير_جلب_فرام_رقم` | `moviepy.video.io.ffmpeg_reader.FFMPEG_VideoReader.get_frame_number` | دالة |
| `موفي_باي_فيديو_يو_فمبيج_ريدير_فمبيج_فيديو_ريدير_سكيب_فراميس` | `moviepy.video.io.ffmpeg_reader.FFMPEG_VideoReader.skip_frames` | دالة |
| `موفي_باي_فيديو_يو_فمبيج_ريدير_فمبيج_فيديو_ريدير_ينيتياليز` | `moviepy.video.io.ffmpeg_reader.FFMPEG_VideoReader.initialize` | دالة |
| `موفي_باي_فيديو_يو_فمبيج_وريتير_فمبيج_اكتب_فيديو` | `moviepy.video.io.ffmpeg_writer.ffmpeg_write_video` | دالة |
| `موفي_باي_فيديو_يو_فمبيج_وريتير_فمبيج_اكتب_يماج` | `moviepy.video.io.ffmpeg_writer.ffmpeg_write_image` | دالة |
| `موفي_باي_فيديو_يو_فمبيج_وريتير_فمبيج_فيديو_وريتير` | `moviepy.video.io.ffmpeg_writer.FFMPEG_VideoWriter` | دالة |
| `موفي_باي_فيديو_يو_فمبيج_وريتير_فمبيج_فيديو_وريتير_أغلق` | `moviepy.video.io.ffmpeg_writer.FFMPEG_VideoWriter.close` | دالة |
| `موفي_باي_فيديو_يو_فمبيج_وريتير_فمبيج_فيديو_وريتير_اكتب_فرام` | `moviepy.video.io.ffmpeg_writer.FFMPEG_VideoWriter.write_frame` | دالة |
| `موفي_باي_فيديو_يو_فيديو_ملف_كليب_فيديو_ملف_كليب` | `moviepy.video.io.VideoFileClip.VideoFileClip` | دالة |
| `موفي_باي_فيديو_يو_فيديو_ملف_كليب_فيديو_ملف_كليب_أغلق` | `moviepy.video.io.VideoFileClip.VideoFileClip.close` | دالة |
| `موفي_باي_فيديو_يو_يماج_تسلسل_كليب_يماج_تسلسل_كليب` | `moviepy.video.io.ImageSequenceClip.ImageSequenceClip` | دالة |
| `موفي_باي_كليب_كليب` | `moviepy.Clip.Clip` | دالة |
| `موفي_باي_كليب_كليب_أغلق` | `moviepy.Clip.Clip.close` | دالة |
| `موفي_باي_كليب_كليب_انسخ` | `moviepy.Clip.Clip.copy` | دالة |
| `موفي_باي_كليب_كليب_ترانسفورم` | `moviepy.Clip.Clip.transform` | دالة |
| `موفي_باي_كليب_كليب_تكرار_فراميس` | `moviepy.Clip.Clip.iter_frames` | دالة |
| `موفي_باي_كليب_كليب_جلب_فرام` | `moviepy.Clip.Clip.get_frame` | دالة |
| `موفي_باي_كليب_كليب_سوبكليبيد` | `moviepy.Clip.Clip.subclipped` | دالة |
| `موفي_باي_كليب_كليب_هل_بلينج` | `moviepy.Clip.Clip.is_playing` | دالة |
| `موفي_باي_كليب_كليب_وقت_ترانسفورم` | `moviepy.Clip.Clip.time_transform` | دالة |
| `موفي_باي_كليب_كليب_ويث_بدء` | `moviepy.Clip.Clip.with_start` | دالة |
| `موفي_باي_كليب_كليب_ويث_دوراتيون` | `moviepy.Clip.Clip.with_duration` | دالة |
| `موفي_باي_كليب_كليب_ويث_سبيد_سكاليد` | `moviepy.Clip.Clip.with_speed_scaled` | دالة |
| `موفي_باي_كليب_كليب_ويث_سيكتيون_كوت_اوت` | `moviepy.Clip.Clip.with_section_cut_out` | دالة |
| `موفي_باي_كليب_كليب_ويث_فبس` | `moviepy.Clip.Clip.with_fps` | دالة |
| `موفي_باي_كليب_كليب_ويث_فولوم_سكاليد` | `moviepy.Clip.Clip.with_volume_scaled` | دالة |
| `موفي_باي_كليب_كليب_ويث_ميمويز` | `moviepy.Clip.Clip.with_memoize` | دالة |
| `موفي_باي_كليب_كليب_ويث_نهاية` | `moviepy.Clip.Clip.with_end` | دالة |
| `موفي_باي_كليب_كليب_ويث_هل_ماسك` | `moviepy.Clip.Clip.with_is_mask` | دالة |
| `موفي_باي_كليب_كليب_ويث_وبداتيد_فرام_فونكتيون` | `moviepy.Clip.Clip.with_updated_frame_function` | دالة |
| `موفي_باي_كليب_كليب_ويث_يفيكتس` | `moviepy.Clip.Clip.with_effects` | دالة |
| `موفي_باي_إعداد_IS_POSIX_OS` | `moviepy.config.IS_POSIX_OS` | ثابت |
| `موفي_باي_إعداد_دوتينف` | `moviepy.config.DOTENV` | ثابت |
| `موفي_باي_إعداد_فبلي_بيناري` | `moviepy.config.FFPLAY_BINARY` | ثابت |
| `موفي_باي_إعداد_فمبيج_بيناري` | `moviepy.config.FFMPEG_BINARY` | ثابت |
| `موفي_باي_اوديو_يو_ريديرس_فمبيج_بيناري` | `moviepy.audio.io.readers.FFMPEG_BINARY` | ثابت |
| `موفي_باي_اوديو_يو_فبلي_اوديوبريفيوير_فبلي_بيناري` | `moviepy.audio.io.ffplay_audiopreviewer.FFPLAY_BINARY` | ثابت |
| `موفي_باي_اوديو_يو_فمبيج_اوديوريتير_فمبيج_بيناري` | `moviepy.audio.io.ffmpeg_audiowriter.FFMPEG_BINARY` | ثابت |
| `موفي_باي_تولس_OS_NAME` | `moviepy.tools.OS_NAME` | ثابت |
| `موفي_باي_فيديو_فيديو_كليب_TYPE_تشيكينج` | `moviepy.video.VideoClip.TYPE_CHECKING` | ثابت |
| `موفي_باي_فيديو_يو_فبلي_بريفيوير_فبلي_بيناري` | `moviepy.video.io.ffplay_previewer.FFPLAY_BINARY` | ثابت |
| `موفي_باي_فيديو_يو_فمبيج_تولس_فبلي_بيناري` | `moviepy.video.io.ffmpeg_tools.FFPLAY_BINARY` | ثابت |
| `موفي_باي_فيديو_يو_فمبيج_تولس_فمبيج_بيناري` | `moviepy.video.io.ffmpeg_tools.FFMPEG_BINARY` | ثابت |
| `موفي_باي_فيديو_يو_فمبيج_ريدير_فمبيج_بيناري` | `moviepy.video.io.ffmpeg_reader.FFMPEG_BINARY` | ثابت |
| `موفي_باي_فيديو_يو_فمبيج_وريتير_فمبيج_بيناري` | `moviepy.video.io.ffmpeg_writer.FFMPEG_BINARY` | ثابت |
| `موفي_باي_كليب_TYPE_تشيكينج` | `moviepy.Clip.TYPE_CHECKING` | ثابت |
