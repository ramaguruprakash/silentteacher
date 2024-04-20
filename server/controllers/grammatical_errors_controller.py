import logging
import uu
import uuid

import flask

from server import models, spec
from server.controllers.resource import SilentTeacherResource
from server.prompts.grammatical_errors.grammatical_errors import GrammaticalErrorsPrompt
from server.prompts.gpt_prompt_executor import execute_chat_completions


logger = logging.getLogger(__name__)


class GrammaticalErrors(SilentTeacherResource):
    def post(self):
        """
        Returns the user object of the user with the give email.

        ---
        responses:
            200:
                description: A successful response with the user object.
        """
        request_json = flask.request.get_json()
        req = spec.GrammaticalErrorsRoute.GrammaticalErrorsRequest(**request_json)
        print(req)

        # create a grammatical errors prompt instance
        grammatical_errors_prompt = GrammaticalErrorsPrompt()

        prompt_req = spec.GrammaticalErrorsRoute.GrammaticalErrorsRequest(
            data=req.data
        )

        # run openi client.
        output = execute_chat_completions(
            grammatical_errors_prompt.get_chat_params(),
            grammatical_errors_prompt.get_prompt(prompt_req).format()
        )

        res = grammatical_errors_prompt.get_response(output)

        # insert into the database.
        db_session = self.get_db_session()
        for error in res.errors:
            db_session.add(models.GrammaticalErrors(
                error_id=uuid.uuid4(),
                user_id=self.get_auth_info().user.user_id,
                error_type=error.error_type,
                error_json=error.__dict__
            ))

        db_session.commit()

        # return the response.
        return [error.__dict__ for error in res.errors]
