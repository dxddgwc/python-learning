import json


def load_config(path: str) -> dict:
    """
    读取并解析配置文件
    """
    with open(path, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError as e:
            raise ConfigError("配置文件格式错误") from e


class ConfigError(Exception):
    """配置相关错误"""
    pass


class DBConnectionError(Exception):
    """数据库连接错误"""
    pass


def connect_db(conf: dict):
    """
    模拟数据库连接
    """
    print(f"正在连接数据库：{conf}")
    if "host" not in conf:
        raise DBConnectionError("缺少数据库 host 配置")

    if conf.get("host") == "bad_host":
        raise DBConnectionError("数据库连接失败")

    print("数据库连接成功")
    return "db_connection"


def main():
    try:
        conf = load_config("config/day5_config.json")
        db = connect_db(conf)
        print(f"系统启动完成: {db}")

    except ConfigError as e:
        print(f"[配置错误] {e}")

    except DBConnectionError as e:
        print(f"[数据库错误] {e}")

    except Exception as e:
        # 真正的兜底：记录 + 报警
        print(f"[未知错误] {e}")

main()