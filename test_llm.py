from transformers import AutoModelForCausalLM, AutoTokenizer
import torch

MODEL_PATH = "models/MPT-7B-Instruct"

print(" Loading tokenizer...")
tokenizer = AutoTokenizer.from_pretrained(MODEL_PATH)

print(" Loading model... (this may take 20–40 sec)")
model = AutoModelForCausalLM.from_pretrained(
    MODEL_PATH,
    device_map="auto",
    torch_dtype=torch.float16
)

print(" Model loaded! Generating response...")

prompt = "Hello, how are you?"
inputs = tokenizer(prompt, return_tensors="pt").to(model.device)

output = model.generate(
    **inputs,
    max_new_tokens=50,
    temperature=0.7
)

print("\n Model Response:")
print(tokenizer.decode(output[0], skip_special_tokens=True))