"""黄金相关指数数据抓取

注意：中证沪深港黄金产业股票指数(931238) 直接获取失败
解决方案：通过跟踪该指数的ETF(159562)行情来间接获取
"""
import akshare as ak
import pandas as pd
from datetime import datetime
from pathlib import Path
import time


def fetch_index_etf(code: str) -> pd.DataFrame:
    """获取跟踪指数的ETF行情作为指数代理"""
    try:
        df = ak.fund_etf_hist_em(symbol=code, period="daily")
        return df
    except Exception as e:
        print(f"获取 {code} 失败: {e}")
        return pd.DataFrame()


def fetch_index_by_etf(base_path: str = "data/indices"):
    """通过ETF获取指数数据"""
    base = Path(base_path)
    base.mkdir(parents=True, exist_ok=True)
    
    today = datetime.now().strftime("%Y%m%d")
    
    # 使用159562作为931238指数的代理
    df = fetch_index_etf("159562")
    if not df.empty:
        df = df.tail(30)
        df.to_parquet(base / f"index_931238_{today}.parquet")
        print(f"已保存 指数931238代理(159562): {len(df)} 条")
    
    time.sleep(1)  # rate limit
    
    # 也保存159322作为对比
    df2 = fetch_index_etf("159322")
    if not df2.empty:
        df2 = df2.tail(30)
        df2.to_parquet(base / f"index_931238_159322_{today}.parquet")
        print(f"已保存 指数931238代理(159322): {len(df2)} 条")
    
    return df


if __name__ == "__main__":
    fetch_index_by_etf()
