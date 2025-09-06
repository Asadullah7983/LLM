from agents import Agent, Runner, AsyncOpenAI, set_default_openai_client, set_tracing_disabled, OpenAIChatCompletionsModel
apikey = 'AIzaSyDtvST_iQZumCEw5XF4ZXeHA-xmZ-1TPGo'
external_client = AsyncOpenAI(
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
    api_key=apikey
)
set_default_openai_client(external_client)
set_tracing_disabled(True)
model = OpenAIChatCompletionsModel(
    model="gemini-2.5-flash",
    openai_client=external_client
)
agent = Agent(
    name="HelloAgent",
    instructions="You are a helpful assistant",
    model=model
)
result = Runner.run_sync(agent,"What is AI?")
print(result.final_output)