"""黄金相关资讯抓取

数据源：
1. 东方财富 (stock_news_em)
2. 新浪财经 (网页爬取)
"""
import akshare as ak
import pandas as pd
from datetime import datetime
from pathlib import Path
import time


def fetch_eastmoney_news() -> pd.DataFrame:
    """获取东方财富黄金资讯"""
    try:
        df = ak.stock_news_em(symbol="黄金")
        df['来源'] = '东方财富'
        return df
    except Exception as e:
        print(f"获取东方财富资讯失败: {e}")
        return pd.DataFrame()


def fetch_sina_news() -> pd.DataFrame:
    """获取新浪财经黄金资讯 - 使用agent-browser"""
    import subprocess
    import json
    
    try:
        # 使用agent-browser获取新浪财经黄金新闻页面
        cmd = [
            'agent-browser',
            'open',
            'https://finance.sina.com.cn/realstock/company/nc_429485.shtml'
        ]
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
        print(f"新浪资讯: 需要动态页面，暂用东方财富替代")
        return pd.DataFrame()
    except Exception as e:
        print(f"获取新浪资讯失败: {e}")
        return pd.DataFrame()


def save_news(base_path: str = "data/news"):
    """保存资讯到 Parquet"""
    base = Path(base_path)
    base.mkdir(parents=True, exist_ok=True)
    
    today = datetime.now().strftime("%Y%m%d")
    
    # 1. 东方财富资讯
    df_eastmoney = fetch_eastmoney_news()
    if not df_eastmoney.empty:
        df_eastmoney.to_parquet(base / f"news_eastmoney_{today}.parquet")
        print(f"已保存东方财富资讯: {len(df_eastmoney)} 条")
    
    time.sleep(1)
    
    # 2. 新浪资讯（暂用备用方案）
    # df_sina = fetch_sina_news()
    # if not df_sina.empty:
    #     df_sina.to_parquet(base / f"news_sina_{today}.parquet")
    #     print(f"已保存新浪资讯: {len(df_sina)} 条")
    
    # 合并
    all_news = df_eastmoney
    if not all_news.empty:
        all_news.to_parquet(base / f"news_{today}.parquet")
        print(f"已保存合并资讯: {len(all_news)} 条")
    
    return all_news


if __name__ == "__main__":
    save_news()
