from typing import List, Tuple
from ..schema import Schema


class ReportEmail:
    @staticmethod
    def get(
        valid_files: List[Tuple[str, str]], invalid_files: List[Tuple[str, str, Schema]]
    ) -> str:
        valid_cards_html = ""
        for file_name, bucket_name in valid_files:
            valid_cards_html += f"""
            <div class="card valid">
                <h3>{file_name}</h3>
                <p><strong>Bucket:</strong> {bucket_name}</p>
            </div>
            """

        invalid_cards_html = ""
        for file_name, bucket_name, schema in invalid_files:
            grammatical_errors_html = ""
            if schema.grammatical_errors:
                grammatical_errors_html = "<ul style='margin: 0; padding-left: 20px;'>"
                for error, missing in schema.grammatical_errors.items():
                    grammatical_errors_html += f"<li>A coluna <strong>{error}</strong> provavelmente é um erro de digitação e deveria ser <strong>{missing}</strong></li>"
                grammatical_errors_html += "</ul>"

            missing_columns = ", ".join(schema.missing) if schema.missing else "Nenhuma"
            extra_columns = ", ".join(schema.extra) if schema.extra else "Nenhuma"

            invalid_cards_html += f"""
            <div class="card invalid">
                <h3>{file_name}</h3>
                <p><strong>Bucket:</strong> {bucket_name}</p>
                {"<div class='highlight'><strong>Erros gramaticais:</strong>" + grammatical_errors_html + "</div>" if schema.grammatical_errors else ""}
                {f"<p><strong>Colunas faltando:</strong> {missing_columns}</p>" if schema.tag else ""}
                {f"<p><strong>Colunas extras:</strong> {extra_columns}</p>" if schema.tag else ""}
            </div>
            """

        return f"""
        <!DOCTYPE html>
        <html lang="pt-BR">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>Relatório de Processamento de Arquivos</title>
            <style>
                body {{
                    font-family: 'Helvetica Neue', Arial, sans-serif;
                    background-color: #f9f9f9;
                    margin: 0;
                    padding: 0;
                    line-height: 1.6;
                    color: #333;
                }}
                .container {{
                    max-width: 700px;
                    margin: 30px auto;
                    padding: 20px;
                }}
                h2 {{
                    text-align: center;
                }}
                .card {{
                    border-radius: 8px;
                    box-shadow: 0 3px 8px rgba(0,0,0,0.08);
                    padding: 20px;
                    margin: 15px 0;
                }}
                .card h3 {{
                    margin-top: 0;
                }}
                .card.valid {{
                    background-color: #E8F5E9;
                    border-left: 5px solid #66BB6A;
                    color: #2E7D32;
                }}
                .card.invalid {{
                    background-color: #FFF3F0;
                    border-left: 5px solid #D32F2F;
                    color: #D32F2F;
                }}
                .highlight {{
                    background-color: #FFF3CD;
                    padding: 10px 15px;
                    border-left: 5px solid #FFC107;
                    border-radius: 4px;
                    margin: 10px 0;
                }}
                p {{
                    margin: 8px 0;
                }}
                ul {{
                    margin: 5px 0 0 20px;
                    padding: 0;
                }}
                .footer {{
                    margin-top: 30px;
                    font-size: 12px;
                    color: #888;
                    text-align: center;
                }}
            </style>
        </head>
        <body>
            <div class="container">
                <h2>📊 Relatório de Processamento de Arquivos</h2>

                {"<h3>✅ Arquivos válidos</h3>" + valid_cards_html if valid_files else ""}
                {"<h3>⚠️ Arquivos inválidos</h3>" + invalid_cards_html if invalid_files else ""}

                <div class="footer">
                    <p>Este é um e-mail automático. Não é necessário responder.</p>
                </div>
            </div>
        </body>
        </html>
        """
