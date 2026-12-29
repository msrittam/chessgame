# from transformers import pipeline
# message="who is dhanushree"
# pipe=pipeline(task="text-generation",model="qwen/qwen3-0.6b")
# messages=[{"role":"user","content":message}]
# output=pipe(messages,tokenizer_encode_kwargs={"enable_thinking": False})
# print(output[0]["generated_text"][-1]["content"])
# The secret to baking a really good cake is combining the perfect balance of ingredients, technique, and a warm, loving atmosphere.
# from transformers import AutoTokenizer, AutoModelForSequenceClassification
# model_name = "bigscience/bloom"
# tokenizer = AutoTokenizer.from_pretrained(model_name)
# model = AutoModelForSequenceClassification.from_pretrained(model_name)
# input_text = "This is text to be processed"
# encoded_text = tokenizer(input_text, truncation=True, padding=True, return_tensors="pt")
# predictions = model(encoded_text)
# print(predictions)
# from llama_cpp import Llama
# llm = Llama(model_path="./models/7B/ggml-model.bin")
# output = llm(message, max_tokens=32,echo=True)
# print(output)

# pip install transformers
# from transformers import AutoTokenizer, AutoModelForSequenceClassification
# model_name = "bert-base-uncased"
# tokenizer = AutoTokenizer.from_pretrained(model_name)
# model = AutoModelForSequenceClassification.from_pretrained(model_name)
# input_text = "This is text to be processed"
# encoded_text = tokenizer(input_text, truncation=True, padding=True, return_tensors="pt")`
# predictions = model(encoded_text)
# predicted_label = predictions[0][0]
# print(predicted_label)
# pip install llama-cpp-python
# from llama_cpp import Llama
# llm = Llama(model_path="./models/7B/ggml-model.bin")
# output = llm(message, max_tokens=32,echo=True)
# print(output)

# from transformers import AutoTokenizer, AutoModelForSequenceClassification
# model_name = "bigscience/bloom"
# tokenizer = AutoTokenizer.from_pretrained(model_name)
# model = AutoModelForSequenceClassification.from_pretrained(model_name)
# from transformers import AutoTokenizer, AutoModelForSequenceClassification
# model_name = "bert-base-uncased"
# tokenizer = AutoTokenizer.from_pretrained(model_name)
# model = AutoModelForSequenceClassification.from_pretrained(model_name)
# input_text = "This is text to be processed"
# encoded_text = tokenizer(input_text, truncation=True, padding=True, return_tensors="pt")`
# predictions = model(encoded_text)
# predicted_label = predictions[0][0]

# print(predicted_label)
#pypi.org/project/transformers
#pip install llama-cpp-python 
#pip install llama-cpp-python --force-reinstall --upgrade --no-cache-dir
#pip install llama-cpp-python==0.1.48
#pip install llama-cpp-python --extra-index-url https://abetlen.github.io/llama-cpp-python/whl/cu121
#pip install llama-cpp-python  --extra-index-url https://abetlen.github.io/llama-cpp-python/whl/cpu
#pip install transformers
#pip install torch
#pip install jinja2
#pip install -U jinja2
#github.com/abetlen/llama-cpp-python/issues/53
#huggingface.co/ibm-granite/granite-3.3-8b-instruct-GGUF/blob/main/granite-3.3-8b-instruct-Q2_K.gguf
#dev.to/aairom/a-first-experience-with-llamacpp-3h5p
#pypi.org/project/llama-cpp-python/
#dev.to/barrisam/5-open-source-large-language-models-apis-for-developers-4j99
#opensource model with python which we will download using pip without using any api key
#opensource model with python which we will download using pip without using any api key and which should be totally free also
#airesponse=pip install transformers torch accelerate