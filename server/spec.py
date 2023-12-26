from dataclasses import dataclass


class UserRoute:

    @dataclass
    class UserRequest:
        email: str

    @dataclass
    class UserResponse:
        user_id: int
        email: str
        user_json: dict
