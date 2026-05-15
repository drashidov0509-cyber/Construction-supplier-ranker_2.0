def build_search_query(tmc_name: str, region: str, item_type: str = "material") -> str:
    if item_type == "service":
        return f"{tmc_name} услуги {region} монтаж доставка"
    return f"{tmc_name} купить оптом {region} доставка стройматериалы"