
import asyncio
import os
import edge_tts
from pysubs2 import SSAFile
from pydub import AudioSegment
from moviepy import VideoFileClip, AudioFileClip
from src.config import AVAILABLE_VOICES

async def run_dubbing_process(video_path: str, srt_path: str, voice_key: str, output_filename: str = "video_doblado_es.mp4"):
    """
    Executes the AI dubbing process:
    1. Reads the subtitles.
    2. Generates audio for each subtitle line using Edge TTS.
    3. Adjusts audio speed to match subtitle duration.
    4. Combines audio segments.
    5. Merges the final audio with the original video.
    
    Args:
        video_path (str): Path to the input MP4 video.
        srt_path (str): Path to the input SRT subtitle file.
        voice_key (str): The key name of the voice (e.g., "México (Dalia)").
        output_filename (str): The filename for the output video.
    """
    
    # 1. Load subtitles
    subs = SSAFile.load(srt_path)
    audio_final = AudioSegment.silent(duration=0)
    
    # Get the voice ID from the configuration mapping
    voice_id = AVAILABLE_VOICES.get(voice_key)
    if not voice_id:
        raise ValueError(f"Voice '{voice_key}' not found in configuration.")

    # 2. Process each subtitle line
    for i, line in enumerate(subs):
        duracion_deseada = line.end - line.start
        temp_file = f"temp_{i}.mp3"
        
        # Generate TTS audio
        communicate = edge_tts.Communicate(line.text, voice_id)
        await communicate.save(temp_file)
        
        # Load generated audio
        audio_segmento = AudioSegment.from_mp3(temp_file)
        duracion_real = len(audio_segmento)
        
        # 3. Speed up if necessary to fit the time slot
        if duracion_real > duracion_deseada:
            factor = duracion_real / duracion_deseada
            # pydub's speedup usually works for factors > 1.0 (speeding up)
            audio_segmento = audio_segmento.speedup(playback_speed=factor)
        
        # Calculate necessary silence before this segment
        silencio_necesario = line.start - len(audio_final)
        if silencio_necesario > 0:
            audio_final += AudioSegment.silent(duration=silencio_necesario)
        
        # Append to final audio
        audio_final += audio_segmento
        
        # Clean up temp file immediately
        if os.path.exists(temp_file):
            os.remove(temp_file)

    # 4. Export the complete dubbed audio track
    temp_audio_file = "doblaje_temporal.mp3"
    audio_final.export(temp_audio_file, format="mp3")
    
    # 5. Merge with video using moviepy
    # Use context managers provided by moviepy (if available) or close manually
    try:
        video_clip = VideoFileClip(video_path)
        audio_clip = AudioFileClip(temp_audio_file)
        
        video_final = video_clip.with_audio(audio_clip)
        video_final.write_videofile(output_filename, codec="libx264", audio_codec="aac")
        
        # Close clips to release file handles
        video_final.close() # Though write_videofile might close it, explicit close is safer
        audio_clip.close()
        video_clip.close()
        
    finally:
        # cleanup the temp audio file
        if os.path.exists(temp_audio_file):
            try:
                os.remove(temp_audio_file)
            except Exception:
                pass
