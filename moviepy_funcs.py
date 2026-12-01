"""مولّد تلقائياً — مكتبة moviepy لـ APL.

تحرير الفيديو.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية moviepy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MOVIEPY_FUNCS = {
    "موفي_باي_إعداد_تري_كمد": "moviepy.config.try_cmd",
    "موفي_باي_إعداد_تشيك": "moviepy.config.check",
    "موفي_باي_اوديو_اوديو_كليب_اوديو_اري_كليب": "moviepy.audio.AudioClip.AudioArrayClip",
    "موفي_باي_اوديو_اوديو_كليب_اوديو_كليب": "moviepy.audio.AudioClip.AudioClip",
    "موفي_باي_اوديو_اوديو_كليب_اوديو_كليب_أقصى_فولوم": "moviepy.audio.AudioClip.AudioClip.max_volume",
    "موفي_باي_اوديو_اوديو_كليب_اوديو_كليب_إلى_ساونداري": "moviepy.audio.AudioClip.AudioClip.to_soundarray",
    "موفي_باي_اوديو_اوديو_كليب_اوديو_كليب_اكتب_اوديوفيل": "moviepy.audio.AudioClip.AudioClip.write_audiofile",
    "موفي_باي_اوديو_اوديو_كليب_اوديو_كليب_اوديوبريفيو": "moviepy.audio.AudioClip.AudioClip.audiopreview",
    "موفي_باي_اوديو_اوديو_كليب_اوديو_كليب_تكرار_تشونكس": "moviepy.audio.AudioClip.AudioClip.iter_chunks",
    "موفي_باي_اوديو_اوديو_كليب_اوديو_كليب_ديسبلي_ين_نوتيبوك": "moviepy.audio.AudioClip.AudioClip.display_in_notebook",
    "موفي_باي_اوديو_اوديو_كليب_كومبوسيت_اوديو_كليب": "moviepy.audio.AudioClip.CompositeAudioClip",
    "موفي_باي_اوديو_اوديو_كليب_كومبوسيت_اوديو_كليب_فرام_فونكتيون": "moviepy.audio.AudioClip.CompositeAudioClip.frame_function",
    "موفي_باي_اوديو_اوديو_كليب_كونكاتينات_اوديوكليبس": "moviepy.audio.AudioClip.concatenate_audioclips",
    "موفي_باي_اوديو_تولس_كوتس_جد_اوديو_بيريود": "moviepy.audio.tools.cuts.find_audio_period",
    "موفي_باي_اوديو_يو_اوديو_ملف_كليب_اوديو_ملف_كليب": "moviepy.audio.io.AudioFileClip.AudioFileClip",
    "موفي_باي_اوديو_يو_اوديو_ملف_كليب_اوديو_ملف_كليب_أغلق": "moviepy.audio.io.AudioFileClip.AudioFileClip.close",
    "موفي_باي_اوديو_يو_ريديرس_فمبيج_اوديو_ريدير": "moviepy.audio.io.readers.FFMPEG_AudioReader",
    "موفي_باي_اوديو_يو_ريديرس_فمبيج_اوديو_ريدير_أغلق": "moviepy.audio.io.readers.FFMPEG_AudioReader.close",
    "موفي_باي_اوديو_يو_ريديرس_فمبيج_اوديو_ريدير_ابحث": "moviepy.audio.io.readers.FFMPEG_AudioReader.seek",
    "موفي_باي_اوديو_يو_ريديرس_فمبيج_اوديو_ريدير_اقرأ_مقطع": "moviepy.audio.io.readers.FFMPEG_AudioReader.read_chunk",
    "موفي_باي_اوديو_يو_ريديرس_فمبيج_اوديو_ريدير_بوفير_اراوند": "moviepy.audio.io.readers.FFMPEG_AudioReader.buffer_around",
    "موفي_باي_اوديو_يو_ريديرس_فمبيج_اوديو_ريدير_جلب_فرام": "moviepy.audio.io.readers.FFMPEG_AudioReader.get_frame",
    "موفي_باي_اوديو_يو_ريديرس_فمبيج_اوديو_ريدير_سكيب_مقطع": "moviepy.audio.io.readers.FFMPEG_AudioReader.skip_chunk",
    "موفي_باي_اوديو_يو_ريديرس_فمبيج_اوديو_ريدير_ينيتياليز": "moviepy.audio.io.readers.FFMPEG_AudioReader.initialize",
    "موفي_باي_اوديو_يو_فبلي_اوديوبريفيوير_فبلي_اوديو_بريفيوير": "moviepy.audio.io.ffplay_audiopreviewer.FFPLAY_AudioPreviewer",
    "موفي_باي_اوديو_يو_فبلي_اوديوبريفيوير_فبلي_اوديو_بريفيوير_أغلق": "moviepy.audio.io.ffplay_audiopreviewer.FFPLAY_AudioPreviewer.close",
    "موفي_باي_اوديو_يو_فبلي_اوديوبريفيوير_فبلي_اوديو_بريفيوير_اكتب_فراميس": "moviepy.audio.io.ffplay_audiopreviewer.FFPLAY_AudioPreviewer.write_frames",
    "موفي_باي_اوديو_يو_فبلي_اوديوبريفيوير_فبلي_اوديوبريفيو": "moviepy.audio.io.ffplay_audiopreviewer.ffplay_audiopreview",
    "موفي_باي_اوديو_يو_فمبيج_اوديوريتير_فمبيج_اوديو_وريتير": "moviepy.audio.io.ffmpeg_audiowriter.FFMPEG_AudioWriter",
    "موفي_باي_اوديو_يو_فمبيج_اوديوريتير_فمبيج_اوديو_وريتير_أغلق": "moviepy.audio.io.ffmpeg_audiowriter.FFMPEG_AudioWriter.close",
    "موفي_باي_اوديو_يو_فمبيج_اوديوريتير_فمبيج_اوديو_وريتير_اكتب_فراميس": "moviepy.audio.io.ffmpeg_audiowriter.FFMPEG_AudioWriter.write_frames",
    "موفي_باي_اوديو_يو_فمبيج_اوديوريتير_فمبيج_اوديوريت": "moviepy.audio.io.ffmpeg_audiowriter.ffmpeg_audiowrite",
    "موفي_باي_تولس_أغلق_كل_كليبس": "moviepy.tools.close_all_clips",
    "موفي_باي_تولس_جد_يكستينسيون": "moviepy.tools.find_extension",
    "موفي_باي_تولس_ديبريكاتيد_فيرسيون_من": "moviepy.tools.deprecated_version_of",
    "موفي_باي_تولس_سوبروسيس_استدعاء": "moviepy.tools.subprocess_call",
    "موفي_باي_تولس_فمبيج_يسكاب_فيلينام": "moviepy.tools.ffmpeg_escape_filename",
    "موفي_باي_تولس_كروس_بلاتفورم_بوبين_بارامس": "moviepy.tools.cross_platform_popen_params",
    "موفي_باي_تولس_كومبوت_بوسيتيون": "moviepy.tools.compute_position",
    "موفي_باي_تولس_كونفيرت_إلى_ثوانٍ": "moviepy.tools.convert_to_seconds",
    "موفي_باي_تولس_نو_ديسبلي_افيلابل": "moviepy.tools.no_display_available",
    "موفي_باي_ديكوراتورس_بريبروسيس_ارجس": "moviepy.decorators.preprocess_args",
    "موفي_باي_ديكوراتورس_كونفيرت_باراميتير_إلى_ثوانٍ": "moviepy.decorators.convert_parameter_to_seconds",
    "موفي_باي_ديكوراتورس_كونفيرت_مسار_إلى_نص": "moviepy.decorators.convert_path_to_string",
    "موفي_باي_ديكوراتورس_وس_كليب_فبس_حسب_افتراضي": "moviepy.decorators.use_clip_fps_by_default",
    "موفي_باي_فيديو_تولس_دراوينج_سيركل": "moviepy.video.tools.drawing.circle",
    "موفي_باي_فيديو_تولس_دراوينج_كولور_جرادينت": "moviepy.video.tools.drawing.color_gradient",
    "موفي_باي_فيديو_تولس_دراوينج_كولور_قسّم": "moviepy.video.tools.drawing.color_split",
    "موفي_باي_فيديو_تولس_سوبتيتليس_سوبتيتليس_كليب": "moviepy.video.tools.subtitles.SubtitlesClip",
    "موفي_باي_فيديو_تولس_سوبتيتليس_سوبتيتليس_كليب_اكتب_سرت": "moviepy.video.tools.subtitles.SubtitlesClip.write_srt",
    "موفي_باي_فيديو_تولس_سوبتيتليس_سوبتيتليس_كليب_طابق_يكسبر": "moviepy.video.tools.subtitles.SubtitlesClip.match_expr",
    "موفي_باي_فيديو_تولس_سوبتيتليس_سوبتيتليس_كليب_ين_سوبكليب": "moviepy.video.tools.subtitles.SubtitlesClip.in_subclip",
    "موفي_باي_فيديو_تولس_سوبتيتليس_ملف_إلى_سوبتيتليس": "moviepy.video.tools.subtitles.file_to_subtitles",
    "موفي_باي_فيديو_تولس_كريديتس_كريديتس_كليب": "moviepy.video.tools.credits.CreditsClip",
    "موفي_باي_فيديو_تولس_كوتس_جد_فيديو_بيريود": "moviepy.video.tools.cuts.find_video_period",
    "موفي_باي_فيديو_تولس_كوتس_ديتيكت_سينيس": "moviepy.video.tools.cuts.detect_scenes",
    "موفي_باي_فيديو_تولس_كوتس_فراميس_طابق": "moviepy.video.tools.cuts.FramesMatch",
    "موفي_باي_فيديو_تولس_كوتس_فراميس_مطابقات": "moviepy.video.tools.cuts.FramesMatches",
    "موفي_باي_فيديو_تولس_كوتس_فراميس_مطابقات_اكتب_جيفس": "moviepy.video.tools.cuts.FramesMatches.write_gifs",
    "موفي_باي_فيديو_تولس_كوتس_فراميس_مطابقات_بيست": "moviepy.video.tools.cuts.FramesMatches.best",
    "موفي_باي_فيديو_تولس_كوتس_فراميس_مطابقات_حمّل": "moviepy.video.tools.cuts.FramesMatches.load",
    "موفي_باي_فيديو_تولس_كوتس_فراميس_مطابقات_ساف": "moviepy.video.tools.cuts.FramesMatches.save",
    "موفي_باي_فيديو_تولس_كوتس_فراميس_مطابقات_سيليكت_سينيس": "moviepy.video.tools.cuts.FramesMatches.select_scenes",
    "موفي_باي_فيديو_تولس_كوتس_فراميس_مطابقات_صفّي": "moviepy.video.tools.cuts.FramesMatches.filter",
    "موفي_باي_فيديو_تولس_كوتس_فراميس_مطابقات_فروم_كليب": "moviepy.video.tools.cuts.FramesMatches.from_clip",
    "موفي_باي_فيديو_تولس_ينتيربولاتورس_تراجيكتوري": "moviepy.video.tools.interpolators.Trajectory",
    "موفي_باي_فيديو_تولس_ينتيربولاتورس_تراجيكتوري_إلى_ملف": "moviepy.video.tools.interpolators.Trajectory.to_file",
    "موفي_باي_فيديو_تولس_ينتيربولاتورس_تراجيكتوري_ادكس": "moviepy.video.tools.interpolators.Trajectory.addx",
    "موفي_باي_فيديو_تولس_ينتيربولاتورس_تراجيكتوري_ادي": "moviepy.video.tools.interpolators.Trajectory.addy",
    "موفي_باي_فيديو_تولس_ينتيربولاتورس_تراجيكتوري_تكسي": "moviepy.video.tools.interpolators.Trajectory.txy",
    "موفي_باي_فيديو_تولس_ينتيربولاتورس_تراجيكتوري_حدّث_ينتيربولاتورس": "moviepy.video.tools.interpolators.Trajectory.update_interpolators",
    "موفي_باي_فيديو_تولس_ينتيربولاتورس_تراجيكتوري_حمّل_قائمة": "moviepy.video.tools.interpolators.Trajectory.load_list",
    "موفي_باي_فيديو_تولس_ينتيربولاتورس_تراجيكتوري_ساف_قائمة": "moviepy.video.tools.interpolators.Trajectory.save_list",
    "موفي_باي_فيديو_تولس_ينتيربولاتورس_تراجيكتوري_فروم_ملف": "moviepy.video.tools.interpolators.Trajectory.from_file",
    "موفي_باي_فيديو_تولس_ينتيربولاتورس_ينتيربولاتور": "moviepy.video.tools.interpolators.Interpolator",
    "موفي_باي_فيديو_فيديو_كليب_بيانات_فيديو_كليب": "moviepy.video.VideoClip.DataVideoClip",
    "موفي_باي_فيديو_فيديو_كليب_بيتماب_كليب": "moviepy.video.VideoClip.BitmapClip",
    "موفي_باي_فيديو_فيديو_كليب_بيتماب_كليب_إلى_بيتماب": "moviepy.video.VideoClip.BitmapClip.to_bitmap",
    "موفي_باي_فيديو_فيديو_كليب_فيديو_كليب": "moviepy.video.VideoClip.VideoClip",
    "موفي_باي_فيديو_فيديو_كليب_فيديو_كليب_إلى_RGB": "moviepy.video.VideoClip.VideoClip.to_RGB",
    "موفي_باي_فيديو_فيديو_كليب_فيديو_كليب_إلى_ماسك": "moviepy.video.VideoClip.VideoClip.to_mask",
    "موفي_باي_فيديو_فيديو_كليب_فيديو_كليب_إلى_يماج_كليب": "moviepy.video.VideoClip.VideoClip.to_ImageClip",
    "موفي_باي_فيديو_فيديو_كليب_فيديو_كليب_اكتب_جيف": "moviepy.video.VideoClip.VideoClip.write_gif",
    "موفي_باي_فيديو_فيديو_كليب_فيديو_كليب_اكتب_فيديوفيل": "moviepy.video.VideoClip.VideoClip.write_videofile",
    "موفي_باي_فيديو_فيديو_كليب_فيديو_كليب_اكتب_يماجيس_تسلسل": "moviepy.video.VideoClip.VideoClip.write_images_sequence",
    "موفي_باي_فيديو_فيديو_كليب_فيديو_كليب_انسخ": "moviepy.video.VideoClip.VideoClip.copy",
    "موفي_باي_فيديو_فيديو_كليب_فيديو_كليب_بريفيو": "moviepy.video.VideoClip.VideoClip.preview",
    "موفي_باي_فيديو_فيديو_كليب_فيديو_كليب_ديسبلي_ين_نوتيبوك": "moviepy.video.VideoClip.VideoClip.display_in_notebook",
    "موفي_باي_فيديو_فيديو_كليب_فيديو_كليب_روتاتيد": "moviepy.video.VideoClip.VideoClip.rotated",
    "موفي_باي_فيديو_فيديو_كليب_فيديو_كليب_ريسيزيد": "moviepy.video.VideoClip.VideoClip.resized",
    "موفي_باي_فيديو_فيديو_كليب_فيديو_كليب_ساف_فرام": "moviepy.video.VideoClip.VideoClip.save_frame",
    "موفي_باي_فيديو_فيديو_كليب_فيديو_كليب_شو": "moviepy.video.VideoClip.VideoClip.show",
    "موفي_باي_فيديو_فيديو_كليب_فيديو_كليب_فيل_اري": "moviepy.video.VideoClip.VideoClip.fill_array",
    "موفي_باي_فيديو_فيديو_كليب_فيديو_كليب_كروبيد": "moviepy.video.VideoClip.VideoClip.cropped",
    "موفي_باي_فيديو_فيديو_كليب_فيديو_كليب_كومبوس_عند": "moviepy.video.VideoClip.VideoClip.compose_on",
    "موفي_باي_فيديو_فيديو_كليب_فيديو_كليب_كومبوس_ماسك": "moviepy.video.VideoClip.VideoClip.compose_mask",
    "موفي_باي_فيديو_فيديو_كليب_فيديو_كليب_ويث_اوديو": "moviepy.video.VideoClip.VideoClip.with_audio",
    "موفي_باي_فيديو_فيديو_كليب_فيديو_كليب_ويث_باكجراوند_كولور": "moviepy.video.VideoClip.VideoClip.with_background_color",
    "موفي_باي_فيديو_فيديو_كليب_فيديو_كليب_ويث_بوسيتيون": "moviepy.video.VideoClip.VideoClip.with_position",
    "موفي_باي_فيديو_فيديو_كليب_فيديو_كليب_ويث_لير_فهرس": "moviepy.video.VideoClip.VideoClip.with_layer_index",
    "موفي_باي_فيديو_فيديو_كليب_فيديو_كليب_ويث_ماسك": "moviepy.video.VideoClip.VideoClip.with_mask",
    "موفي_باي_فيديو_فيديو_كليب_فيديو_كليب_ويث_وباسيتي": "moviepy.video.VideoClip.VideoClip.with_opacity",
    "موفي_باي_فيديو_فيديو_كليب_فيديو_كليب_ويث_وبداتيد_فرام_فونكتيون": "moviepy.video.VideoClip.VideoClip.with_updated_frame_function",
    "موفي_باي_فيديو_فيديو_كليب_فيديو_كليب_ويث_يفيكتس_عند_سوبكليب": "moviepy.video.VideoClip.VideoClip.with_effects_on_subclip",
    "موفي_باي_فيديو_فيديو_كليب_فيديو_كليب_ويثاوت_اوديو": "moviepy.video.VideoClip.VideoClip.without_audio",
    "موفي_باي_فيديو_فيديو_كليب_فيديو_كليب_ويثاوت_ماسك": "moviepy.video.VideoClip.VideoClip.without_mask",
    "موفي_باي_فيديو_فيديو_كليب_فيديو_كليب_يماج_ترانسفورم": "moviepy.video.VideoClip.VideoClip.image_transform",
    "موفي_باي_فيديو_فيديو_كليب_كولور_كليب": "moviepy.video.VideoClip.ColorClip",
    "موفي_باي_فيديو_فيديو_كليب_نص_كليب": "moviepy.video.VideoClip.TextClip",
    "موفي_باي_فيديو_فيديو_كليب_وبداتيد_فيديو_كليب": "moviepy.video.VideoClip.UpdatedVideoClip",
    "موفي_باي_فيديو_فيديو_كليب_يماج_كليب": "moviepy.video.VideoClip.ImageClip",
    "موفي_باي_فيديو_فيديو_كليب_يماج_كليب_ترانسفورم": "moviepy.video.VideoClip.ImageClip.transform",
    "موفي_باي_فيديو_فيديو_كليب_يماج_كليب_وقت_ترانسفورم": "moviepy.video.VideoClip.ImageClip.time_transform",
    "موفي_باي_فيديو_فيديو_كليب_يماج_كليب_يماج_ترانسفورم": "moviepy.video.VideoClip.ImageClip.image_transform",
    "موفي_باي_فيديو_كومبوسيتينج_كومبوسيت_فيديو_كليب_كليبس_اري": "moviepy.video.compositing.CompositeVideoClip.clips_array",
    "موفي_باي_فيديو_كومبوسيتينج_كومبوسيت_فيديو_كليب_كومبوسيت_فيديو_كليب": "moviepy.video.compositing.CompositeVideoClip.CompositeVideoClip",
    "موفي_باي_فيديو_كومبوسيتينج_كومبوسيت_فيديو_كليب_كومبوسيت_فيديو_كليب_أغلق": "moviepy.video.compositing.CompositeVideoClip.CompositeVideoClip.close",
    "موفي_باي_فيديو_كومبوسيتينج_كومبوسيت_فيديو_كليب_كومبوسيت_فيديو_كليب_بلينج_كليبس": "moviepy.video.compositing.CompositeVideoClip.CompositeVideoClip.playing_clips",
    "موفي_باي_فيديو_كومبوسيتينج_كومبوسيت_فيديو_كليب_كومبوسيت_فيديو_كليب_فرام_فونكتيون": "moviepy.video.compositing.CompositeVideoClip.CompositeVideoClip.frame_function",
    "موفي_باي_فيديو_كومبوسيتينج_كومبوسيت_فيديو_كليب_كونكاتينات_فيديوكليبس": "moviepy.video.compositing.CompositeVideoClip.concatenate_videoclips",
    "موفي_باي_فيديو_يو_جيف_وريتيرس_اكتب_جيف_ويث_يماجيو": "moviepy.video.io.gif_writers.write_gif_with_imageio",
    "موفي_باي_فيديو_يو_ديسبلي_ين_نوتيبوك_HTML2": "moviepy.video.io.display_in_notebook.HTML2",
    "موفي_باي_فيديو_يو_ديسبلي_ين_نوتيبوك_ديسبلي_ين_نوتيبوك": "moviepy.video.io.display_in_notebook.display_in_notebook",
    "موفي_باي_فيديو_يو_ديسبلي_ين_نوتيبوك_هتمل_يمبيد": "moviepy.video.io.display_in_notebook.html_embed",
    "موفي_باي_فيديو_يو_فبلي_بريفيوير_فبلي_بريفيو_فيديو": "moviepy.video.io.ffplay_previewer.ffplay_preview_video",
    "موفي_باي_فيديو_يو_فبلي_بريفيوير_فبلي_فيديو_بريفيوير": "moviepy.video.io.ffplay_previewer.FFPLAY_VideoPreviewer",
    "موفي_باي_فيديو_يو_فبلي_بريفيوير_فبلي_فيديو_بريفيوير_أغلق": "moviepy.video.io.ffplay_previewer.FFPLAY_VideoPreviewer.close",
    "موفي_باي_فيديو_يو_فبلي_بريفيوير_فبلي_فيديو_بريفيوير_شو_فرام": "moviepy.video.io.ffplay_previewer.FFPLAY_VideoPreviewer.show_frame",
    "موفي_باي_فيديو_يو_فمبيج_تولس_فبلي_فيرسيون": "moviepy.video.io.ffmpeg_tools.ffplay_version",
    "موفي_باي_فيديو_يو_فمبيج_تولس_فمبيج_ريسيز": "moviepy.video.io.ffmpeg_tools.ffmpeg_resize",
    "موفي_باي_فيديو_يو_فمبيج_تولس_فمبيج_ستابيليز_فيديو": "moviepy.video.io.ffmpeg_tools.ffmpeg_stabilize_video",
    "موفي_باي_فيديو_يو_فمبيج_تولس_فمبيج_فيرسيون": "moviepy.video.io.ffmpeg_tools.ffmpeg_version",
    "موفي_باي_فيديو_يو_فمبيج_تولس_فمبيج_ميرج_فيديو_اوديو": "moviepy.video.io.ffmpeg_tools.ffmpeg_merge_video_audio",
    "موفي_باي_فيديو_يو_فمبيج_تولس_فمبيج_يكستراكت_اوديو": "moviepy.video.io.ffmpeg_tools.ffmpeg_extract_audio",
    "موفي_باي_فيديو_يو_فمبيج_تولس_فمبيج_يكستراكت_سوبكليب": "moviepy.video.io.ffmpeg_tools.ffmpeg_extract_subclip",
    "موفي_باي_فيديو_يو_فمبيج_ريدير_F_فمبيج_ينفوس_بارسير": "moviepy.video.io.ffmpeg_reader.FFmpegInfosParser",
    "موفي_باي_فيديو_يو_فمبيج_ريدير_F_فمبيج_ينفوس_بارسير_بارس": "moviepy.video.io.ffmpeg_reader.FFmpegInfosParser.parse",
    "موفي_باي_فيديو_يو_فمبيج_ريدير_F_فمبيج_ينفوس_بارسير_بارس_اوديو_تدفق_بيانات": "moviepy.video.io.ffmpeg_reader.FFmpegInfosParser.parse_audio_stream_data",
    "موفي_باي_فيديو_يو_فمبيج_ريدير_F_فمبيج_ينفوس_بارسير_بارس_بيانات_حسب_تدفق_نوع": "moviepy.video.io.ffmpeg_reader.FFmpegInfosParser.parse_data_by_stream_type",
    "موفي_باي_فيديو_يو_فمبيج_ريدير_F_فمبيج_ينفوس_بارسير_بارس_تبر": "moviepy.video.io.ffmpeg_reader.FFmpegInfosParser.parse_tbr",
    "موفي_باي_فيديو_يو_فمبيج_ريدير_F_فمبيج_ينفوس_بارسير_بارس_دوراتيون": "moviepy.video.io.ffmpeg_reader.FFmpegInfosParser.parse_duration",
    "موفي_باي_فيديو_يو_فمبيج_ريدير_F_فمبيج_ينفوس_بارسير_بارس_فبس": "moviepy.video.io.ffmpeg_reader.FFmpegInfosParser.parse_fps",
    "موفي_باي_فيديو_يو_فمبيج_ريدير_F_فمبيج_ينفوس_بارسير_بارس_فيديو_تدفق_بيانات": "moviepy.video.io.ffmpeg_reader.FFmpegInfosParser.parse_video_stream_data",
    "موفي_باي_فيديو_يو_فمبيج_ريدير_F_فمبيج_ينفوس_بارسير_بارس_ميتاداتا_فيلد_قيمة": "moviepy.video.io.ffmpeg_reader.FFmpegInfosParser.parse_metadata_field_value",
    "موفي_باي_فيديو_يو_فمبيج_ريدير_F_فمبيج_ينفوس_بارسير_فيديو_ميتاداتا_نوع_كاستينج": "moviepy.video.io.ffmpeg_reader.FFmpegInfosParser.video_metadata_type_casting",
    "موفي_باي_فيديو_يو_فمبيج_ريدير_فمبيج_اقرأ_يماج": "moviepy.video.io.ffmpeg_reader.ffmpeg_read_image",
    "موفي_باي_فيديو_يو_فمبيج_ريدير_فمبيج_بارس_ينفوس": "moviepy.video.io.ffmpeg_reader.ffmpeg_parse_infos",
    "موفي_باي_فيديو_يو_فمبيج_ريدير_فمبيج_فيديو_ريدير": "moviepy.video.io.ffmpeg_reader.FFMPEG_VideoReader",
    "موفي_باي_فيديو_يو_فمبيج_ريدير_فمبيج_فيديو_ريدير_أغلق": "moviepy.video.io.ffmpeg_reader.FFMPEG_VideoReader.close",
    "موفي_باي_فيديو_يو_فمبيج_ريدير_فمبيج_فيديو_ريدير_اقرأ_فرام": "moviepy.video.io.ffmpeg_reader.FFMPEG_VideoReader.read_frame",
    "موفي_باي_فيديو_يو_فمبيج_ريدير_فمبيج_فيديو_ريدير_جلب_فرام": "moviepy.video.io.ffmpeg_reader.FFMPEG_VideoReader.get_frame",
    "موفي_باي_فيديو_يو_فمبيج_ريدير_فمبيج_فيديو_ريدير_جلب_فرام_رقم": "moviepy.video.io.ffmpeg_reader.FFMPEG_VideoReader.get_frame_number",
    "موفي_باي_فيديو_يو_فمبيج_ريدير_فمبيج_فيديو_ريدير_سكيب_فراميس": "moviepy.video.io.ffmpeg_reader.FFMPEG_VideoReader.skip_frames",
    "موفي_باي_فيديو_يو_فمبيج_ريدير_فمبيج_فيديو_ريدير_ينيتياليز": "moviepy.video.io.ffmpeg_reader.FFMPEG_VideoReader.initialize",
    "موفي_باي_فيديو_يو_فمبيج_وريتير_فمبيج_اكتب_فيديو": "moviepy.video.io.ffmpeg_writer.ffmpeg_write_video",
    "موفي_باي_فيديو_يو_فمبيج_وريتير_فمبيج_اكتب_يماج": "moviepy.video.io.ffmpeg_writer.ffmpeg_write_image",
    "موفي_باي_فيديو_يو_فمبيج_وريتير_فمبيج_فيديو_وريتير": "moviepy.video.io.ffmpeg_writer.FFMPEG_VideoWriter",
    "موفي_باي_فيديو_يو_فمبيج_وريتير_فمبيج_فيديو_وريتير_أغلق": "moviepy.video.io.ffmpeg_writer.FFMPEG_VideoWriter.close",
    "موفي_باي_فيديو_يو_فمبيج_وريتير_فمبيج_فيديو_وريتير_اكتب_فرام": "moviepy.video.io.ffmpeg_writer.FFMPEG_VideoWriter.write_frame",
    "موفي_باي_فيديو_يو_فيديو_ملف_كليب_فيديو_ملف_كليب": "moviepy.video.io.VideoFileClip.VideoFileClip",
    "موفي_باي_فيديو_يو_فيديو_ملف_كليب_فيديو_ملف_كليب_أغلق": "moviepy.video.io.VideoFileClip.VideoFileClip.close",
    "موفي_باي_فيديو_يو_يماج_تسلسل_كليب_يماج_تسلسل_كليب": "moviepy.video.io.ImageSequenceClip.ImageSequenceClip",
    "موفي_باي_كليب_كليب": "moviepy.Clip.Clip",
    "موفي_باي_كليب_كليب_أغلق": "moviepy.Clip.Clip.close",
    "موفي_باي_كليب_كليب_انسخ": "moviepy.Clip.Clip.copy",
    "موفي_باي_كليب_كليب_ترانسفورم": "moviepy.Clip.Clip.transform",
    "موفي_باي_كليب_كليب_تكرار_فراميس": "moviepy.Clip.Clip.iter_frames",
    "موفي_باي_كليب_كليب_جلب_فرام": "moviepy.Clip.Clip.get_frame",
    "موفي_باي_كليب_كليب_سوبكليبيد": "moviepy.Clip.Clip.subclipped",
    "موفي_باي_كليب_كليب_هل_بلينج": "moviepy.Clip.Clip.is_playing",
    "موفي_باي_كليب_كليب_وقت_ترانسفورم": "moviepy.Clip.Clip.time_transform",
    "موفي_باي_كليب_كليب_ويث_بدء": "moviepy.Clip.Clip.with_start",
    "موفي_باي_كليب_كليب_ويث_دوراتيون": "moviepy.Clip.Clip.with_duration",
    "موفي_باي_كليب_كليب_ويث_سبيد_سكاليد": "moviepy.Clip.Clip.with_speed_scaled",
    "موفي_باي_كليب_كليب_ويث_سيكتيون_كوت_اوت": "moviepy.Clip.Clip.with_section_cut_out",
    "موفي_باي_كليب_كليب_ويث_فبس": "moviepy.Clip.Clip.with_fps",
    "موفي_باي_كليب_كليب_ويث_فولوم_سكاليد": "moviepy.Clip.Clip.with_volume_scaled",
    "موفي_باي_كليب_كليب_ويث_ميمويز": "moviepy.Clip.Clip.with_memoize",
    "موفي_باي_كليب_كليب_ويث_نهاية": "moviepy.Clip.Clip.with_end",
    "موفي_باي_كليب_كليب_ويث_هل_ماسك": "moviepy.Clip.Clip.with_is_mask",
    "موفي_باي_كليب_كليب_ويث_وبداتيد_فرام_فونكتيون": "moviepy.Clip.Clip.with_updated_frame_function",
    "موفي_باي_كليب_كليب_ويث_يفيكتس": "moviepy.Clip.Clip.with_effects",
}

MOVIEPY_CONSTS = {
    "موفي_باي_إعداد_IS_POSIX_OS": "moviepy.config.IS_POSIX_OS",
    "موفي_باي_إعداد_دوتينف": "moviepy.config.DOTENV",
    "موفي_باي_إعداد_فبلي_بيناري": "moviepy.config.FFPLAY_BINARY",
    "موفي_باي_إعداد_فمبيج_بيناري": "moviepy.config.FFMPEG_BINARY",
    "موفي_باي_اوديو_يو_ريديرس_فمبيج_بيناري": "moviepy.audio.io.readers.FFMPEG_BINARY",
    "موفي_باي_اوديو_يو_فبلي_اوديوبريفيوير_فبلي_بيناري": "moviepy.audio.io.ffplay_audiopreviewer.FFPLAY_BINARY",
    "موفي_باي_اوديو_يو_فمبيج_اوديوريتير_فمبيج_بيناري": "moviepy.audio.io.ffmpeg_audiowriter.FFMPEG_BINARY",
    "موفي_باي_تولس_OS_NAME": "moviepy.tools.OS_NAME",
    "موفي_باي_فيديو_فيديو_كليب_TYPE_تشيكينج": "moviepy.video.VideoClip.TYPE_CHECKING",
    "موفي_باي_فيديو_يو_فبلي_بريفيوير_فبلي_بيناري": "moviepy.video.io.ffplay_previewer.FFPLAY_BINARY",
    "موفي_باي_فيديو_يو_فمبيج_تولس_فبلي_بيناري": "moviepy.video.io.ffmpeg_tools.FFPLAY_BINARY",
    "موفي_باي_فيديو_يو_فمبيج_تولس_فمبيج_بيناري": "moviepy.video.io.ffmpeg_tools.FFMPEG_BINARY",
    "موفي_باي_فيديو_يو_فمبيج_ريدير_فمبيج_بيناري": "moviepy.video.io.ffmpeg_reader.FFMPEG_BINARY",
    "موفي_باي_فيديو_يو_فمبيج_وريتير_فمبيج_بيناري": "moviepy.video.io.ffmpeg_writer.FFMPEG_BINARY",
    "موفي_باي_كليب_TYPE_تشيكينج": "moviepy.Clip.TYPE_CHECKING",
}

IMPORT_MODULES = ['moviepy', 'moviepy.Clip', 'moviepy.Effect', 'moviepy.audio.AudioClip', 'moviepy.audio.fx.AudioDelay', 'moviepy.audio.fx.AudioFadeIn', 'moviepy.audio.fx.AudioFadeOut', 'moviepy.audio.fx.AudioLoop', 'moviepy.audio.fx.AudioNormalize', 'moviepy.audio.fx.MultiplyStereoVolume', 'moviepy.audio.fx.MultiplyVolume', 'moviepy.audio.io.AudioFileClip', 'moviepy.audio.io.ffmpeg_audiowriter', 'moviepy.audio.io.ffplay_audiopreviewer', 'moviepy.audio.io.readers', 'moviepy.audio.tools.cuts', 'moviepy.config', 'moviepy.decorators', 'moviepy.tools', 'moviepy.video.VideoClip', 'moviepy.video.compositing.CompositeVideoClip', 'moviepy.video.fx.AccelDecel', 'moviepy.video.fx.BlackAndWhite', 'moviepy.video.fx.Blink', 'moviepy.video.fx.Crop', 'moviepy.video.fx.CrossFadeIn', 'moviepy.video.fx.CrossFadeOut', 'moviepy.video.fx.EvenSize', 'moviepy.video.fx.FadeIn', 'moviepy.video.fx.FadeOut', 'moviepy.video.fx.Freeze', 'moviepy.video.fx.FreezeRegion', 'moviepy.video.fx.GammaCorrection', 'moviepy.video.fx.HeadBlur', 'moviepy.video.fx.InvertColors', 'moviepy.video.fx.Loop', 'moviepy.video.fx.LumContrast', 'moviepy.video.fx.MakeLoopable', 'moviepy.video.fx.Margin', 'moviepy.video.fx.MaskColor', 'moviepy.video.fx.MasksAnd', 'moviepy.video.fx.MasksOr', 'moviepy.video.fx.MirrorX', 'moviepy.video.fx.MirrorY', 'moviepy.video.fx.MultiplyColor', 'moviepy.video.fx.MultiplySpeed', 'moviepy.video.fx.Painting', 'moviepy.video.fx.Resize', 'moviepy.video.fx.Rotate', 'moviepy.video.fx.Scroll', 'moviepy.video.fx.SlideIn', 'moviepy.video.fx.SlideOut', 'moviepy.video.fx.SuperSample', 'moviepy.video.fx.TimeMirror', 'moviepy.video.fx.TimeSymmetrize', 'moviepy.video.io.ImageSequenceClip', 'moviepy.video.io.VideoFileClip', 'moviepy.video.io.display_in_notebook', 'moviepy.video.io.ffmpeg_reader', 'moviepy.video.io.ffmpeg_tools', 'moviepy.video.io.ffmpeg_writer', 'moviepy.video.io.ffplay_previewer', 'moviepy.video.io.gif_writers', 'moviepy.video.tools.credits', 'moviepy.video.tools.cuts', 'moviepy.video.tools.drawing', 'moviepy.video.tools.interpolators', 'moviepy.video.tools.subtitles']
IMPORT_CHECK = r"(?<![\w.])(?:moviepy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MOVIEPY_HELP = [
    "# moviepy - تحرير الفيديو",
]

_MOVIEPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _moviepy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MOVIEPY_CONSTS:
        return MOVIEPY_CONSTS[word]
    if word in MOVIEPY_FUNCS:
        return MOVIEPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MOVIEPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MOVIEPY_TOKEN.sub(_moviepy_replace, text)
