"""资讯分析模块

基于关键词判断资讯对金价的影响
"""
import pandas as pd
from pathlib import Path
from datetime import datetime


# 关键词配置
BULLISH_KEYWORDS = [
    '上涨', '突破', '避险', '央行增持', '地缘风险', '加息', '金价', 
    '涨', '创新高', '大幅上涨', '收涨', '涨幅', '看涨', '看多',
    '抢购', '需求', '供应紧张', '短缺'
]

BEARISH_KEYWORDS = [
    '下跌', '暴跌', '回调', '避险失灵', '跌', '收跌', '跌幅',
    '大跌', '重挫', '跳水', '下挫', '跌幅', '看跌', '看空',
    '抛售', '需求下降', '供应过剩', '库存增加'
]


def analyze_news_sentiment(news_df: pd.DataFrame) -> dict:
    """分析资讯情绪"""
    if news_df.empty:
        return {'total': 0, 'bullish': 0, 'bearish': 0, 'neutral': 0, 'sentiment': 'neutral'}
    
    bullish = 0
    bearish = 0
    
    # 合并标题和内容进行分析
    text_column = '新闻标题' if '新闻标题' in news_df.columns else '标题'
    content_column = '新闻内容' if '新闻内容' in news_df.columns else '内容'
    
    for _, row in news_df.iterrows():
        text = ''
        if text_column in row.index:
            text += str(row[text_column])
        if content_column in row.index:
            text += ' ' + str(row[content_column])
        
        text = text.lower()
        
        # 检查看涨关键词
        for kw in BULLISH_KEYWORDS:
            if kw in text:
                bullish += 1
                break
        
        # 检查看跌关键词
        for kw in BEARISH_KEYWORDS:
            if kw in text:
                bearish += 1
                break
    
    total = len(news_df)
    neutral = total - bullish - bearish
    
    # 判断整体情绪
    if bullish > bearish:
        sentiment = '利好'
    elif bearish > bullish:
        sentiment = '利空'
    else:
        sentiment = '中性'
    
    return {
        'total': total,
        'bullish': bullish,
        'bearish': bearish,
        'neutral': neutral,
        'sentiment': sentiment
    }


def generate_news_summary(news_df: pd.DataFrame) -> str:
    """生成资讯摘要"""
    if news_df.empty:
        return "暂无资讯"
    
    summary = []
    
    # 取最新5条
    time_col = '发布时间' if '发布时间' in news_df.columns else '时间'
    title_col = '新闻标题' if '新闻标题' in news_df.columns else '标题'
    
    recent = news_df.head(5)
    
    for _, row in recent.iterrows():
        title = row.get(title_col, '无标题')[:50]
        pub_time = row.get(time_col, '')
        source = row.get('文章来源', '未知来源')
        summary.append(f"- {title} ({source})")
    
    return '\n'.join(summary)


def analyze_latest_news(data_dir: str = "data/news") -> dict:
    """分析最新资讯"""
    base = Path(data_dir)
    
    # 找最新的新闻文件
    news_files = list(base.glob("news_*.parquet"))
    if not news_files:
        return {'error': '暂无新闻数据'}
    
    # 按文件名排序，取最新的
    latest_file = sorted(news_files)[-1]
    
    try:
        df = pd.read_parquet(latest_file)
        
        # 分析情绪
        sentiment = analyze_news_sentiment(df)
        
        # 生成摘要
        summary = generate_news_summary(df)
        
        return {
            'file': latest_file.name,
            'sentiment': sentiment,
            'summary': summary
        }
    except Exception as e:
        return {'error': str(e)}


def print_news_analysis():
    """打印资讯分析结果"""
    result = analyze_latest_news()
    
    print("=" * 60)
    print("黄金资讯分析")
    print("=" * 60)
    
    if 'error' in result:
        print(f"错误: {result['error']}")
        return
    
    s = result['sentiment']
    print(f"\n数据来源: {result['file']}")
    print(f"资讯总数: {s['total']}")
    print(f"  利好: {s['bullish']} 条")
    print(f"  利空: {s['bearish']} 条")
    print(f"  中性: {s['neutral']} 条")
    print(f"\n整体判断: 【{s['sentiment']}】")
    
    print("\n最新资讯:")
    print(result['summary'])


if __name__ == "__main__":
    print_news_analysis()
