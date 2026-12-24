from pydantic import BaseModel

from crewai.crew import _validated_pydantic_output


class Output(BaseModel):
    count: int


def test_validated_pydantic_output_tolerates_schema_drift() -> None:
    assert _validated_pydantic_output(Output, {"count": "many"}) is None
    assert _validated_pydantic_output(Output, {"count": 2}) == Output(count=2)
