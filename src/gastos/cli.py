from __future__ import annotations

import argparse
from pathlib import Path

from .parser import load_movements
from .processor import summarize
from .report_excel import write_excel
from .report_markdown import write_markdown


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Convierte CSV bancarios a resumen Excel y Markdown."
    )
    parser.add_argument(
        "csv",
        nargs="+",
        help="Ruta(s) a CSV bancarios",
    )
    parser.add_argument(
        "--output-dir",
        default=".",
        help="Directorio de salida (por defecto el actual)",
    )
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    csv_paths = [Path(path) for path in args.csv]
    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    movements = load_movements(csv_paths)
    summary = summarize(movements)

    write_excel(output_dir / "resumen_gastos.xlsx", movements, summary)
    write_markdown(output_dir / "resumen.md", summary)

    print(f"Archivos generados en: {output_dir.resolve()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
