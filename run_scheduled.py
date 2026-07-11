import os
import random
import sys
import time

from app import submit_step, validate_step


def env_required(name: str) -> str:
    value = os.environ.get(name, "").strip()
    if not value:
        raise ValueError(f"缺少环境变量：{name}")
    return value


def random_step(min_step: int = 20000, max_step: int = 21000) -> int:
    if min_step > max_step:
        raise ValueError("ZEPP_STEP_MIN 不能大于 ZEPP_STEP_MAX")
    return validate_step(str(random.randint(min_step, max_step)))


def main() -> int:
    try:
        account = env_required("ZEPP_ACCOUNT")
        password = env_required("ZEPP_PASSWORD")
        min_step = int(os.environ.get("ZEPP_STEP_MIN", "20000"))
        max_step = int(os.environ.get("ZEPP_STEP_MAX", "21000"))
        max_delay = int(os.environ.get("MAX_DELAY_SECONDS", "0"))
        if max_delay < 0:
            raise ValueError("MAX_DELAY_SECONDS 不能小于 0")

        delay = random.randint(0, max_delay)
        if delay:
            print(f"随机等待 {delay} 秒后执行……", flush=True)
            time.sleep(delay)

        step = random_step(min_step, max_step)
        print(f"本次目标步数：{step}", flush=True)
        result = submit_step(account, password, step)
        print(result.message, flush=True)
        return 0 if result.ok else 1
    except (TypeError, ValueError) as exc:
        print(f"配置错误：{exc}", file=sys.stderr, flush=True)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
