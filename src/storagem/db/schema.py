from datetime import datetime
from typing import Any, Dict, List

from pydantic import BaseModel, Field

from storagem.utils.constants import StoragemColumns


class CreateStoragemTableOptions(BaseModel):
    skipLinesCount: int = Field(
        default=1, description="Number of lines to skip in the CSV file"
    )
    replaceIfAlreadyExists: bool = Field(
        default=False, description="Whether to replace the table if it already exists"
    )


class ColumnSchema(BaseModel):
    name: str = Field(description="Column name in the table")
    type: str = Field(
        description="Data type of the column (e.g., VARCHAR, BIGINT, TIMESTAMP)"
    )
    nullable: bool = Field(description="Whether the column allows NULL values")


class TableSchema(BaseModel):
    name: str = Field(description="Name of the table")
    columns: List[ColumnSchema] = Field(description="List of column definitions")


class SchemaResponse(BaseModel):
    tables: List[TableSchema] = Field(description="List of tables with their schemas")


class StatsResponse(BaseModel):
    row_count: int = Field(description="Total number of rows in the dataset")
    oldest: datetime = Field(description="Earliest timestamp found in the dataset")
    newest: datetime = Field(description="Latest timestamp found in the dataset")
    unique_ext_count: int = Field(description="Number of unique file extensions")
    folder_count: int = Field(description="Total number of folders")
    file_count: int = Field(description="Total number of files")
    free_space: int = Field(description="Available free space in bytes")
    used_space: int = Field(description="Used space in bytes")
    reserved_space: int = Field(description="Reserved space in bytes")


class QueryInput(BaseModel):
    sql: str = Field(description="Read-only SQL query string to execute")
    limit: int = Field(
        default=100,
        ge=1,
        le=5000,
        description="Maximum number of rows to return (1–5000)",
    )


class QueryMetadata(BaseModel):
    result_count: int = Field(description="Number of rows returned in this query")
    total_result_count: int = Field(
        description="Total number of rows available without limit"
    )


class QueryResponse(BaseModel):
    metadata: QueryMetadata = Field(description="Metadata about the query results")
    rows: List[Dict[str, Any]] = Field(
        description="List of result rows as dictionaries"
    )


class ExplorationInput(BaseModel):
    depth: int
    include_files: bool
    include_pattern: str
    exclude_pattern: str


class ExplorationResponse(BaseModel):
    pass


class ListingTopConsumersInput(BaseModel):
    groupby: StoragemColumns
    limit: int


class FileDetailsInput(BaseModel):
    paths: list[str]


class FileDetailsResponse(BaseModel):
    full_path: str
    size_bytes: int
    allocated_bytes: int
    modified_at: datetime
    attributes: int
    file_count: int
    folder_count: int
    mft_recno: int
    mft_parent_recno: int
    last_access: datetime
    created_at: datetime
    folder_size: int
    folder_allocated: int
    root_drive: str
    folder_name: str
    filename: str
    extension: str
    percent_of_parent: float
    drive_capacity: int
    free_space: int
    used_space: int
    reserved_space: int
    is_folder: bool
