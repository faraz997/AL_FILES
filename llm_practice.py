from litellm import completion
response= completion (
    model="gemini/gemini-3.6-flash",
    messages =[{
        "role":"user",
        "content":"will i get married?"

    }],
    # max_tokens = 2000, #used for fixed length
    # temperature = 0.5, #used for hallucinations
    # reasoning_effort ="low" # not thinking token(none:not thinking,low:low think,medium,high)
    stream=True
)
for chunk in response:
    delta_content=chunk.choices[0].delta.content
    if delta_content:
        print(delta_content,end="",flush=True)
# message=response.choices[0].message
# if hasattr(message,"resoning_content") and message.resoning_content:
#     print("=============================models thinking content======================")
#     print(message.reasonig_content)
#     print("=================================================")

# print("=================================================")
# print(response.choices[0].message.content) 