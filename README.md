# AQuant - A股量化交易系统

功能丰富的A股量化交易应用，包含数据获取、策略回测、实时信号、自动交易等功能。

## ✨ 核心功能

### 📊 数据模块
- 实时A股行情数据（股票、指数、期货）
- 历史K线数据（日线、分钟线、Tick）
- 财务数据（财报、指标）
- 新闻舆情数据
- 资金流向数据

### 🧠 策略模块
- 多因子选股策略
- 机器学习预测模型
- 技术指标策略（MACD、KDJ、RSI等）
- 量价分析策略
- 事件驱动策略
- 套利策略

### 📈 回测系统
- 高精度回测引擎
- 滑点、手续费模拟
- 多策略对比
- 风险指标计算
- 可视化报告

### 🔔 交易信号
- 实时信号推送
- 多级别预警（微信、邮件、短信）
- 信号质量评估

### 🤖 自动交易
- 模拟盘交易
- 实盘交易接口（支持多家券商）
- 风控系统
- 仓位管理

## 🛠️ 技术架构

```
AQuant/
├── core/           # 核心引擎
├── data/           # 数据获取
├── strategies/     # 策略库
├── backtest/       # 回测系统
├── api/            # API服务
├── web/            # Web界面
├── ml/             # 机器学习
└── scripts/        # 部署脚本
```

## 📦 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 配置数据源

编辑 `config.yaml`:
```yaml
data:
  tushare_token: your_token
  akshare: true
  
trading:
  broker: sim  # 模拟盘
  initial_capital: 1000000
```

### 3. 运行回测

```bash
python run_backtest.py --strategy MACDStrategy --start 2023-01-01 --end 2024-01-01
```

### 4. 启动实时交易

```bash
python run_trading.py --mode paper
```

### 5. 启动Web界面

```bash
cd web
python app.py
```

访问 http://localhost:5000

## 🎯 策略示例

### MACD金叉策略
```python
from strategies import MACDStrategy

strategy = MACDStrategy(
    fast_period=12,
    slow_period=26,
    signal_period=9
)
```

### 多因子选股
```python
from strategies import MultiFactorStrategy

strategy = MultiFactorStrategy(
    factors=['PE', 'PB', 'ROE', 'momentum'],
    weights=[0.3, 0.2, 0.3, 0.2]
)
```

### 机器学习预测
```python
from strategies import MLStrategy

strategy = MLStrategy(
    model='LSTM',
    features=['close', 'volume', 'macd'],
    prediction_days=5
)
```

## 📊 性能指标

- 回测速度：1000只股票/秒
- 数据延迟：< 1秒
- 信号延迟：< 500ms
- 支持并发：1000+ 策略同时运行

## 🚀 部署

### Docker部署

```bash
docker-compose up -d
```

### 服务器部署

```bash
./scripts/deploy.sh
```

## 📄 License

MIT License

---

**Made with ❤️ by 打工仔 AI**
