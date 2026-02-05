from llm.cohere_llm import get_llm

llm = get_llm()



def verifier_agent(result: str):
    try:
        messages = [
            {
                'role': 'system',
                'content': """
                    You are a Verifier Agent.

                    Check if the result is complete and useful.
                    If incomplete, explain what is missing.
                    Otherwise, format final answer in clear markdown.
                """
            },
            {
                'role': 'user',
                'content': result
            }
        ]
        return llm.invoke(messages)
    except Exception as e:
        print(f"Error in verifier_agent: {e}")
        return {"error": str(e)}
