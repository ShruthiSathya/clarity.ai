import requests
import os

# Download pre-trained handwriting model
model_url = "https://github.com/sjvasquez/handwriting-synthesis/raw/master/data/model-29.pt"
model_path = "models/handwriting_model.pt"

os.makedirs("models", exist_ok=True)

print("Downloading handwriting model...")

try:
    response = requests.get(model_url, verify=True, timeout=60)
    response.raise_for_status()
    
    with open(model_path, 'wb') as f:
        f.write(response.content)
    
    print(f"✓ Model saved to {model_path}")
    print(f"✓ File size: {os.path.getsize(model_path) / (1024*1024):.2f} MB")
    
except requests.exceptions.RequestException as e:
    print(f"✗ Error downloading model: {e}")
    print("\nAlternative: You can skip the RNN model for now.")
    print("The basic handwriting generator will work fine for MVP!")