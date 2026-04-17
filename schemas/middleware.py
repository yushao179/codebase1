from fastapi import Request
from jose import jwt, JWTError
from fastapi.responses import JSONResponse
from .Token import SECRET_KEY, ALGORITHM, WHITE_LIST


async def auth_middleware(request: Request, call_next):
    path = request.url.path
    if path in WHITE_LIST or path.startswith("/static/"):
        return await call_next(request)

    token = request.headers.get("Authorization")
    if not token:
        return JSONResponse(status_code=401, content={"code": 401, "msg": "未授权"})
    if token.startswith("Bearer"):
        token = token[7:]
    else:
        pass
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id: str = payload.get("sub")
        if user_id is None:
            return JSONResponse(status_code=401, content={"code": 401, "msg": "无效凭证"})
        # 可把用户信息存入 request.state
        request.state.user_id = user_id
    except JWTError:
        return JSONResponse(status_code=401, content={"code": 401, "msg": "令牌无效或过期"})

    return await call_next(request)
