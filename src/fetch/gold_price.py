"""黄金价格数据抓取"""
import akshare as ak
import pandas as pd
from datetime import datetime
from pathlib import Path
import time


def fetch_shanghai_gold() -> pd.DataFrame:
    """获取上海金交所基准价格"""
    try:
        df = ak.spot_golden_benchmark_sge()
        df.columns = ['日期', '晚盘价', '早盘价']
        df['日期'] = pd.to_datetime(df['日期']).dt.date
        return df
    except Exception as e:
        print(f"获取上海金失败: {e}")
        return pd.DataFrame()


def fetch_gold_etf_price(code: str) -> pd.DataFrame:
    """通过ETF获取金价（备用方案）"""
    try:
        df = ak.fund_etf_hist_em(symbol=code, period="daily")
        df = df[['日期', '收盘', '涨跌幅', '成交额']].copy()
        return df
    except Exception as e:
        print(f"获取 {code} 失败: {e}")
        return pd.DataFrame()


def save_price_data(base_path: str = "data/prices"):
    """保存价格数据到 Parquet"""
    base = Path(base_path)
    base.mkdir(parents=True, exist_ok=True)
    
    today = datetime.now().strftime("%Y%m%d")
    
    # 上海金基准价
    df_sge = fetch_shanghai_gold()
    if not df_sge.empty:
        df_sge.to_parquet(base / f"shanghai_gold_{today}.parquet")
        print(f"已保存 上海金基准价: {len(df_sge)} 条")
    
    time.sleep(1)  # rate limit
    
    # 通过实物黄金ETF获取金价 - 513880 是规模最大的华安黄金ETF
    df_513880 = fetch_gold_etf_price("513880")
    if not df_513880.empty:
        df_513880 = df_513880.tail(30)
        df_513880.to_parquet(base / f"513880_{today}.parquet")
        print(f"已保存 513880 ETF: {len(df_513880)} 条")
    
    return df_sge, df_513880


if __name__ == "__main__":
    save_price_data()
