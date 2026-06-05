import traceback
import uuid
from dataclasses import dataclass

from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

import util.zepp_helper as zepp_helper


app = FastAPI(title="mimotion web simple")
templates = Jinja2Templates(directory="templates")


@dataclass
class RunResult:
    ok: bool
    message: str
    account_masked: str
    step: int | None = None


def validate_step(raw_step: str) -> int:
    try:
        step = int(str(raw_step).strip())
    except Exception as exc:
        raise ValueError("步数必须是整数") from exc
    if not 1 <= step <= 98800:
        raise ValueError("步数必须在 1 到 98800 之间")
    return step


def desensitize_account(account: str) -> str:
    account = str(account or "").strip()
    if "@" in account:
        name, domain = account.split("@", 1)
        if len(name) <= 3:
            masked_name = name[:1] + "***"
        else:
            masked_name = name[:3] + "***"
        return f"{masked_name}@{domain}"
    if len(account) >= 11 and account.isdigit():
        return f"{account[:3]}****{account[-4:]}"
    if len(account) <= 4:
        return account[:1] + "***"
    return f"{account[:3]}***{account[-2:]}"


def normalize_zepp_account(account: str) -> tuple[str, bool]:
    account = str(account).strip()
    if account.startswith("+86") or "@" in account:
        normalized = account
    else:
        normalized = "+86" + account
    return normalized, normalized.startswith("+86")


def submit_step(account: str, password: str, step: int) -> RunResult:
    account = str(account or "").strip()
    password = str(password or "")
    if not account or not password:
        return RunResult(False, "手机号/邮箱和密码不能为空", desensitize_account(account), step)

    normalized_account, is_phone = normalize_zepp_account(account)
    masked = desensitize_account(account)
    try:
        access_token, msg = zepp_helper.login_access_token(normalized_account, password)
        if access_token is None:
            return RunResult(False, f"登录失败：{msg}", masked, step)

        login_token, app_token, user_id, msg = zepp_helper.grant_login_tokens(
            access_token,
            device_id=str(uuid.uuid4()),
            is_phone=is_phone,
        )
        if login_token is None or app_token is None:
            return RunResult(False, f"获取 app_token 失败：{msg}", masked, step)

        ok, msg = zepp_helper.post_fake_brand_data(str(step), app_token, user_id)
        if ok:
            return RunResult(True, f"执行成功：已提交 {step} 步。接口返回：{msg}", masked, step)
        return RunResult(False, f"提交失败：{msg}", masked, step)
    except Exception:
        return RunResult(False, "执行异常：\n" + traceback.format_exc(), masked, step)


@app.get("/", response_class=HTMLResponse)
def index(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"result": None},
    )


@app.post("/submit", response_class=HTMLResponse)
def submit(
    request: Request,
    account: str = Form(...),
    password: str = Form(...),
    step: str = Form(...),
):
    try:
        parsed_step = validate_step(step)
        result = submit_step(account, password, parsed_step)
    except ValueError as exc:
        result = RunResult(False, str(exc), desensitize_account(account), None)
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"result": result},
    )
