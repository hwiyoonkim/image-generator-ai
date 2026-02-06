import requests
import urllib.parse

# 1. Your Prompt
prompt_text = "A yellow flower"

# 2. This safely turns text into URL format (handles spaces and commas)
safe_prompt = urllib.parse.quote(prompt_text)

# 3. Construct the URL (Notice the /prompt/ in the middle)
image_url = f"https://image.pollinations.ai/prompt/{safe_prompt}"


try:
    print(f"Connecting to: {image_url}")
    print(f"Generating image for: {prompt_text}...")
    
    # 4. Get the image
    response = requests.get(image_url)
    
    if response.status_code == 200:
        # 5. Save the file
        with open("generated_image.png", "wb") as f:
            f.write(response.content)
        print("\n✨ SUCCESS! ✨")
        print("Check your folder for 'generated_image.png'")
    else:
        print(f"Failed. Server said: {response.status_code}")

except Exception as e:
    print(f"\nSomething went wrong: {e}")
