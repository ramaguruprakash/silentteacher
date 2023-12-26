import json
from langchain.prompts import (
    ChatPromptTemplate,
    FewShotChatMessagePromptTemplate,
    HumanMessagePromptTemplate,
    SystemMessagePromptTemplate,
)

from server import spec
from server.prompts.base_prompt import BasePrompt, ChatCompletionParams

examples = [
    {"input": "2+2", "output": "4"},
    {"input": "2+3", "output": "5"},
]


examples = [{
    "input": "I dont think my involvement will change. "
             "I want to stay involved but dont know if it can be of any use.",
    "output": json.dumps([{
        "error_type": "verb_tense",
        "sentence": " I dont think my involvement will change",
        "correct": "I don't think my involvement would change",
        "exp": "<one line explanation>"
    }, {
        "error_type": "unnecessary_pronoun",
        "sentence": "You guys have spent a lot of time thinking about the different business ideas",
        "correct": "You have spent a lot of time thinking about the different business ideas",
        "exp": "<one line explanation>"
    }]),
}]

"""
    SPELLING = 'spelling'
    SUBJECT_VERB_AGREEMENT = 'subject_verb_agreement'
    VERB_TENSE = 'verb_tense'
    PRONOUNS = 'pronouns'
    SENTENCE_STRUCTURE = 'sentence_structure'
    INCORRECT_PUNCTUATION = 'incorrect_punctuation'
    GENERIC_ERROR = 'generic_error'"""


class GrammaticalErrorsPrompt(BasePrompt[spec.GrammaticalErrorsRoute.GrammaticalErrorsRequest,
                              spec.GrammaticalErrorsRoute.GrammaticalErrorsResponse]):

    system_prompt = SystemMessagePromptTemplate.from_template(
        """Correct the grammatical errors in the following paragraph.\
The error_types can be: spelling, subject_verb_agreement, verb_tense, pronouns, sentence_structure,\
incorrect_punctuation, generic_error.\
For each error, provide the correct sentence, the error_type, and an explanation.
""")

    few_shots_prompt = FewShotChatMessagePromptTemplate(
        examples=examples,
        example_prompt=ChatPromptTemplate.from_messages([
                ("human", "{input}"),
                ("ai", "{output}"),
            ]
        )
    )

    def get_prompt(self, req: spec.GrammaticalErrorsRoute.GrammaticalErrorsRequest):
        self.human_prompt = HumanMessagePromptTemplate.from_template(
            req.text
        )
        return super().get_prompt(req)

    def get_chat_params(self):
        return ChatCompletionParams(temperature=0, model='gpt-3.5-turbo')

    def get_response(self, output: str):
        output = output.replace('AI: ', '')
        output_dict = json.loads(output)
        errors = []
        for error in output_dict:
            errors.append(spec.GrammaticaError(
                error_type=error['error_type'].upper(),
                statement=error['sentence'],
                correction=error['correct'],
                explanation=error['exp']
            ))
        return spec.GrammaticalErrorsRoute.GrammaticalErrorsResponse(
            errors=errors
        )
