"""GoldInvest - 黄金投资研究系统

每日运行脚本，抓取黄金相关数据
"""
import sys
from datetime import datetime

# 添加 src 目录到路径
sys.path.insert(0, 'src')

from fetch.gold_price import save_price_data
from fetch.etf_list import save_etf_data
from fetch.index_data import fetch_index_by_etf
from fetch.macro_data import save_macro_data
from fetch.news import save_news
from analyze.news_analysis import print_news_analysis
from config.allocation import print_allocation
from report.weekly import generate_weekly_report, save_report


def run_daily():
    """运行每日数据抓取"""
    print("=" * 60)
    print(f"GoldInvest 每日任务 {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    print("=" * 60)
    
    # 1. 抓取黄金价格
    print("\n[1/6] 抓取黄金价格...")
    save_price_data()
    
    # 2. 抓取 ETF 数据
    print("\n[2/6] 抓取 ETF 数据...")
    save_etf_data()
    
    # 3. 抓取指数数据
    print("\n[3/6] 抓取指数数据...")
    fetch_index_by_etf()
    
    # 4. 抓取宏观数据
    print("\n[4/6] 抓取宏观数据...")
    save_macro_data()
    
    # 5. 抓取资讯
    print("\n[5/6] 抓取资讯...")
    save_news()
    
    # 6. 分析资讯
    print("\n[6/6] 分析资讯...")
    print_news_analysis()
    
    # 打印配置
    print("\n" + "=" * 60)
    print_allocation()
    
    # 生成周报
    print("\n生成周报...")
    report = generate_weekly_report()
    save_report(report)
    
    print("\n" + "=" * 60)
    print("✅ 每日任务完成!")
    print("=" * 60)


if __name__ == "__main__":
    run_daily()
