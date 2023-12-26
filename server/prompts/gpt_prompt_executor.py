import logging

from langchain_openai import ChatOpenAI
from langchain_core.messages import BaseMessage

from server.config import get_config
from server.prompts.base_prompt import ChatCompletionParams

logger = logging.getLogger(__name__)

config = get_config()


def _get_chat_client(chatCompletionParams: ChatCompletionParams):
    openai_api_key = config.OPENAI_API_KEY
    if not openai_api_key:
        raise Exception('OPENAI_API_KEY is not set')

    return ChatOpenAI(
        temperature=chatCompletionParams.temperature,
        model=chatCompletionParams.model,
        openai_api_key=openai_api_key
    )


def execute_chat_completions(
        chatCompletionParams: ChatCompletionParams,
        messages: list[BaseMessage]):

    chat = _get_chat_client(chatCompletionParams)
    output = chat.invoke(messages)
    logger.debug(f"{messages}")
    logger.debug(f"Chat completion output: {output.__dict__}")
    return output.__dict__["content"]
