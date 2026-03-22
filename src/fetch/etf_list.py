"""黄金相关 ETF 列表抓取"""
import akshare as ak
import pandas as pd
from datetime import datetime
from pathlib import Path
import time


# 黄金相关 ETF 代码列表
GOLD_ETFS = {
    # 实物黄金 ETF
    '513880': '华安黄金ETF',
    '159934': '易方达黄金ETF',
    '159937': '博时黄金ETF',
    '159919': '嘉实黄金ETF',
    '518800': '国泰黄金ETF',
    # 黄金产业股票 ETF
    '159562': '华夏中证沪深港黄金产业股票ETF',
    '159322': '平安中证沪深港黄金产业ETF',
    '517520': '永赢黄金股ETF',
}


def fetch_etf_hist(code: str, period: str = "daily") -> pd.DataFrame:
    """获取 ETF 历史行情"""
    try:
        df = ak.fund_etf_hist_em(symbol=code, period=period)
        df['日期'] = pd.to_datetime(df['日期']).dt.date
        return df
    except Exception as e:
        print(f"获取 {code} 失败: {e}")
        return pd.DataFrame()


def get_etf_list() -> pd.DataFrame:
    """获取黄金 ETF 列表信息"""
    records = []
    for code, name in GOLD_ETFS.items():
        records.append({
            '代码': code,
            '名称': name,
            '类型': '实物黄金ETF' if code.startswith('5') or code.startswith('15') else '黄金产业股票ETF'
        })
    return pd.DataFrame(records)


def save_etf_data(base_path: str = "data/etfs"):
    """保存 ETF 数据到 Parquet"""
    base = Path(base_path)
    base.mkdir(parents=True, exist_ok=True)
    
    today = datetime.now().strftime("%Y%m%d")
    
    # 保存 ETF 列表
    df_list = get_etf_list()
    df_list.to_parquet(base / "etf_list.parquet")
    print(f"已保存 ETF 列表: {len(df_list)} 条")
    
    # 获取每只 ETF 的当日行情
    for i, code in enumerate(GOLD_ETFS.keys()):
        df = fetch_etf_hist(code)
        if not df.empty:
            # 只保留最近 30 天数据
            df = df.tail(30)
            df.to_parquet(base / f"{code}_{today}.parquet")
            print(f"已保存 {code}: {len(df)} 条")
        
        # rate limit: 每次请求间隔 1 秒（最后一请求不等待）
        if i < len(GOLD_ETFS) - 1:
            time.sleep(1)
    
    return df_list


if __name__ == "__main__":
    save_etf_data()
