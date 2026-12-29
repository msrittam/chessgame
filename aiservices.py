from transformers import pipeline
message="who is srittam in two words"
pipe=pipeline(task="text-generation",model="qwen/qwen3-0.6b")
messages=[{"role":"user","content":message}]
output=pipe(messages,tokenizer_encode_kwargs={"enable_thinking": False})
print(output[0]["generated_text"][-1]["content"])
#dev.to/barrisam/5-open-source-large-language-models-apis-for-developers-4j99
#opensource model with python which we will download using pip without using any api key
#opensource model with python which we will download using pip without using any api key and which should be totally free also
#airesponse=pip install transformers torch accelerate
#pypi.org/project/transformers
#pip install transformers
#pip install torch
#pip install jinja2
#pip install -U jinja2