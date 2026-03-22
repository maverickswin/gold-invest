# GoldInvest - 黄金投资研究系统

## 项目目标

自动化黄金投资数据抓取与分析，辅助100万资金的资产配置决策。

## 需求文档

### 1. 数据层（日频）

| 数据类型 | 来源 | 格式 | 频率 | 状态 |
|----------|------|------|------|------|
| 上海金基准价 | AkShare `spot_golden_benchmark_sge` | Parquet | 日频 | ✅ |
| 黄金ETF行情 | AkShare `fund_etf_hist_em` | Parquet | 日频 | ⚠️ 网络波动 |
| 黄金产业指数 | 通过ETF(159562)间接获取 | Parquet | 日频 | ⚠️ 网络波动 |
| 黄金资讯 | 东方财富 `stock_news_em` | Parquet | 日频 | ✅ |
| 美联储利率 | AkShare `macro_bank_usa_interest_rate` | Parquet | 日频 | ✅ |
| 美国失业率 | AkShare `macro_usa_unemployment_rate` | Parquet | 日频 | ✅ |
| 美国CPI | AkShare `macro_usa_cpi_monthly` | Parquet | 日频 | ✅ |

### 2. ETF 清单

#### 实物黄金ETF（跟踪金价）
| 代码 | 名称 |
|------|------|
| 513880 | 华安黄金ETF |
| 159934 | 易方达黄金ETF |
| 159937 | 博时黄金ETF |
| 159919 | 嘉实黄金ETF |
| 518800 | 国泰黄金ETF |

#### 黄金产业股票ETF（跟踪931238指数）
| 代码 | 名称 |
|------|------|
| 159562 | 华夏中证沪深港黄金产业股票ETF |
| 159322 | 平安中证沪深港黄金产业ETF |
| 517520 | 永赢黄金股ETF |

### 3. 资产配置（100万）

| 类别 | 比例 | 金额 | 标的 |
|------|------|------|------|
| 实物黄金ETF | 60% | 60万 | 513880, 159934, 159937 |
| 黄金产业ETF | 25% | 25万 | 159562, 159322, 517520 |
| 现金储备 | 15% | 15万 | 货币基金 |

**原则**：每月检视一次，不做每日调整

### 4. 资讯分析

- **利好关键词**：上涨、突破、避险、央行增持、地缘风险、加息、金价、涨、创新高、涨幅、看涨
- **利空关键词**：下跌、暴跌、回调、避险失灵、跌、跌幅、大跌、重挫、跳水、看跌

### 5. 定时任务

- **每日 7:30**：推送资讯 + 分析
- **每日 9:00**：抓取所有数据

### 6. 技术要求

- API 限流：每次请求间隔 1 秒
- 数据存储：Parquet 格式
- 目录：`/Users/shiyan/Projects/gold_invest/`

## 文件结构

```
gold_invest/
├── data/           
│   ├── prices/     # 黄金价格
│   ├── etfs/       # ETF行情
│   ├── indices/    # 指数数据
│   ├── news/       # 资讯
│   └── macro/      # 宏观数据
├── src/
│   ├── fetch/      
│   │   ├── gold_price.py
│   │   ├── etf_list.py
│   │   ├── index_data.py
│   │   ├── news.py
│   │   └── macro_data.py
│   ├── analyze/
│   │   └── news_analysis.py
│   ├── config/
│   │   └── allocation.py
│   └── report/
│       └── weekly.py
├── main.py
├── requirements.txt
└── REQUIREMENTS.md
```

## 运行

```bash
cd /Users/shiyan/Projects/gold_invest
python3 main.py
```

## 待办

- [x] 宏观数据获取（美联储利率、失业率、CPI）
- [x] 资讯分析模块
- [ ] 每日推送飞书（定时任务）
- [ ] 新浪资讯获取（可选）
