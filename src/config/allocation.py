"""资产配置策略"""


# 100万资产配置策略
ALLOCATION = {
    'total': 1_000_000,
    'positions': {
        # 实物黄金 ETF - 60%
        '实物黄金ETF': {
            'ratio': 0.60,
            'etfs': ['513880', '159934', '159937'],
            'description': '跟踪金价，稳健增值'
        },
        # 黄金产业股票 ETF - 25%
        '黄金产业ETF': {
            'ratio': 0.25,
            'etfs': ['159562', '159322', '517520'],
            'description': '弹性更大，适合进取型配置'
        },
        # 现金/货币基金 - 15%
        '现金储备': {
            'ratio': 0.15,
            'description': '应对加仓或应急'
        }
    }
}


def get_allocation() -> dict:
    """获取配置详情"""
    result = {}
    for name, info in ALLOCATION['positions'].items():
        amount = ALLOCATION['total'] * info['ratio']
        result[name] = {
            '金额': amount,
            '比例': info['ratio'],
            '描述': info.get('description', ''),
            '代码': info.get('etfs', [])
        }
    return result


def print_allocation():
    """打印配置表"""
    print("=" * 50)
    print("100万黄金投资配置方案")
    print("=" * 50)
    
    total = ALLOCATION['total']
    for name, info in get_allocation().items():
        amount = info['金额']
        ratio = info['比例']
        desc = info['描述']
        codes = info.get('代码', [])
        
        print(f"\n{name}")
        print(f"  金额: {amount:,.0f} 元 ({ratio*100:.0f}%)")
        print(f"  描述: {desc}")
        if codes:
            print(f"  代码: {', '.join(codes)}")
    
    print("\n" + "=" * 50)
    print("建议：每月检视一次，不做每日调整")
    print("=" * 50)


if __name__ == "__main__":
    print_allocation()
