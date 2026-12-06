"""English-to-Arabic translation through the configured chat model."""
from langchain.prompts import PromptTemplate
from langchain.schema import StrOutputParser

translate_prompt = PromptTemplate.from_template("""
    You are a professional translator.
    Translate the following text from English to **Arabic**, keeping the same meaning, tone, and style.
    If the text contains emojis, keep them.

    English Text:
    {raw_answer}

    Arabic Translation:
""")


def translate_to_arabic(raw_answer, llm):
    chain = translate_prompt | llm | StrOutputParser()
    return chain.invoke({"raw_answer": raw_answer})
