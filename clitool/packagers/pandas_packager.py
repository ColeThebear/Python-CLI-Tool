# This module provides functionality to analyze CSV files using pandas

from pathlib import Path

import pandas as pd
import typer


def analyze_csv(csv_path: Path):

    """Analyzes a CSV file and prints basic statistics."""
    path = Path(csv_path)

    if not path.exists():
        typer.echo(f"File {csv_path} does not exist.")
        raise typer.Exit(code=1)
    
    typer.echo(f"Analyzing CSV file at {csv_path}")
    df = pd.read_csv(csv_path)

    typer.echo("\n DataFrame Info:")
    df.info()  # prints directly and returns None

    typer.echo("\n Summary Statistics:")
    typer.echo(df.describe(include='all'))
