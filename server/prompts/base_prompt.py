from abc import abstractmethod
from dataclasses import dataclass
from typing import Generic, TypeVar

from langchain.prompts import (
    ChatPromptTemplate,
    FewShotChatMessagePromptTemplate,
    HumanMessagePromptTemplate,
    SystemMessagePromptTemplate,
)

ReqT = TypeVar('ReqT')
ResT = TypeVar('ResT')


@dataclass
class ChatCompletionParams:
    temperature: float = 0.5
    model: str = 'gpt-3.5-turbo'


class BasePrompt(Generic[ReqT, ResT]):

    system_prompt: SystemMessagePromptTemplate
    few_shots_prompt: FewShotChatMessagePromptTemplate
    human_prompt: HumanMessagePromptTemplate

    def get_prompt(self, request: ReqT):
        final_prompt = ChatPromptTemplate.from_messages([
            self.system_prompt,
            self.few_shots_prompt,
            self.human_prompt,
        ])
        return final_prompt

    @abstractmethod
    def get_response(self, response: str) -> ResT:
        pass

    @abstractmethod
    def get_chat_params(self) -> ChatCompletionParams:
        pass
