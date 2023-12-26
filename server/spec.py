from dataclasses import dataclass
import enum


class UserRoute:

    @dataclass
    class UserRequest:
        email: str

    @dataclass
    class UserResponse:
        user_id: int
        email: str
        user_json: dict


class ErrorType(enum.Enum):
    SPELLING = 'spelling'
    SUBJECT_VERB_AGREEMENT = 'subject_verb_agreement'
    VERB_TENSE = 'verb_tense'
    PRONOUNS = 'pronouns'
    SENTENCE_STRUCTURE = 'sentence_structure'
    INCORRECT_PUNCTUATION = 'incorrect_punctuation'
    GENERIC_ERROR = 'generic_error'


@dataclass
class GrammaticaError:
    error_type: str
    statement: str
    correction: str
    explanation: str


class GrammaticalErrorsRoute:

    @dataclass
    class GrammaticalErrorsRequest:
        text: str

    @dataclass
    class GrammaticalErrorsResponse:
        errors: list[GrammaticaError]
