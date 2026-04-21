# Timezone Coordinator Skill

多时区会议时间协调器。

## 用法

```python
from scripts.timezone_coord import TimezoneCoordinator
tc = TimezoneCoordinator()
# 转换
nyc = tc.convert('2026-04-21 14:00', 'Beijing', 'New_York')
# 推荐时段
slots = tc.suggest_slots({'Alice': 'Beijing', 'Bob': 'New_York', 'Carol': 'London'})
```

```bash
python scripts/timezone_coord.py '2026-04-21 14:00' Beijing New_York
```

## 赞助

- 爱发电: https://ifdian.net/a/leisure1994

## License

MIT
