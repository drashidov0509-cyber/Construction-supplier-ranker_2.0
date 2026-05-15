import pandas as pd
from pathlib import Path
from typing import List
from domain.models import TMCItem


class DocumentParser:
    @staticmethod
    def parse_excel(file_path: Path) -> List[TMCItem]:
        df = pd.read_excel(file_path)
        df = df.fillna('')
        items = []
        for _, row in df.iterrows():
            items.append(TMCItem(
                name=str(row.get('Наименование', '')),
                parameter=str(row.get('Параметр', row.get('Характеристика', ''))),
                unit=str(row.get('Ед.изм.', row.get('Единица', 'шт'))),
                volume=float(row.get('Объем', row.get('Количество', 1))),
                item_type=str(row.get('Тип', 'material')).lower()
            ))
        return [item for item in items if item.name.strip()]