from datetime import timedelta, datetime, timezone
from jose import jwt
from app.core.config import settings
from passlib.context import CryptContext

# 创建密码加密/验证对象
pwd_context = CryptContext(
    schemes=['bcrypt'],  # 使用bcrypt算法
    deprecated='auto'  # 自动选择最合适的算法
)


# 密码加密
def hash_password(password: str) -> str:
    return pwd_context.hash(password)


# 密码验证
def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)


# 生成 JWT access token
def create_access_token(data: dict, expires_delta: timedelta | None = None) -> str:
    to_encode = data.copy()  # 复制一份data，以免污染data
    # 计算token过期时间=当前时间+token保质期
    expire = datetime.now(timezone.utc) + (
        expires_delta
        if expires_delta is not None
        else timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES))
    # 更新过期时间
    to_encode.update({"exp": expire})

    # 创建token
    encoded_jwt = jwt.encode(
        to_encode,
        settings.SECRET_KEY,  # 签名密钥
        algorithm=settings.ALGORITHM  # 用哪种算法签名
    )

    return encoded_jwt
