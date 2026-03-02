from transformers import AutoTokenizer, AutoModelForCausalLM
import torch

MODEL_PATH = "models/MPT-7B-Instruct/mosaicml-mpt-7b-instruct-Q4_1"

class LLMClient:
    def __init__(self):
        print(" Loading tokenizer...")
        self.tokenizer = AutoTokenizer.from_pretrained(MODEL_PATH, trust_remote_code=True)

        print(" Loading quantized MPT model...")
        self.model = AutoModelForCausalLM.from_pretrained(
            MODEL_PATH,
            trust_remote_code=True,
            torch_dtype=torch.float16,
            device_map="auto"
        )

    def generate(self, prompt: str):
        inputs = self.tokenizer(prompt, return_tensors="pt").to(self.model.device)

        outputs = self.model.generate(
            **inputs,
            max_new_tokens=200,
            temperature=0.5,
            top_p=0.9,
            do_sample=True
        )

        response = self.tokenizer.decode(outputs[0], skip_special_tokens=True)

        if prompt in response:
            response = response.replace(prompt, "").strip()

        return response