# app.py (updated)
import torch
from flask import Flask, request, jsonify
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
import os

# ----------------------------------------------------
# Model Directory
# ----------------------------------------------------
MODEL_DIR = "artifacrs/checkpoints/checkpoint-3125"

# ----------------------------------------------------
# Auto-detect device
# ----------------------------------------------------
if torch.cuda.is_available():
    DEVICE = torch.device("cuda")
    print("Using GPU:", torch.cuda.get_device_name(0))
elif torch.backends.mps.is_available():
    DEVICE = torch.device("mps")
    print("Using Apple Silicon GPU (MPS)")
else:
    DEVICE = torch.device("cpu")
    print("Using CPU")

# ----------------------------------------------------
# Load tokenizer & model
# ----------------------------------------------------
print(f"Loading model from {MODEL_DIR}...")
tokenizer = AutoTokenizer.from_pretrained(MODEL_DIR)
model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_DIR).to(DEVICE)
model.eval()

app = Flask(__name__)

@app.route('/translate', methods=['POST'])
def translate():
    data = request.get_json(force=True)
    if not data or 'text' not in data:
        return jsonify({'error': 'Missing "text" field'}), 400

    dothraki_sentence = data['text']
    input_text = f"translate Dothraki to English: {dothraki_sentence}"

    inputs = tokenizer(
        input_text,
        return_tensors="pt",
        padding="max_length",
        truncation=True,
        max_length=128
    ).to(DEVICE)

    with torch.no_grad():
        generated_ids = model.generate(
            **inputs,
            max_length=128,
            num_beams=4,
            early_stopping=True
        )

    translation = tokenizer.decode(generated_ids[0], skip_special_tokens=True)

    return jsonify({
        "input": dothraki_sentence,
        "translation": translation
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
# ```(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))