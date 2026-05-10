import os
import sys
from moviepy import (
    ImageClip, 
    TextClip, 
    CompositeVideoClip, 
    AudioFileClip, 
    ColorClip
)

def create_tiktok_clip():
    # File Paths
    input_image = os.path.join("input", "product.jpg")
    input_audio = os.path.join("output", "output.mp3")
    output_video = os.path.join("output", "final.mp4")

    # 1. Validation
    if not os.path.exists(input_image):
        print(f"Error: ไม่พบไฟล์รูปภาพที่ {input_image}")
        print("กรุณาวางไฟล์ product.jpg ในโฟลเดอร์ input/")
        return

    if not os.path.exists(input_audio):
        print(f"Error: ไม่พบไฟล์เสียงที่ {input_audio}")
        print("กรุณารัน python test_tts.py ก่อน")
        return

    try:
        print("กำลังเริ่มสร้างคลิป...")
        
        # 2. Load Audio
        audio = AudioFileClip(input_audio)
        duration = audio.duration

        # 3. Create Background (Black, 1080x1920)
        bg = ColorClip(size=(1080, 1920), color=(0, 0, 0)).with_duration(duration)

        # 4. Process Product Image
        # resize to fit width (1080) while maintaining aspect ratio
        img_clip = (ImageClip(input_image)
                    .with_duration(duration)
                    .resized(width=900) # Padding slightly from edges
                    .with_position("center"))

        # 5. Create Text Clip
        # Note: MoviePy requires ImageMagick installed for TextClip
        try:
            txt_clip = (TextClip(text="สินค้ากำลังมาแรงใน TikTok", 
                                font_size=70, 
                                color='white', 
                                font='Arial-Bold') # Use a standard font
                        .with_duration(duration)
                        .with_position(("center", 1600))) # Bottom area
        except Exception as e:
            print(f"Warning: ไม่สามารถสร้าง TextClip ได้ (อาจจะไม่ได้ติดตั้ง ImageMagick): {e}")
            txt_clip = None

        # 6. Composite
        clips = [bg, img_clip]
        if txt_clip:
            clips.append(txt_clip)
            
        final_video = CompositeVideoClip(clips, size=(1080, 1920))
        final_video = final_video.with_audio(audio)

        # 7. Write File
        final_video.write_videofile(output_video, fps=30, codec="libx264", audio_codec="aac")
        print(f"สร้างวิดีโอสำเร็จ: {output_video}")

    except Exception as e:
        print(f"เกิดข้อผิดพลาดระหว่างสร้างวิดีโอ: {e}")

if __name__ == "__main__":
    create_tiktok_clip()
