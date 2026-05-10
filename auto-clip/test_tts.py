import asyncio
import edge_tts
import os

TEXT = "สวัสดีค่ะ นี่คือเสียงทดสอบสำหรับระบบ TikTok Auto Clip Generator"
VOICE = "th-TH-PremwadeeNeural"
OUTPUT_DIR = "output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "output.mp3")

async def generate_tts():
    # Ensure output directory exists
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)
        print(f"Created directory: {OUTPUT_DIR}")

    communicate = edge_tts.Communicate(TEXT, VOICE)
    await communicate.save(OUTPUT_FILE)
    print(f"TTS generated and saved to {OUTPUT_FILE}")

if __name__ == "__main__":
    asyncio.run(generate_tts())
