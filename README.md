# GoldInvest - 黄金投资研究系统

自动化黄金投资数据抓取与配置研究工具。

## 功能

- 📊 每日抓取黄金价格（Au9999、COMEX）
- 📈 抓取黄金相关 ETF 行情
- 📉 抓取中证沪深港黄金产业股票指数
- 📰 抓取黄金相关资讯
- 💰 资产配置策略建议

## 安装

```bash
cd gold_invest
pip install -r requirements.txt
```

## 使用方法

### 每日运行

```bash
python main.py
```

### 单独运行模块

```bash
# 黄金价格
python -m src.fetch.gold_price

# ETF 数据
python -m src.fetch.etf_list

# 指数数据
python -m src.fetch.index_data

# 资讯
python -m src.fetch.news

# 查看配置
python -m src.config.allocation

# 生成周报
python -m src.report.weekly
```

## 数据目录

```
data/
├── prices/     # 黄金价格数据
├── etfs/       # ETF 行情数据
├── indices/    # 指数数据
└── news/       # 资讯数据
```

## 黄金 ETF 列表

| 代码 | 名称 | 类型 |
|------|------|------|
| 513880 | 华安黄金ETF | 实物黄金 |
| 159934 | 易方达黄金ETF | 实物黄金 |
| 159937 | 博时黄金ETF | 实物黄金 |
| 159919 | 嘉实黄金ETF | 实物黄金 |
| 518800 | 国泰黄金ETF | 实物黄金 |
| 159562 | 华夏中证沪深港黄金产业股票ETF | 黄金产业 |
| 159322 | 平安中证沪深港黄金产业ETF | 黄金产业 |
| 517520 | 永赢黄金股ETF | 黄金产业 |

## 资产配置（100万）

| 类别 | 比例 | 金额 |
|------|------|------|
| 实物黄金ETF | 60% | 60万 |
| 黄金产业ETF | 25% | 25万 |
| 现金储备 | 15% | 15万 |

## 定时任务（可选）

使用 cron 每日自动运行：

```bash
# 每日 9:00 运行
0 9 * * * cd /path/to/gold_invest && python main.py >> /path/to/gold_invest/logs/daily.log 2>&1
```

## 注意事项

- ⚠️ 市场有风险，投资需谨慎
- 📅 建议每月检视配置，不做每日调整
- 💸 频繁交易有手续费成本
