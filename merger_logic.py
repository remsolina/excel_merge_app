
from pathlib import Path
import pandas as pd


class MergeError(Exception):
    """Custom exception for merge-related errors."""
    pass


def load_table(path: str) -> pd.DataFrame:
    """
    Load a CSV or Excel file into a pandas DataFrame based on its extension.
    Supported: .csv, .xls, .xlsx
    """
    p = Path(path)
    if not p.exists():
        raise MergeError(f"File does not exist: {path}")

    ext = p.suffix.lower()

    try:
        if ext == ".csv":
            df = pd.read_csv(p)
        elif ext in (".xls", ".xlsx"):
            df = pd.read_excel(p)
        else:
            raise MergeError(f"Unsupported file type: {ext}. Use CSV or Excel.")
    except Exception as e:
        raise MergeError(f"Failed to read file {path}: {e}")

    if df.empty:
        raise MergeError(f"File '{path}' loaded but is empty.")

    return df


def merge_files(file1: str, file2: str) -> pd.DataFrame:
    """
    Merge two tables on the 'UPRN' column using an inner join.
    This matches your notebook logic.
    """
    key = "UPRN"
    how = "inner"

    df1 = load_table(file1)
    df2 = load_table(file2)

    if key not in df1.columns:
        raise MergeError(f"Column '{key}' not found in first file.")
    if key not in df2.columns:
        raise MergeError(f"Column '{key}' not found in second file.")

    try:
        result = df1.merge(df2, on=key, how=how)
    except Exception as e:
        raise MergeError(f"Failed to merge: {e}")

    if result.empty:
        raise MergeError(
            "Merge completed but produced an empty dataset. "
            "Check that the UPRN values in both files actually overlap."
        )

    return result


def save_table(df: pd.DataFrame, output_path: str) -> None:
    """
    Save a DataFrame as CSV or Excel based on the output file extension.
    Supported: .csv, .xls, .xlsx
    """
    p = Path(output_path)
    ext = p.suffix.lower()

    if ext == ".csv":
        df.to_csv(p, index=False)
    elif ext in (".xls", ".xlsx"):
        df.to_excel(p, index=False)
    else:
        raise MergeError(
            f"Unsupported output file type: {ext}. Use .csv, .xls or .xlsx."
        )
