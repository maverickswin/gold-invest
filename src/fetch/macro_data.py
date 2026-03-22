"""宏观数据抓取

美联储利率、美国失业率等
"""
import akshare as ak
import pandas as pd
from datetime import datetime
from pathlib import Path
import time


def fetch_us_interest_rate() -> pd.DataFrame:
    """获取美联储利率"""
    try:
        df = ak.macro_bank_usa_interest_rate()
        df.columns = ['指标', '日期', '今值', '预测值', '前值']
        return df
    except Exception as e:
        print(f"获取美联储利率失败: {e}")
        return pd.DataFrame()


def fetch_us_unemployment() -> pd.DataFrame:
    """获取美国失业率"""
    try:
        df = ak.macro_usa_unemployment_rate()
        df.columns = ['指标', '日期', '今值', '预测值', '前值']
        return df
    except Exception as e:
        print(f"获取美国失业率失败: {e}")
        return pd.DataFrame()


def fetch_cpi() -> pd.DataFrame:
    """获取美国CPI"""
    try:
        df = ak.macro_usa_cpi_monthly()
        df.columns = ['指标', '日期', '今值', '预测值', '前值']
        return df
    except Exception as e:
        print(f"获取美国CPI失败: {e}")
        return pd.DataFrame()


def save_macro_data(base_path: str = "data/macro"):
    """保存宏观数据到 Parquet"""
    base = Path(base_path)
    base.mkdir(parents=True, exist_ok=True)
    
    today = datetime.now().strftime("%Y%m%d")
    
    # 美联储利率
    df_rate = fetch_us_interest_rate()
    if not df_rate.empty:
        df_rate.to_parquet(base / f"us_interest_rate_{today}.parquet")
        print(f"已保存美联储利率: {len(df_rate)} 条")
    
    time.sleep(1)
    
    # 美国失业率
    df_unemp = fetch_us_unemployment()
    if not df_unemp.empty:
        df_unemp.to_parquet(base / f"us_unemployment_{today}.parquet")
        print(f"已保存美国失业率: {len(df_unemp)} 条")
    
    time.sleep(1)
    
    # 美国CPI
    df_cpi = fetch_cpi()
    if not df_cpi.empty:
        df_cpi.to_parquet(base / f"us_cpi_{today}.parquet")
        print(f"已保存美国CPI: {len(df_cpi)} 条")
    
    return df_rate, df_unemp, df_cpi


if __name__ == "__main__":
    save_macro_data()
