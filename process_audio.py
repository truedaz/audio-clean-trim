import os
import shutil
import moviepy.video.io.VideoFileClip as VideoFileClip
from pydub import AudioSegment
from pydub.silence import split_on_silence
import noisereduce as nr
import numpy as np
import librosa
import soundfile as sf

def process_video(video_path, output_root):
    video_filename = os.path.basename(video_path)
    base_name = os.path.splitext(video_filename)[0]
    folder_name = os.path.join(output_root, base_name)
    
    # Create folder
    if not os.path.exists(folder_name):
        os.makedirs(folder_name)
        print(f"Created folder: {folder_name}")
    
    # Copy video file to folder
    new_video_path = os.path.join(folder_name, video_filename)
    if not os.path.exists(new_video_path):
        shutil.copy2(video_path, new_video_path)
        print(f"Copied {video_filename} to {folder_name}")
    else:
        print(f"{video_filename} already in {folder_name}")

    # Extract audio
    print(f"Extracting audio from {new_video_path}...")
    try:
        video = VideoFileClip.VideoFileClip(new_video_path)
        audio_path = os.path.join(folder_name, "extracted_audio.wav")
        video.audio.write_audiofile(audio_path, logger=None)
        video.close()
    except Exception as e:
        print(f"Error extracting audio: {e}")
        return

    # Remove background noise
    print("Removing background noise...")
    try:
        # Load audio with librosa for noise reduction
        y, sr = librosa.load(audio_path, sr=None)
        
        # Perform noise reduction
        reduced_noise = nr.reduce_noise(y=y, sr=sr)
        
        clean_audio_path = os.path.join(folder_name, "clean_audio.wav")
        sf.write(clean_audio_path, reduced_noise, sr)
        print(f"Saved clean audio to {clean_audio_path}")
        
    except Exception as e:
        print(f"Error in noise reduction: {e}")
        return

    # Split audio into chunks
    print("Splitting audio into chunks...")
    try:
        audio = AudioSegment.from_wav(clean_audio_path)
        
        # Adjust these parameters based on the specific audio characteristics
        chunks = split_on_silence(
            audio,
            min_silence_len=500, # milliseconds
            silence_thresh=-40, # dB
            keep_silence=200 # milliseconds
        )
        
        print(f"Found {len(chunks)} chunks.")
        
        for i, chunk in enumerate(chunks):
            filename = f"{base_name} - {i+1}.wav"
            
            chunk_path = os.path.join(folder_name, filename)
            chunk.export(chunk_path, format="wav")
            print(f"Exported {filename}")
            
    except Exception as e:
        print(f"Error splitting audio: {e}")

def main():
    input_dir = "input"
    output_dir = "output"
    
    if not os.path.exists(input_dir):
        print(f"Input directory '{input_dir}' does not exist.")
        return

    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    video_extensions = ('.mp4', '.mov', '.avi', '.mkv')
    
    files = [f for f in os.listdir(input_dir) if f.lower().endswith(video_extensions)]
    
    if not files:
        print(f"No video files found in '{input_dir}'.")
        return

    for video_file in files:
        video_path = os.path.join(input_dir, video_file)
        
        # Check if already processed
        base_name = os.path.splitext(video_file)[0]
        expected_output_video_path = os.path.join(output_dir, base_name, video_file)
        
        if os.path.exists(expected_output_video_path):
            print(f"Skipping {video_file} - already exists in output.")
            continue

        print(f"Processing {video_file}...")
        process_video(video_path, output_dir)

if __name__ == "__main__":
    main()
