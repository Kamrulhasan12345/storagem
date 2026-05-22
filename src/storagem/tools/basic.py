from storagem.db.client import StoragemClient
from storagem.db.schema import (
    ColumnSchema,
    ExplorationInput,
    FileDetailsInput,
    FileDetailsResponse,
    QueryInput,
    QueryMetadata,
    QueryResponse,
    SchemaResponse,
    StatsResponse,
    TableSchema,
)
from storagem.tools.registry import register_tool
from storagem.utils.constants import StoragemColumns


@register_tool(
    name="get_schema",
    description="Expose the columns, types, and nullability of the storagem_data table. The AI uses this before constructing any query to avoid hallucinated column names",
)
def get_schema(db_client: StoragemClient) -> SchemaResponse:
    rows = db_client.ro_conn.execute(
        "SELECT name, type, notnull from pragma_table_info('storagem_data')"
    ).fetchall()
    columns = [
        ColumnSchema(name=row[0], type=row[1], nullable=not row[2]) for row in rows
    ]
    return SchemaResponse(tables=[TableSchema(name="storagem_data", columns=columns)])


@register_tool(
    name="get_stats",
    description="High-level metadata about the loaded dataset. Tells the AI the scale of the export before deciding whether to aggregate first or drill deep",
)
def get_stats(db_client: StoragemClient) -> StatsResponse:
    rows = db_client.ro_conn.execute(
        """SELECT
          COUNT(*) AS row_count,
          MIN(created_at) AS oldest,
          MAX(created_at) AS newest,
          COUNT(DISTINCT extension) AS unique_ext_count,
          SUM(CASE WHEN is_folder THEN 1 ELSE 0 END) AS folder_count,
          SUM(CASE WHEN NOT is_folder THEN 1 ELSE 0 END) AS file_count,
          MAX(free_space) FILTER (WHERE free_space IS NOT NULL) AS free_space,
          MAX(used_space) FILTER (WHERE used_space IS NOT NULL) AS used_space,
          MAX(reserved_space) FILTER (WHERE reserved_space IS NOT NULL) AS reserved_space
      FROM storagem_data;
      """
    ).fetchall()
    columns = [desc[0] for desc in db_client.ro_conn.description]
    stats = dict(zip(columns, rows[0]))
    return StatsResponse(
        row_count=stats["row_count"],
        oldest=stats["oldest"],
        newest=stats["newest"],
        unique_ext_count=stats["unique_exit_count"],
        folder_count=stats["folder_count"],
        file_count=stats["file_count"],
        free_space=stats["free_space"],
        used_space=stats["used_space"],
        reserved_space=stats["reserved_space"],
    )


@register_tool(
    name="query_raw",
    description="Bounded, read-only SQL execution against storagem_data. Escape hatch for any query not covered by named tools. Row cap and timeout are enforced server-side regardless of the query",
    input_model=QueryInput,
)
def query_raw(db_client: StoragemClient, query: QueryInput) -> QueryResponse:
    rows = db_client.ro_conn.execute(query=query.sql).fetchall()
    final_rows = rows[: query.limit]
    columns = [desc[0] for desc in db_client.ro_conn.description]
    data = [dict(zip(columns, row)) for row in final_rows]
    return QueryResponse(
        metadata=QueryMetadata(
            total_result_count=len(rows), result_count=len(final_rows)
        ),
        rows=data,
    )


@register_tool(
    name="explore_path",
    description="Lazy-load a folder's immediate children without pulling the full tree. Supports cursor-based pagination for wide directories to avoid context overflow",
    input_model=ExplorationInput,
)
def explore_path(db_client: StoragemClient, options: ExplorationInput):
    pass


@register_tool(
    name="list_top_consumers",
    description="Pre-aggregated ranking of the heaviest groups by folder, extension, or age bucket. Instant entry point for cleanup or migration planning",
)
def list_top_consumers(
    db_client: StoragemClient, group_by: StoragemColumns, limit: int
):
    pass


@register_tool(
    name="get_file_details",
    description="Fetch full metadata rows for a given list of paths. Used for ground-truth validation before any recommendation or dry-run plan is shown to the user.",
)
def get_file_details(db_client: StoragemClient, options: FileDetailsInput):
    placeholders = ",".join("?" for _ in options.paths)
    query = f"SELECT * FROM storagem_data WHERE filename IN ({placeholders})"
    rows = db_client.ro_conn.execute(query, options.paths).fetchall()
    columns = [desc[0] for desc in db_client.ro_conn.description]
    return [FileDetailsResponse(**dict(zip(columns, row))) for row in rows]
