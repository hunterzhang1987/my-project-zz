"""加药量核算示例脚本。

数据均为虚构，仅用于演示统一核算口径，不代表任何真实项目。

核算口径:
- PAM 阴离子 / 阳离子: kg
- 消泡剂: 1 桶 = 25 kg
- 其他药剂: t (1 t = 1000 kg)
"""

from dataclasses import dataclass

FOAM_BREAKER_KG_PER_BARREL = 25.0


@dataclass(frozen=True)
class DoseRecord:
    """一条药剂记录。"""

    name: str
    quantity: float
    unit: str
    unit_price: float  # 元 / 原始单位


def to_kg(quantity: float, unit: str) -> float:
    """把不同原始单位统一折算为 kg。"""
    conversion = {
        "kg": 1.0,
        "桶": FOAM_BREAKER_KG_PER_BARREL,
        "t": 1000.0,
    }
    if unit not in conversion:
        raise ValueError(f"不支持的单位: {unit}")
    return quantity * conversion[unit]


def summarize(records: list[DoseRecord], days: int, water_tonnes: float) -> None:
    """按口径计算并打印日均用量、吨水消耗与期间成本。"""
    print(f"统计天数: {days} 天    处理水量: {water_tonnes:,.0f} t")
    print("-" * 72)
    total_cost = 0.0
    for record in records:
        kg = to_kg(record.quantity, record.unit)
        daily = kg / days
        per_tonne = kg / water_tonnes
        cost = record.quantity * record.unit_price
        total_cost += cost
        print(
            f"{record.name:<12} 折合 {kg:>8,.1f} kg | "
            f"日均 {daily:>7,.2f} kg/d | "
            f"吨水 {per_tonne:>7,.4f} kg/t | "
            f"成本 {cost:>9,.2f} 元"
        )
    print("-" * 72)
    print(f"期间总成本: {total_cost:,.2f} 元")


SAMPLE_RECORDS = [
    DoseRecord("PAM 阴离子", 320.0, "kg", 18.5),
    DoseRecord("PAM 阳离子", 120.0, "kg", 21.0),
    DoseRecord("消泡剂", 4.0, "桶", 3200.0),
    DoseRecord("次氯酸钠", 2.5, "t", 980.0),
]


if __name__ == "__main__":
    summarize(SAMPLE_RECORDS, days=31, water_tonnes=310_000)
