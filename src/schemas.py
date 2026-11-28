from pydantic import BaseModel, Field, ValidationError

class TicketRequest(BaseModel):
    user_id: str
    priority: int = Field(ge=1, le=5)
    message: str

valid = TicketRequest(user_id="u_101", priority="3", message="App is slow")
print("Valid:", valid)

try:
    TicketRequest(user_id="u_102", priority=99, message="Urgent!")
except ValidationError as e:
    print("Blocked bad data:", e.errors()[0]["msg"])


raw_json = '{"user_id": "u_103", "priority": 4, "message": "Reset password"}'
from_json = TicketRequest.model_validate_json(raw_json)
as_dict = from_json.model_dump()
print("Dict type:", type(as_dict), "| Data:", as_dict)