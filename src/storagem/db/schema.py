from pydantic import BaseModel, Field


class CreateStoragemTableOptions(BaseModel):
    skipLinesCount: int = Field(
        default=1, description="Number of lines to skip in the CSV file"
    )
    replaceIfAlreadyExists: bool = Field(
        default=False, description="Whether to replace the table if it already exists"
    )
