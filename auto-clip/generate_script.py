import json
import os
import urllib.request
import urllib.error

def generate_script():
    input_path = "input/product.txt"
    output_dir = "output"
    output_path = os.path.join(output_dir, "script.json")
    raw_output_path = os.path.join(output_dir, "script_raw.txt")

    # 1. ตรวจสอบว่า input/product.txt มีอยู่หรือไม่
    if not os.path.exists(input_path):
        print(f"Error: ไม่พบไฟล์ข้อมูลสินค้าที่ {input_path}")
        return

    # อ่านข้อมูลสินค้า
    try:
        with open(input_path, "r", encoding="utf-8") as f:
            product_info = f.read().strip()
    except Exception as e:
        print(f"Error: ไม่สามารถอ่านไฟล์ได้: {e}")
        return

    # 2. ตรวจสอบและสร้างโฟลเดอร์ output ถ้าไม่มี
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    # 3. เรียกใช้งาน Ollama API
    url = "http://localhost:11434/api/generate"
    model = "qwen2.5-coder:3b"
    
    prompt = f"""
สร้างสคริปต์ TikTok Affiliate ภาษาไทยจากข้อมูลนี้:
{product_info}

เงื่อนไข:
1. hook แรง, voiceover 15-25 วิ, 3-5 scenes
2. effect: zoom_in, fade, shake
3. ตอบกลับเป็น JSON เท่านั้น รูปแบบ:
{{
  "hook": "...",
  "voiceover": "...",
  "caption": "...",
  "hashtags": ["...", "..."],
  "scenes": [
    {{
      "text": "...",
      "duration": 3,
      "effect": "zoom_in"
    }}
  ]
}}
"""

    data = {
        "model": model,
        "prompt": prompt,
        "stream": False,
        "format": "json"
    }

    print(f"กำลังติดต่อ Ollama (Model: {model})...")

    try:
        req = urllib.request.Request(
            url, 
            data=json.dumps(data).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST"
        )
        
        with urllib.request.urlopen(req, timeout=300) as response:
            res_body = response.read().decode("utf-8")
            res_json = json.loads(res_body)
            raw_response = res_json.get("response", "")

            try:
                # ตรวจสอบว่าเป็น JSON ที่ถูกต้อง
                script_data = json.loads(raw_response)
                
                # บันทึกไฟล์ script.json
                with open(output_path, "w", encoding="utf-8") as f:
                    json.dump(script_data, f, ensure_ascii=False, indent=2)
                
                print(f"\nSuccess: บันทึกสคริปต์ไปที่ {output_path}")
                print("-" * 30)
                print(json.dumps(script_data, ensure_ascii=False, indent=2))
                print("-" * 30)

            except json.JSONDecodeError:
                # ถ้า Parse JSON ไม่ได้ ให้บันทึกดิบไว้
                with open(raw_output_path, "w", encoding="utf-8") as f:
                    f.write(raw_response)
                print(f"Error: ไม่สามารถแปลงผลลัพธ์เป็น JSON ได้ บันทึกไฟล์ดิบไปที่ {raw_output_path}")
                print("Raw Response content:")
                print(raw_response)

    except urllib.error.URLError as e:
        print("Error: ไม่สามารถเชื่อมต่อกับ Ollama ได้ กรุณาเปิด ollama serve")
    except Exception as e:
        print(f"Error: เกิดข้อผิดพลาดที่ไม่คาดคิด: {e}")

if __name__ == "__main__":
    generate_script()
