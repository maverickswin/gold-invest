"""周报生成"""
import pandas as pd
from datetime import datetime, timedelta
from pathlib import Path
from config.allocation import get_allocation, ALLOCATION


def load_latest_data(data_dir: str = "data") -> dict:
    """加载最新数据"""
    base = Path(data_dir)
    result = {}
    
    # 加载 ETF 数据
    etf_dir = base / "etfs"
    if etf_dir.exists():
        for f in etf_dir.glob("*.parquet"):
            if "list" not in f.name:
                df = pd.read_parquet(f)
                result[f.stem] = df
    
    return result


def generate_weekly_report(data_dir: str = "data") -> str:
    """生成周报"""
    today = datetime.now()
    week_ago = today - timedelta(days=7)
    
    report = []
    report.append("=" * 60)
    report.append(f"黄金投资周报 ({today.strftime('%Y-%m-%d')})")
    report.append("=" * 60)
    
    # 配置信息
    report.append("\n【资产配置】")
    for name, info in get_allocation().items():
        report.append(f"  {name}: {info['金额']:,.0f}元 ({info['比例']*100:.0f}%)")
    
    # 数据概况
    report.append("\n【数据概况】")
    data = load_latest_data(data_dir)
    report.append(f"  ETF数据文件数: {len(data)}")
    
    # 行情摘要
    report.append("\n【行情摘要】")
    for name, df in data.items():
        if not df.empty and '收盘' in df.columns:
            latest = df.iloc[-1]
            report.append(f"  {name}: 收盘 {latest.get('收盘', 'N/A')}")
    
    # 建议
    report.append("\n【操作建议】")
    report.append("  - 保持当前配置比例")
    report.append("  - 下次检视日期: 下周此时")
    
    report.append("\n" + "=" * 60)
    
    return "\n".join(report)


def save_report(report: str, output_dir: str = "data"):
    """保存周报到文件"""
    base = Path(output_dir)
    base.mkdir(parents=True, exist_ok=True)
    
    today = datetime.now().strftime("%Y%m%d")
    filename = base / f"weekly_report_{today}.txt"
    
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(report)
    
    print(f"周报已保存: {filename}")
    return filename


if __name__ == "__main__":
    report = generate_weekly_report()
    print(report)
    save_report(report)
