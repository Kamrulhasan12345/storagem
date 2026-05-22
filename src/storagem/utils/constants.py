from enum import Enum

REQUIRED_HEADERS = [
    "File Name",
    "Size",
    "Allocated",
    "Modified",
    "Attributes",
    "Files",
    "Folders",
    "MFTRECNO",
    "MFTPARENTRECNO",
    "LASTACCESSDATE",
    "CREATEDDATE",
    "FOLDERSIZE",
    "FOLDERALLOCATED",
    "ROOT",
    "FOLDERNAME",
    "FILENAME",
    "FILEEXT",
    "PERCENTOFPARENT",
    "DRIVECAPACITY",
    "FREESPACE",
    "USEDSPACE",
    "RESERVEDSPACE",
]

REQUIRED_COLUMNS = {
    '"File Name"': "VARCHAR",
    "Size": "BIGINT",
    "Allocated": "BIGINT",
    "Modified": "TIMESTAMP",
    "Attributes": "BIGINT",
    "Files": "BIGINT",
    "Folders": "BIGINT",
    "MFTRECNO": "BIGINT",
    "MFTPARENTRECNO": "BIGINT",
    "LASTACCESSDATE": "TIMESTAMP",
    "CREATEDDATE": "TIMESTAMP",
    "FOLDERSIZE": "BIGINT",
    "FOLDERALLOCATED": "BIGINT",
    "ROOT": "VARCHAR",
    "FOLDERNAME": "VARCHAR",
    "FILENAME": "VARCHAR",
    "FILEEXT": "VARCHAR",
    "PERCENTOFPARENT": "DOUBLE",
    "DRIVECAPACITY": "BIGINT",
    "FREESPACE": "BIGINT",
    "USEDSPACE": "BIGINT",
    "RESERVEDSPACE": "BIGINT",
}

DUCKDB_COLUMN_MAPPING = {
    '"File Name"': "full_path",
    "Size": "size_bytes",
    "Allocated": "allocated_bytes",
    "Modified": "modified_at",
    "Attributes": "attributes",
    "Files": "file_count",
    "Folders": "folder_count",
    "MFTRECNO": "mft_recno",
    "MFTPARENTRECNO": "mft_parent_recno",
    "LASTACCESSDATE": "last_access",
    "CREATEDDATE": "created_at",
    "FOLDERSIZE": "folder_size",
    "FOLDERALLOCATED": "folder_allocated",
    "ROOT": "root_drive",
    "FOLDERNAME": "folder_name",
    "FILENAME": "filename",
    "FILEEXT": "extension",
    "PERCENTOFPARENT": "percent_of_parent",
    "DRIVECAPACITY": "drive_capacity",
    "FREESPACE": "free_space",
    "USEDSPACE": "used_space",
    "RESERVEDSPACE": "reserved_space",
}


class StoragemColumns(str, Enum):
    full_path = "full_path"
    size_bytes = "size_bytes"
    allocated_bytes = "allocated_bytes"
    modified_at = "modified_at"
    attributes = "attributes"
    file_count = "file_count"
    folder_count = "folder_count"
    mft_recno = "mft_recno"
    mft_parent_recno = "mft_parent_recno"
    last_access = "last_access"
    created_at = "created_at"
    folder_size = "folder_size"
    folder_allocated = "folder_allocated"
    root_drive = "root_drive"
    folder_name = "folder_name"
    filename = "filename"
    extension = "extension"
    percent_of_parent = "percent_of_parent"
    drive_capacity = "drive_capacity"
    free_space = "free_space"
    used_space = "used_space"
    reserved_space = "reserved_space"
    is_folder = "is_folder"
