from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
from pathlib import Path
from domain.models import RankedReport


class ExcelExporter:
    @staticmethod
    def export_report(reports: List[RankedReport], output_path: Path):
        wb = Workbook()
        ws = wb.active
        ws.title = "Поставщики ТМЦ"

        headers = ["№", "ТМЦ", "Параметр", "Ед.", "Объём", "Поставщик", 
                   "Цена за ед. (с НДС)", "Итого (с НДС)", "Адрес", "Сайт", "Источник", "Примечание"]
        ws.append(headers)

        row_num = 2
        for report in reports:
            for i, offer in enumerate(report.offers, 1):
                ws.append([
                    row_num - 1,
                    report.tmc_name,
                    report.parameter,
                    report.unit,
                    report.volume,
                    offer.supplier_name,
                    offer.price_per_unit,
                    offer.total_price,
                    offer.address,
                    offer.website,
                    offer.source.upper(),
                    offer.snippet[:150]
                ])
                
                if offer.website.startswith("http"):
                    cell = ws.cell(row=row_num, column=10)
                    cell.hyperlink = offer.website
                    cell.font = Font(underline="single", color="0000FF")
                
                if i == 1:  # Самое выгодное предложение
                    for c in range(1, 13):
                        ws.cell(row=row_num, column=c).fill = PatternFill("solid", fgColor="C6EFCE")
                row_num += 1

        wb.save(output_path)